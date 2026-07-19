import importlib
import json
import os
import sys
import traceback
from datetime import datetime, timedelta
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
STATIC_ROOT = Path(__file__).resolve().parent / "static"
OUTPUT_ROOT = ROOT / "output"

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# Eagerly import config so that it's in sys.modules
import config
from astrology.chart_generation import generate_main_equivalent_charts

CHART_DIR = OUTPUT_ROOT / "Divisional_Charts"
NON_DIVISIONAL_FILES = {
    "Sun_Chart": CHART_DIR / "Sun_Chart.json",
    "Moon_Chart": CHART_DIR / "Moon_Chart.json",
    "Bhava_Chalit": OUTPUT_ROOT / "Core_Horoscope" / "Bhava_Chalit_Chart.json",
}

app = FastAPI(title="Vedic Astrology UI Server")

# Mount static directory for serving CSS, JS, etc.
app.mount("/static", StaticFiles(directory=str(STATIC_ROOT)), name="static")


class ConfigPayload(BaseModel):
    birth: dict
    name: str
    ayanamsa: str
    calendar_type: str


class RecalculateRequest(BaseModel):
    birth: dict
    ayanamsa: str
    offset_minutes: int = 0


def _read_json(path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def _chart_sort_key(item):
    key = item["key"]
    if key.startswith("D") and key[1:].isdigit():
        return (0, int(key[1:]))
    return (1, key)


def load_static_charts():
    charts = []
    if CHART_DIR.exists():
        for path in CHART_DIR.glob("D*.json"):
            if path.stem[1:].isdigit():
                try:
                    charts.append(
                        {
                            "key": path.stem,
                            "type": "divisional",
                            "data": _read_json(path),
                        }
                    )
                except Exception:
                    pass

    for key, path in NON_DIVISIONAL_FILES.items():
        if path.exists():
            try:
                charts.append(
                    {"key": key, "type": "non_divisional", "data": _read_json(path)}
                )
            except Exception:
                pass

    return sorted(charts, key=_chart_sort_key)


def save_config_file(birth: dict, name: str, ayanamsa: str, calendar_type: str):
    config_path = ROOT / "config.py"

    # Extract values and format them cleanly
    year = int(birth.get("year", 2002))
    month = int(birth.get("month", 9))
    day = int(birth.get("day", 16))
    hour = int(birth.get("hour", 23))
    minute = int(birth.get("minute", 55))
    second = int(birth.get("second", 0))
    timezone = str(birth.get("timezone", "Asia/Kolkata"))
    latitude = float(birth.get("latitude", 23.250000))
    longitude = float(birth.get("longitude", 69.666667))
    altitude = float(birth.get("altitude", 110.0))
    place = str(birth.get("place", "Bhuj, Gujarat, India")).replace('"', '\\"')

    name_clean = name.replace('"', '\\"')
    ayanamsa_clean = ayanamsa.upper()
    calendar_type_clean = calendar_type

    content = f"""# config.py
from astronomy import jme_compat as jme
from astronomy.ephemeris import to_jd_utc
from astrology.constants import SIDM_MAP

BIRTH = {{
    "year": {year},
    "month": {month},
    "day": {day},
    "hour": {hour},
    "minute": {minute},
    "second": {second},
    "timezone": "{timezone}",
    "latitude": {latitude},
    "longitude": {longitude},
    "altitude": {altitude},
    "place": "{place}",
}}

NAME = "{name_clean}"
AYANAMSA = "{ayanamsa_clean}"

# Calculate Exact Ayanamsa (Standard Lahiri / Chitrapaksha)
# Matches AstroSage and official Indian Ephemeris (IAU 2000/2006 models).
jd_birth, _ = to_jd_utc(BIRTH)
jme.set_sid_mode(SIDM_MAP.get(AYANAMSA.upper(), jme.SIDM_LAHIRI))
AYANAMSA_DEG = jme.get_ayanamsa_ut(jd_birth)

# Panchanga-only global calendar mode. Accepted values: "Amanta", "Purnimanta".
PANCHANGA_CALENDAR_TYPE = "{calendar_type_clean}"

print(f"AYANAMSA_DEG: {{AYANAMSA_DEG}}")
print(f"AYANAMSA: {{AYANAMSA}}")

DIVISIONS = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16, 20, 24, 27, 30, 40, 45, 60, 72, 81, 108, 144, 150, 300,
]
"""
    with config_path.open("w", encoding="utf-8") as f:
        f.write(content)


@app.get("/", response_class=HTMLResponse)
async def read_index():
    index_file = STATIC_ROOT / "index.html"
    return index_file.read_text(encoding="utf-8")


@app.get("/api/config")
def get_config():
    try:
        importlib.reload(config)
        return {
            "birth": config.BIRTH,
            "name": config.NAME,
            "ayanamsa": config.AYANAMSA,
            "calendar_type": config.PANCHANGA_CALENDAR_TYPE,
            "divisions": config.DIVISIONS,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/config")
def update_config(payload: ConfigPayload):
    try:
        save_config_file(
            payload.birth, payload.name, payload.ayanamsa, payload.calendar_type
        )
        importlib.reload(config)
        return {"status": "success"}
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.get("/api/charts")
def get_charts():
    try:
        importlib.reload(config)
        charts = load_static_charts()

        # If no static files exist, run dynamic calculation on the fly
        if not charts:
            from astrology.constants import SIDM_MAP
            from astronomy import jme_compat as jme

            jme.set_sid_mode(SIDM_MAP.get(config.AYANAMSA.upper(), jme.SIDM_LAHIRI))
            charts = generate_main_equivalent_charts(config.BIRTH, config.DIVISIONS)

        b = config.BIRTH
        dt = datetime(
            int(b["year"]),
            int(b["month"]),
            int(b["day"]),
            int(b["hour"]),
            int(b["minute"]),
            int(b.get("second", 0)),
        )

        return {
            "base_birth": config.BIRTH,
            "name": config.NAME,
            "ayanamsa": config.AYANAMSA,
            "calendar_type": config.PANCHANGA_CALENDAR_TYPE,
            "offset_minutes": 0,
            "calculated_datetime": dt.isoformat(),
            "charts": charts,
        }
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/recalculate")
def recalculate(req: RecalculateRequest):
    try:
        birth_info = dict(req.birth)

        # Parse and shift datetime
        dt = datetime(
            int(birth_info["year"]),
            int(birth_info["month"]),
            int(birth_info["day"]),
            int(birth_info["hour"]),
            int(birth_info["minute"]),
            int(birth_info.get("second", 0)),
        )
        if req.offset_minutes != 0:
            dt = dt + timedelta(minutes=req.offset_minutes)
            birth_info.update(
                {
                    "year": dt.year,
                    "month": dt.month,
                    "day": dt.day,
                    "hour": dt.hour,
                    "minute": dt.minute,
                    "second": dt.second,
                }
            )

        # Dynamically set ayanamsa mode in JPL Ephemeris
        from astrology.constants import SIDM_MAP
        from astronomy import jme_compat as jme

        jme.set_sid_mode(SIDM_MAP.get(req.ayanamsa.upper(), jme.SIDM_LAHIRI))

        # We reload config to get standard divisions
        importlib.reload(config)
        charts = generate_main_equivalent_charts(birth_info, config.DIVISIONS)

        return {
            "base_birth": req.birth,
            "offset_minutes": req.offset_minutes,
            "calculated_datetime": dt.isoformat(),
            "charts": charts,
        }
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(exc)) from exc


def main():
    import uvicorn

    # Render sets PORT; local defaults stay compatible.
    port = int(os.environ.get("PORT") or os.environ.get("VEDIC_UI_PORT", "8765"))
    host = os.environ.get("VEDIC_UI_HOST", "0.0.0.0")
    reload = os.environ.get("VEDIC_UI_RELOAD", "").strip().lower() in {
        "1",
        "true",
        "yes",
    }
    print(f"Vedic astrology chart UI running at: http://{host}:{port}")
    # Pass the app object when launched as `python web_ui/server.py`
    # (string import "server:app" fails off the web_ui package path).
    run_kwargs = {
        "app": app if not reload else "server:app",
        "host": host,
        "port": port,
        "reload": reload,
    }
    if reload:
        run_kwargs["reload_dirs"] = [str(Path(__file__).parent)]
        run_kwargs["app_dir"] = str(Path(__file__).parent)
    uvicorn.run(**run_kwargs)


if __name__ == "__main__":
    main()
