#!/usr/bin/env python3
"""Birth-time rectification scan for 2005-09-19, Bhuj, 17:00-18:00 IST.

Run from the root of jayeshmepani/astrology:
    python tests/scripts/tools/rectification_2005_09_19_1707_to_1800.py

This adapts the project's existing change-point workflow. It uses the repository's
own astronomy.ephemeris, divisional-chart implementation and Jaimini engine. It does
not modify config.py or overwrite the user's existing 2002 rectification outputs.

The one-second grid detects categorical chart changes; bisection refines each trigger
inside its one-second bracket to microsecond resolution (numerical chart-function
precision still sets the practical limit). It records the repository's configured
DIVISIONS, including high divisions. All divisional-chart house numbers are whole-sign
houses derived from the Ascendant of that same division.

D1 nakshatra/pada is the natal nakshatra. A second, explicitly labelled, derived
nakshatra/pada is also emitted for the transformed longitude in each varga; treat
that as coordinate metadata, not a claim that every varga traditionally uses its own
nakshatra placement.
"""

from __future__ import annotations

import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.constants import ZODIAC_SIGNS
from astrology.horoscope.divisional import divisional
from astrology.jaimini.engine import all_arudhas, chara_karakas
from astronomy.ephemeris import get_ascendant, get_full_orbital_data
from config import BIRTH, DIVISIONS

BIRTH_DATE = (2005, 9, 19)
START_TIME = (17, 0, 0)
END_TIME = (18, 0, 0)
TIMEZONE = "Asia/Kolkata"
LATITUDE = 23.250000
LONGITUDE = 69.666667
ALTITUDE = 110.0
PLACE = "Bhuj, Gujarat, India"

PLANETS = [
    "Sun",
    "Moon",
    "Mars",
    "Mercury",
    "Jupiter",
    "Venus",
    "Saturn",
    "Rahu",
    "Ketu",
]
CHART_DIVISIONS = sorted({int(n) for n in DIVISIONS} | {1})
OUTPUT_DIR = ROOT / "output" / "rectification" / "2005_09_19_17_00_to_18_00"

# Standard 27-nakshatra sequence (Abhijit is intentionally not included here).
NAKSHATRAS = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashirsha",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]
NAKSHATRA_LORDS = [
    "Ketu",
    "Venus",
    "Sun",
    "Moon",
    "Mars",
    "Rahu",
    "Jupiter",
    "Saturn",
    "Mercury",
] * 3
NAKSHATRA_SPAN = 360.0 / 27.0
PADA_SPAN = NAKSHATRA_SPAN / 4.0

KARAKA_SHORT = {
    "AK": "Atmakaraka",
    "AmK": "Amatyakaraka",
    "BK": "Bhratrikaraka",
    "MK": "Matrikaraka",
    "PK": "Putrakaraka",
    "GK": "Gnatikaraka",
    "DK": "Darakaraka",
}


def birth_for_dt(dt: datetime) -> dict[str, Any]:
    birth = dict(BIRTH)
    birth.update(
        {
            "year": BIRTH_DATE[0],
            "month": BIRTH_DATE[1],
            "day": BIRTH_DATE[2],
            "hour": dt.hour,
            "minute": dt.minute,
            "second": dt.second,
            "microsecond": dt.microsecond,
            "timezone": TIMEZONE,
            "latitude": LATITUDE,
            "longitude": LONGITUDE,
            "altitude": ALTITUDE,
            "place": PLACE,
        }
    )
    # Avoid inherited historical local-mean-time configuration, if ever enabled.
    birth.pop("utc_offset_seconds", None)
    birth.pop("time_system", None)
    return birth


def sign_name(sign_idx: int) -> str:
    return ZODIAC_SIGNS[int(sign_idx) % 12]


def sign_idx(lon: float) -> int:
    return int(lon / 30.0) % 12


def sign_degree(lon: float) -> float:
    return lon % 30.0


def nakshatra_info(lon: float) -> dict[str, Any]:
    x = lon % 360.0
    idx = min(26, int(x / NAKSHATRA_SPAN))
    within = x - idx * NAKSHATRA_SPAN
    pada = min(4, int(within / PADA_SPAN) + 1)
    return {
        "name": NAKSHATRAS[idx],
        "index_1based": idx + 1,
        "pada": pada,
        "lord": NAKSHATRA_LORDS[idx],
        "longitude_within_nakshatra_deg": within,
    }


def house_from_lagna(planet_lon: float, asc_lon: float) -> int:
    return ((sign_idx(planet_lon) - sign_idx(asc_lon)) % 12) + 1


def chart_point(lon: float, asc_lon: float) -> dict[str, Any]:
    s = sign_idx(lon)
    n = nakshatra_info(lon)
    return {
        "longitude_deg": lon,
        "sign": sign_name(s),
        "sign_index_0based": s,
        "degree_in_sign": sign_degree(lon),
        "whole_sign_house": house_from_lagna(lon, asc_lon),
        "derived_nakshatra": n["name"],
        "derived_nakshatra_pada": n["pada"],
        "derived_nakshatra_lord": n["lord"],
    }


def karaka_order(planets: dict[str, float], scheme: str) -> dict[str, Any]:
    mapping = chara_karakas(planets, scheme=scheme)
    values = []
    for planet, lon in planets.items():
        if planet == "Ketu" or (scheme == "7" and planet == "Rahu"):
            continue
        d = sign_degree(lon)
        effective = 30.0 - d if planet == "Rahu" else d
        values.append(
            {
                "planet": planet,
                "longitude_deg": lon,
                "degree_in_sign": d,
                "effective_degree_for_ranking": effective,
            }
        )
    values.sort(key=lambda item: item["effective_degree_for_ranking"], reverse=True)
    return {"role_map": mapping, "ranked_planets": values}


def compute_snapshot(dt: datetime) -> tuple[dict[str, Any], dict[str, Any]]:
    birth = birth_for_dt(dt)
    longitudes, latitudes, speeds = get_full_orbital_data(birth)
    asc = get_ascendant(birth)
    asc_nak = nakshatra_info(asc)
    arudhas = all_arudhas(asc, longitudes)

    planets_d1 = {}
    for p in PLANETS:
        lon = longitudes[p]
        planets_d1[p] = {
            **chart_point(lon, asc),
            "latitude_deg": latitudes.get(p),
            "speed_deg_per_day": speeds.get(p),
            "natal_nakshatra": nakshatra_info(lon),
        }

    charts: dict[str, Any] = {}
    categorical: dict[str, Any] = {}
    asc_s = sign_idx(asc)
    categorical["D1 Asc sign"] = sign_name(asc_s)
    categorical["D1 Asc nakshatra"] = asc_nak["name"]
    categorical["D1 Asc pada"] = asc_nak["pada"]

    for p in PLANETS:
        pt = planets_d1[p]
        for field in ("sign", "whole_sign_house"):
            categorical[f"D1 {p} {field}"] = pt[field]
        categorical[f"D1 {p} nakshatra"] = pt["natal_nakshatra"]["name"]
        categorical[f"D1 {p} pada"] = pt["natal_nakshatra"]["pada"]

    for n in CHART_DIVISIONS:
        a_sign, a_deg = divisional(asc, n)
        asc_varga_lon = a_sign * 30.0 + a_deg
        asc_varga = {
            **chart_point(asc_varga_lon, asc_varga_lon),
            "sign": sign_name(a_sign),
            "degree_in_sign": a_deg,
            "longitude_deg_in_varga": asc_varga_lon,
        }
        chart_payload = {"ascendant": asc_varga, "planets": {}}
        categorical[f"D{n} Asc sign"] = asc_varga["sign"]
        for p in PLANETS:
            v_sign, v_deg = divisional(longitudes[p], n)
            v_lon = v_sign * 30.0 + v_deg
            point = {
                **chart_point(v_lon, asc_varga_lon),
                "sign": sign_name(v_sign),
                "sign_index_0based": v_sign,
                "degree_in_sign": v_deg,
                "longitude_deg_in_varga": v_lon,
                "natal_longitude_deg": longitudes[p],
                "natal_sign": sign_name(sign_idx(longitudes[p])),
                "natal_degree_in_sign": sign_degree(longitudes[p]),
                "natal_nakshatra": nakshatra_info(longitudes[p]),
            }
            chart_payload["planets"][p] = point
            categorical[f"D{n} {p} sign"] = point["sign"]
            categorical[f"D{n} {p} house"] = point["whole_sign_house"]
            # These are derived coordinates in the transformed chart, not natal nakshatras.
            categorical[f"D{n} {p} derived_nakshatra"] = point["derived_nakshatra"]
            categorical[f"D{n} {p} derived_pada"] = point["derived_nakshatra_pada"]
        charts[f"D{n}"] = chart_payload

    karakas7 = karaka_order(longitudes, "7")
    karakas8 = karaka_order(longitudes, "8")
    for scheme, data in (("7", karakas7), ("8", karakas8)):
        for role, planet in data["role_map"].items():
            categorical[f"Chara Karakas {scheme} {role}"] = planet

    arudha_signs = {key: sign_name(int(value / 30.0)) for key, value in arudhas.items()}
    for key, value in arudha_signs.items():
        categorical[f"Arudha {key}"] = value

    swamsha_planet = karakas7["role_map"].get("Atmakaraka")
    swamsha = (
        charts["D9"]["planets"][swamsha_planet]["sign"] if swamsha_planet else None
    )
    categorical["Swamsha_Karakamsha D7-scheme AK"] = swamsha or ""

    snapshot = {
        "timestamp_local": dt.isoformat(timespec="microseconds"),
        "timezone": TIMEZONE,
        "birth_date": f"{BIRTH_DATE[0]:04d}-{BIRTH_DATE[1]:02d}-{BIRTH_DATE[2]:02d}",
        "location": {
            "place": PLACE,
            "latitude": LATITUDE,
            "longitude": LONGITUDE,
            "altitude_m": ALTITUDE,
        },
        "ayanamsa_mode": "The repository config.py setting (currently TRUE_LAHIRI on main; verify before running)",
        "ascendant_d1": {
            **chart_point(asc, asc),
            "longitude_deg": asc,
            "degree_in_sign": sign_degree(asc),
            "natal_nakshatra": asc_nak,
        },
        "planets_d1": planets_d1,
        "divisional_charts": charts,
        "jaimini_chara_karakas_7": karakas7,
        "jaimini_chara_karakas_8": karakas8,
        "jaimini_arudha_pada_longitudes_deg": arudhas,
        "jaimini_arudha_pada_signs": arudha_signs,
        "swamsha_karakamsha_from_7_karaka_AK": swamsha,
        "conventions": {
            "houses": "whole-sign, relative to each chart's own Ascendant sign",
            "natal_nakshatra": "standard 27-nakshatra sequence; Abhijit excluded",
            "varga_nakshatra_fields": "derived metadata from transformed varga longitude; not a claim that all vargas traditionally use independent nakshatras",
            "divisional_algorithms": "the repository's astrology.horoscope.divisional.divisional implementation",
            "chara_karakas": "the repository's astrology.jaimini.engine.chara_karakas; both 7- and 8-karaka schemes recorded",
        },
    }
    return snapshot, categorical


def find_trigger(lo: datetime, hi: datetime, old_state: dict[str, Any]) -> datetime:
    """Find earliest microsecond in (lo, hi] whose categorical state differs."""
    lo_us = 0
    span_us = int((hi - lo).total_seconds() * 1_000_000)
    left, right = 1, span_us
    answer = span_us
    while left <= right:
        mid = (left + right) // 2
        probe = lo + timedelta(microseconds=mid)
        _, state = compute_snapshot(probe)
        if state == old_state:
            left = mid + 1
        else:
            answer = mid
            right = mid - 1
    return lo + timedelta(microseconds=answer)


def time_label(dt: datetime) -> str:
    return dt.strftime("%H:%M:%S.%f")


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    snapshots_dir = OUTPUT_DIR / "full_chart_snapshots"
    snapshots_dir.mkdir(parents=True, exist_ok=True)

    start = datetime(*BIRTH_DATE, *START_TIME)
    end = datetime(*BIRTH_DATE, *END_TIME)
    step = timedelta(seconds=1)

    start_snapshot, state = compute_snapshot(start)
    first_state = dict(state)
    event_rows: list[dict[str, Any]] = []
    manifest: list[dict[str, Any]] = []
    snapshot_times: dict[str, datetime] = {
        time_label(start): start,
        time_label(end): end,
    }

    prev_grid = start
    prev_state = state
    current = start + step
    while current <= end:
        _, current_state = compute_snapshot(current)
        if current_state != prev_state:
            trigger = find_trigger(prev_grid, current, prev_state)
            trigger_snapshot, trigger_state = compute_snapshot(trigger)
            changes = [
                {
                    "field": key,
                    "old": prev_state.get(key),
                    "new": trigger_state.get(key),
                }
                for key in sorted(trigger_state)
                if prev_state.get(key) != trigger_state.get(key)
            ]
            event_rows.append(
                {
                    "Time_local_IST": time_label(trigger),
                    "Previous_grid_sample": time_label(prev_grid),
                    "Next_grid_sample": time_label(current),
                    "Change_count": len(changes),
                    "Changed_fields": "; ".join(
                        f"{c['field']}: {c['old']} -> {c['new']}" for c in changes
                    ),
                    "Changes_JSON": json.dumps(changes, ensure_ascii=False),
                    "D1_Asc": trigger_snapshot["ascendant_d1"]["sign"],
                    "D1_Asc_degree_in_sign": trigger_snapshot["ascendant_d1"][
                        "degree_in_sign"
                    ],
                    "D9_Asc": trigger_snapshot["divisional_charts"]
                    .get("D9", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "D10_Asc": trigger_snapshot["divisional_charts"]
                    .get("D10", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "D20_Asc": trigger_snapshot["divisional_charts"]
                    .get("D20", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "D24_Asc": trigger_snapshot["divisional_charts"]
                    .get("D24", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "D27_Asc": trigger_snapshot["divisional_charts"]
                    .get("D27", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "D30_Asc": trigger_snapshot["divisional_charts"]
                    .get("D30", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "D60_Asc": trigger_snapshot["divisional_charts"]
                    .get("D60", {})
                    .get("ascendant", {})
                    .get("sign", ""),
                    "AK_7": trigger_snapshot["jaimini_chara_karakas_7"]["role_map"].get(
                        "Atmakaraka", ""
                    ),
                    "AmK_7": trigger_snapshot["jaimini_chara_karakas_7"][
                        "role_map"
                    ].get("Amatyakaraka", ""),
                    "DK_7": trigger_snapshot["jaimini_chara_karakas_7"]["role_map"].get(
                        "Darakaraka", ""
                    ),
                    "AK_8": trigger_snapshot["jaimini_chara_karakas_8"]["role_map"].get(
                        "Atmakaraka", ""
                    ),
                    "DK_8": trigger_snapshot["jaimini_chara_karakas_8"]["role_map"].get(
                        "Darakaraka", ""
                    ),
                    "Swamsha_Karakamsha": trigger_snapshot[
                        "swamsha_karakamsha_from_7_karaka_AK"
                    ]
                    or "",
                    "UL": trigger_snapshot["jaimini_arudha_pada_signs"].get("UL", ""),
                    "A7": trigger_snapshot["jaimini_arudha_pada_signs"].get("A7", ""),
                    "AL": trigger_snapshot["jaimini_arudha_pada_signs"].get("AL", ""),
                }
            )
            snapshot_times[time_label(trigger)] = trigger
            prev_state = trigger_state
        else:
            prev_state = current_state
        prev_grid = current
        current += step

    # Save exact full snapshots at every categorical change point plus endpoints.
    for label, dt in sorted(snapshot_times.items(), key=lambda item: item[1]):
        snapshot, _ = compute_snapshot(dt)
        stamp = dt.strftime("%H_%M_%S_%f")
        filename = f"snapshot_{stamp}.json"
        write_json(snapshots_dir / filename, snapshot)
        manifest.append(
            {
                "time_local_IST": label,
                "file": f"full_chart_snapshots/{filename}",
                "is_change_point": label not in {time_label(start), time_label(end)},
            }
        )

    # Derive stable zones from exact event times; endpoint entries are always included.
    def parse_local_label(label: str) -> datetime:
        clock = datetime.strptime(label, "%H:%M:%S.%f")
        return datetime(
            BIRTH_DATE[0],
            BIRTH_DATE[1],
            BIRTH_DATE[2],
            clock.hour,
            clock.minute,
            clock.second,
            clock.microsecond,
        )

    points = (
        [(start, "START")]
        + [
            (parse_local_label(r["Time_local_IST"]), r["Changed_fields"])
            for r in event_rows
        ]
        + [(end, "END")]
    )
    points.sort(key=lambda pair: pair[0])
    stable_zones = []
    for (left, left_label), (right, right_label) in zip(points, points[1:]):
        if right > left:
            stable_zones.append(
                {
                    "start_local_IST": time_label(left),
                    "end_local_IST": time_label(right),
                    "duration_seconds": (right - left).total_seconds(),
                    "state_after_start_change": left_label,
                    "next_change": right_label,
                }
            )

    write_json(OUTPUT_DIR / "change_points_1s.json", event_rows)
    write_json(OUTPUT_DIR / "stable_zones.json", stable_zones)
    write_json(OUTPUT_DIR / "snapshot_manifest.json", manifest)
    with (OUTPUT_DIR / "change_points_1s.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:
        if event_rows:
            writer = csv.DictWriter(f, fieldnames=list(event_rows[0].keys()))
            writer.writeheader()
            writer.writerows(event_rows)

    summary = {
        "date": "2005-09-19",
        "time_range_local_IST": [time_label(start), time_label(end)],
        "analysis_focus_note": "The interval begins at 17:00 rather than assuming 17:07 is the exact D1 Ascendant transition; use the JME-computed D1 boundary to delimit the Capricorn/Aquarius subwindows.",
        "timezone": TIMEZONE,
        "place": PLACE,
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "division_set_used": CHART_DIVISIONS,
        "sampling_grid_seconds": 1,
        "trigger_refinement": "binary search within each 1-second bracket to microsecond resolution",
        "change_point_count": len(event_rows),
        "snapshot_count": len(manifest),
        "stable_zone_count": len(stable_zones),
        "first_state_signature_fields": len(first_state),
        "outputs": [
            "change_points_1s.csv",
            "change_points_1s.json",
            "stable_zones.json",
            "snapshot_manifest.json",
            "full_chart_snapshots/",
        ],
        "warning": "This is a computed chart-state change-point dataset, not an automatic personality score or proof of a birth time. Review the repository's divisional rules and configured ayanamsha before interpretation.",
    }
    write_json(OUTPUT_DIR / "summary.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
