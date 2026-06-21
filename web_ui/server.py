import json
import mimetypes
import os
import sys
import traceback
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
STATIC_ROOT = Path(__file__).resolve().parent / "static"
OUTPUT_ROOT = ROOT / "output"

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.chart_generation import generate_main_equivalent_charts
from config import BIRTH, DIVISIONS

CHART_DIR = OUTPUT_ROOT / "Divisional_Charts"
NON_DIVISIONAL_FILES = {
    "Sun_Chart": CHART_DIR / "Sun_Chart.json",
    "Moon_Chart": CHART_DIR / "Moon_Chart.json",
    "Bhava_Chalit": OUTPUT_ROOT / "Core_Horoscope" / "Bhava_Chalit_Chart.json",
}


def _json_response(handler, payload, status=200):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def _read_json(path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def _birth_datetime():
    return datetime(
        BIRTH["year"],
        BIRTH["month"],
        BIRTH["day"],
        BIRTH["hour"],
        BIRTH["minute"],
        BIRTH.get("second", 0),
    )


def _birth_for_offset(offset_minutes):
    shifted = _birth_datetime() + timedelta(minutes=offset_minutes)
    birth = dict(BIRTH)
    birth.update(
        {
            "year": shifted.year,
            "month": shifted.month,
            "day": shifted.day,
            "hour": shifted.hour,
            "minute": shifted.minute,
            "second": shifted.second,
        }
    )
    return birth, shifted


def _chart_sort_key(item):
    key = item["key"]
    if key.startswith("D") and key[1:].isdigit():
        return (0, int(key[1:]))
    return (1, key)


def load_static_charts():
    charts = []
    for path in CHART_DIR.glob("D*.json"):
        if path.stem[1:].isdigit():
            charts.append({"key": path.stem, "type": "divisional", "data": _read_json(path)})

    for key, path in NON_DIVISIONAL_FILES.items():
        if path.exists():
            charts.append({"key": key, "type": "non_divisional", "data": _read_json(path)})

    return sorted(charts, key=_chart_sort_key)


def calculate_shifted_charts(offset_minutes):
    birth, shifted = _birth_for_offset(offset_minutes)

    return {
        "base_birth": BIRTH,
        "offset_minutes": offset_minutes,
        "calculated_datetime": shifted.isoformat(),
        "charts": generate_main_equivalent_charts(birth, DIVISIONS),
    }


class ChartUiHandler(BaseHTTPRequestHandler):
    server_version = "VedicChartUI/1.0"

    def log_message(self, fmt, *args):
        print("%s - - [%s] %s" % (self.address_string(), self.log_date_time_string(), fmt % args))

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            if path == "/":
                return self._serve_file(STATIC_ROOT / "index.html")
            if path == "/api/charts":
                return _json_response(
                    self,
                    {
                        "base_birth": BIRTH,
                        "offset_minutes": 0,
                        "calculated_datetime": _birth_datetime().isoformat(),
                        "charts": load_static_charts(),
                    },
                )
            if path == "/api/recalculate":
                params = parse_qs(parsed.query)
                offset = int(params.get("offset_minutes", ["0"])[0])
                return _json_response(self, calculate_shifted_charts(offset))
            if path.startswith("/static/"):
                rel = path.removeprefix("/static/").replace("/", os.sep)
                return self._serve_file((STATIC_ROOT / rel).resolve())
            return _json_response(self, {"error": "Not found"}, status=404)
        except Exception as exc:
            traceback.print_exc()
            return _json_response(self, {"error": str(exc)}, status=500)

    def _serve_file(self, path):
        path = path.resolve()
        if not str(path).startswith(str(STATIC_ROOT.resolve())) or not path.exists():
            return _json_response(self, {"error": "Not found"}, status=404)
        content_type = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    port = int(os.environ.get("VEDIC_UI_PORT", "8765"))
    server = ThreadingHTTPServer(("127.0.0.1", port), ChartUiHandler)
    print(f"Vedic astrology chart UI: http://127.0.0.1:{port}")
    print("Press Ctrl+C to stop.")
    server.serve_forever()


if __name__ == "__main__":
    main()
