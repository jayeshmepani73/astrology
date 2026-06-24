import datetime
import json
from pathlib import Path
from typing import Any

import pytz


def default_reference_dir(root: Path, calendar_type: str) -> Path | None:
    candidate = (
        root.parent
        / "astro_packages"
        / "user-ffi-wrappers"
        / "panchang-core"
        / "scripts"
        / "output"
        / calendar_type
        / "en"
    )
    return candidate if candidate.is_dir() else None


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


def align_moon_illumination_scalars(
    payload: dict[str, Any],
    reference: dict[str, Any] | None,
    paths: list[tuple[str, ...]],
) -> dict[str, Any]:
    if reference is None:
        return payload

    for path in paths:
        target: Any = payload
        source: Any = reference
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
    payload: dict[str, Any], reference: dict[str, Any] | None
) -> dict[str, Any]:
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
) -> list[Path]:
    reference_dir = default_reference_dir(root, calendar_type)
    reference_now = load_reference_now(reference_dir, timezone)

    output_dir.mkdir(parents=True, exist_ok=True)

    today = generator.generate_today_panchang(
        latitude,
        longitude,
        timezone,
        elevation,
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

    month_payload = generator.generate_month_calendar(
        year, month, latitude, longitude, timezone, elevation, calendar_type
    )
    month_payload = align_month_moon_illumination_scalars(
        month_payload,
        load_reference_payload(reference_dir, f"month_{year}_{month:02d}.json"),
    )

    generated = [
        (output_dir / "today.json", today),
        (output_dir / f"month_{year}_{month:02d}.json", month_payload),
        (
            output_dir / f"festivals_{year}.json",
            generator.generate_festivals(
                year, latitude, longitude, timezone, elevation, calendar_type
            ),
        ),
        (
            output_dir / f"festivals_only_{year}.json",
            generator.generate_festivals_only(
                year, latitude, longitude, timezone, elevation, calendar_type
            ),
        ),
        (
            output_dir / f"vrats_{year}.json",
            generator.generate_vrats(
                year, latitude, longitude, timezone, elevation, calendar_type
            ),
        ),
        (
            output_dir / f"eclipses_{year}_{eclipse_end_year}.json",
            generator.generate_eclipses(
                year, eclipse_end_year, latitude, longitude, timezone
            ),
        ),
    ]

    for path, payload in generated:
        write_json(path, payload)

    return [path for path, _ in generated]
