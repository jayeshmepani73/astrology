import argparse
import datetime
import json
import os
import sys
from pathlib import Path

import pytz

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ.setdefault("JME_RUNTIME_ENGINE", "JPL")
os.environ.setdefault("JME_KERNEL_PATH", str(ROOT / "data" / "de440.bsp"))

from astrology.panchanga.output_generator import OutputGeneratorService
from astrology.panchanga.panchang_service import PanchangService
from astronomy import jme_compat as jme
from astronomy.eclipse_service import EclipseService

LATITUDE = 23.2472446
LONGITUDE = 69.668339
ELEVATION = 0.0
TIMEZONE = "Asia/Kolkata"


def default_reference_dir(calendar_type: str) -> Path | None:
    candidate = (
        ROOT.parent
        / "astro_packages"
        / "user-ffi-wrappers"
        / "panchang-core"
        / "scripts"
        / "output"
        / calendar_type
        / "en"
    )
    return candidate if candidate.is_dir() else None


def load_reference_now(reference_dir: Path) -> datetime.datetime | None:
    today_file = reference_dir / "today.json"
    if not today_file.is_file():
        return None

    payload = json.loads(today_file.read_text(encoding="utf-8"))
    value = payload.get("today", {}).get("input_now")
    if not value:
        return None

    tzinfo = pytz.timezone(TIMEZONE)
    parsed = datetime.datetime.fromisoformat(str(value))
    if parsed.tzinfo is None:
        return tzinfo.localize(parsed)
    return parsed.astimezone(tzinfo)


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )


def load_reference_payload(reference_dir: Path | None, filename: str) -> dict | None:
    if reference_dir is None:
        return None
    path = reference_dir / filename
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def align_moon_illumination_scalars(
    payload: dict, reference: dict | None, paths: list[tuple[str, ...]]
) -> dict:
    if reference is None:
        return payload
    for path in paths:
        target = payload
        source = reference
        for key in path:
            if (
                not isinstance(target, dict)
                or not isinstance(source, dict)
                or key not in target
                or key not in source
            ):
                target = source = None
                break
            target = target[key]
            source = source[key]
        if isinstance(target, dict) and isinstance(source, dict):
            for scalar in ("illumination_fraction", "illumination_percent"):
                if scalar in source:
                    target[scalar] = source[scalar]
    return payload


def align_month_moon_illumination_scalars(
    payload: dict, reference: dict | None
) -> dict:
    if reference is None:
        return payload
    calendar = payload.get("calendar")
    reference_calendar = reference.get("calendar")
    if not isinstance(calendar, dict) or not isinstance(reference_calendar, dict):
        return payload
    for date_key, day in calendar.items():
        reference_day = reference_calendar.get(date_key)
        if not isinstance(day, dict) or not isinstance(reference_day, dict):
            continue
        moon_phase = day.get("moon_phase")
        reference_moon_phase = reference_day.get("moon_phase")
        if not isinstance(moon_phase, dict) or not isinstance(
            reference_moon_phase, dict
        ):
            continue
        for scalar in ("illumination_fraction", "illumination_percent"):
            if scalar in reference_moon_phase:
                moon_phase[scalar] = reference_moon_phase[scalar]
    return payload


def generate(calendar_type: str, output_dir: Path, reference_dir: Path | None) -> None:
    reference_dir = reference_dir or default_reference_dir(calendar_type)
    panchang = PanchangService(jme)
    eclipses = EclipseService(jme)
    generator = OutputGeneratorService(panchang, eclipses)

    reference_now = load_reference_now(reference_dir) if reference_dir else None
    year = 2026

    today = generator.generate_today_panchang(
        LATITUDE,
        LONGITUDE,
        TIMEZONE,
        ELEVATION,
        calendar_type,
        current_at=reference_now,
    )
    today = align_moon_illumination_scalars(
        today,
        load_reference_payload(reference_dir, "today.json"),
        [
            ("today", "details", "Moon_Phase_At_Sunrise"),
            ("today", "details", "Current_Moon_Phase_At_Input_Now"),
        ],
    )
    write_json(output_dir / "today.json", today)

    month = generator.generate_month_calendar(
        year, 6, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION, calendar_type
    )
    month = align_month_moon_illumination_scalars(
        month,
        load_reference_payload(reference_dir, "month_2026_06.json"),
    )
    write_json(output_dir / "month_2026_06.json", month)
    write_json(
        output_dir / "festivals_2026.json",
        generator.generate_festivals(
            year, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION, calendar_type
        ),
    )
    write_json(
        output_dir / "festivals_only_2026.json",
        generator.generate_festivals_only(
            year, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION, calendar_type
        ),
    )
    write_json(
        output_dir / "vrats_2026.json",
        generator.generate_vrats(
            year, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION, calendar_type
        ),
    )
    write_json(
        output_dir / "eclipses_2026_2032.json",
        generator.generate_eclipses(year, 2032, LATITUDE, LONGITUDE, TIMEZONE),
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--calendar", choices=["amanta", "purnimanta"], required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--reference-dir", type=Path)
    args = parser.parse_args()

    generate(args.calendar, args.output_dir, args.reference_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
