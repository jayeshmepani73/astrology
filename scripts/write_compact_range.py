#!/usr/bin/env python3
"""Generate compact festivals/vrats for a month range (parity with panchang-core).

Usage:
  python scripts/write_compact_range.py --from=10-2025 --to=12-2027 --amanta
  python scripts/write_compact_range.py --from=10-2025 --to=12-2027 --purnimanta
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

import os

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ.setdefault("JME_RUNTIME_ENGINE", "JPL")
_kernel = ROOT / "data" / "de440.bsp"
if not _kernel.is_file():
    _kernel = (
        ROOT.parent
        / "astro_packages"
        / "user-ffi-wrappers"
        / "panchang-core"
        / "data"
        / "de440.bsp"
    )
os.environ.setdefault("JME_KERNEL_PATH", str(_kernel))

from astrology.panchanga.output_generator import OutputGeneratorService  # noqa: E402
from astrology.panchanga.panchang_service import PanchangService  # noqa: E402
from astronomy import jme_compat as jme  # noqa: E402
from astronomy.eclipse_service import EclipseService  # noqa: E402

LAT = 23.2472446
LON = 69.668339
TZ = "Asia/Kolkata"
ELEV = 0.0


def parse_month(value: str, option: str) -> dt.date:
    m = re.fullmatch(r"(0[1-9]|1[0-2])-(\d{4})", value)
    if not m:
        raise SystemExit(f"Invalid {option}={value} (expected MM-YYYY)")
    return dt.date(int(m.group(2)), int(m.group(1)), 1)


def last_day_of_month(d: dt.date) -> dt.date:
    if d.month == 12:
        return dt.date(d.year, 12, 31)
    return dt.date(d.year, d.month + 1, 1) - dt.timedelta(days=1)


def date_in_range(date_s: str, start: dt.date, end: dt.date) -> bool:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_s):
        return False
    d = dt.date.fromisoformat(date_s)
    return start <= d <= end


def compact_by_date(
    by_date: dict[str, Any], start: dt.date, end: dt.date
) -> list[dict[str, Any]]:
    grouped: dict[str, dict[str, Any]] = {}
    for date_s, entries in (by_date or {}).items():
        if not date_in_range(str(date_s), start, end):
            continue
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            name = str(entry.get("name") or entry.get("name_key") or "").strip()
            if not name:
                continue
            key = str(entry.get("name_key") or name).strip()
            rec = grouped.setdefault(
                key, {"name": name, "aliases": set(), "dates": set()}
            )
            rec["name"] = name
            for alias in entry.get("aliases") or []:
                a = str(alias).strip()
                if a and a != name:
                    rec["aliases"].add(a)
            rec["dates"].add(str(date_s))

    out: list[dict[str, Any]] = []
    for key in sorted(grouped.keys(), key=lambda s: s.casefold()):
        rec = grouped[key]
        out.append(
            {
                "name": rec["name"],
                "aliases": sorted(rec["aliases"]),
                "dates": sorted(rec["dates"]),
            }
        )
    return out


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="from_m", default="10-2025")
    ap.add_argument("--to", dest="to_m", default="12-2027")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--amanta", action="store_const", const="amanta", dest="calendar")
    g.add_argument(
        "--purnimanta", action="store_const", const="purnimanta", dest="calendar"
    )
    ap.set_defaults(calendar="amanta")
    args = ap.parse_args()

    start = parse_month(args.from_m, "--from")
    end = last_day_of_month(parse_month(args.to_m, "--to"))
    calendar = args.calendar

    print(
        f"Generating compact {calendar} festivals/vrats "
        f"{args.from_m} → {args.to_m} (Bhuj)…",
        flush=True,
    )

    panchang = PanchangService(jme)
    eclipses = EclipseService(jme)
    gen = OutputGeneratorService(panchang, eclipses)

    festival_by_date: dict[str, Any] = {}
    vrat_by_date: dict[str, Any] = {}

    for year in range(start.year, end.year + 1):
        print(f"  year {year} festivals…", flush=True)
        fest = gen.generate_festivals_only(
            year=year,
            lat=LAT,
            lon=LON,
            tz=TZ,
            elevation=ELEV,
            calendar_type=calendar,
        )
        festival_by_date.update(fest.get("festivals", {}).get("by_date") or {})

        print(f"  year {year} vrats…", flush=True)
        vrats = gen.generate_vrats(
            year=year,
            lat=LAT,
            lon=LON,
            tz=TZ,
            elevation=ELEV,
            calendar_type=calendar,
        )
        # shape may be vrats.by_date or by_date
        block = vrats.get("vrats") if isinstance(vrats.get("vrats"), dict) else vrats
        if isinstance(block, dict):
            vrat_by_date.update(block.get("by_date") or {})

    meta = {
        "calendar_type": calendar,
        "from": args.from_m,
        "to": args.to_m,
        "location": {
            "city": "Bhuj",
            "country": "IN",
            "latitude": LAT,
            "longitude": LON,
            "timezone": TZ,
            "elevation": ELEV,
        },
        "source": "astrology compact range vs panchang-core",
    }

    range_slug = (
        f"{start.year}_{start.month:02d}_to_{end.year}_{end.month:02d}"
    )
    out_dir = ROOT / "output" / "parity" / calendar
    fest_path = out_dir / f"compact_festivals_{range_slug}.json"
    vrat_path = out_dir / f"compact_vrats_{range_slug}.json"

    fest_items = compact_by_date(festival_by_date, start, end)
    vrat_items = compact_by_date(vrat_by_date, start, end)

    write_json(
        fest_path,
        {"meta": {**meta, "type": "compact_festivals"}, "festivals": fest_items},
    )
    write_json(
        vrat_path,
        {"meta": {**meta, "type": "compact_vrats"}, "vrats": vrat_items},
    )

    print("Written:")
    print(f"  {fest_path} ({len(fest_items)} festivals)")
    print(f"  {vrat_path} ({len(vrat_items)} vrats)")


if __name__ == "__main__":
    main()
