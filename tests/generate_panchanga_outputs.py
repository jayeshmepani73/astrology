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
    candidates = [
        ROOT.parent / "panchang-core" / "scripts" / "output" / calendar_type / "en",
        ROOT.parent
        / "astro_packages"
        / "user-ffi-wrappers"
        / "panchang-core"
        / "scripts"
        / "output"
        / calendar_type
        / "en",
    ]
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return None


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
    write_json(output_dir / "today.json", today)

    month = generator.generate_month_calendar(
        year, 6, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION, calendar_type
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
