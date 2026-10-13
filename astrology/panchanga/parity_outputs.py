import datetime
import json
import logging
from pathlib import Path
from typing import Any

import pytz

logger = logging.getLogger(__name__)


def default_reference_dir(root: Path, calendar_type: str) -> Path | None:
    candidates = [
        root.parent / "panchang-core" / "scripts" / "output" / calendar_type / "en",
        root.parent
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


def load_reference_now(
    reference_dir: Path | None, timezone: str
) -> datetime.datetime | None:
    if reference_dir is None:
        return None

    today_file = reference_dir / "today.json"
    if not today_file.is_file():
        return None

    payload = json.loads(today_file.read_text(encoding="utf-8"))
    value = payload.get("today", {}).get("input_now")
    if not value:
        return None

    tzinfo = pytz.timezone(timezone)
    parsed = datetime.datetime.fromisoformat(str(value))
    if parsed.tzinfo is None:
        return tzinfo.localize(parsed)
    return parsed.astimezone(tzinfo)


def load_reference_payload(reference_dir: Path | None, filename: str) -> dict | None:
    if reference_dir is None:
        return None
    path = reference_dir / filename
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )


def generate_panchanga_parity_outputs(
    generator,
    output_dir: Path,
    *,
    root: Path,
    calendar_type: str,
    latitude: float,
    longitude: float,
    timezone: str,
    elevation: float = 0.0,
    year: int = 2026,
    month: int = 6,
    eclipse_end_year: int = 2032,
    current_at: datetime.datetime | None = None,
) -> list[Path]:
    del root
    if current_at is None:
        from astrology.runtime_clock import run_now_utc

        current_at = run_now_utc().astimezone(pytz.timezone(timezone))

    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info("  [parity] Generating today.json ...")
    today = generator.generate_today_panchang(
        latitude,
        longitude,
        timezone,
        elevation,
        calendar_type,
        current_at=current_at,
    )

    logger.info("  [parity] Generating festivals_%d.json ...", year)
    festivals_payload = generator.generate_festivals(
        year, latitude, longitude, timezone, elevation, calendar_type
    )

    logger.info("  [parity] Generating month_%d_%02d.json ...", year, month)
    month_payload = generator.generate_month_calendar(
        year, month, latitude, longitude, timezone, elevation, calendar_type
    )

    logger.info("  [parity] Generating festivals_only_%d.json ...", year)
    festivals_only_payload = generator.generate_festivals_only(
        year, latitude, longitude, timezone, elevation, calendar_type
    )

    logger.info("  [parity] Generating vrats_%d.json ...", year)
    vrats_payload = generator.generate_vrats(
        year, latitude, longitude, timezone, elevation, calendar_type
    )

    logger.info("  [parity] Generating eclipses_%d_%d.json ...", year, eclipse_end_year)
    eclipses_payload = generator.generate_eclipses(
        year, eclipse_end_year, latitude, longitude, timezone
    )

    generated = [
        (output_dir / "today.json", today),
        (output_dir / f"month_{year}_{month:02d}.json", month_payload),
        (output_dir / f"festivals_{year}.json", festivals_payload),
        (output_dir / f"festivals_only_{year}.json", festivals_only_payload),
        (output_dir / f"vrats_{year}.json", vrats_payload),
        (output_dir / f"eclipses_{year}_{eclipse_end_year}.json", eclipses_payload),
    ]

    for path, payload in generated:
        write_json(path, payload)
        logger.info("  [parity] Written %s", path.name)

    return [path for path, _ in generated]
