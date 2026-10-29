#!/usr/bin/env python3
"""Birth-time rectification scan for 2005-09-19, Bhuj, 17:00-18:00 IST.

Run from the astrology repository root:
    python output/rectification/2005_09_19_17_07_to_18_00/run_rectification.py

Samples every whole minute, then walks every second inside a minute whose
categorical chart state changed. Does not modify config.py and does not read
or write any other rectification case.

Coordinates are the ones stated for this case: 23.25 N, 69.67 E. Altitude
110 m is the repository's Bhuj station height; this brief did not give one.
Ayanamsa is the repository TRUE_LAHIRI setting, which is True Citra.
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

from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS
from astrology.horoscope.aspects import get_aspects_to_planet
from astrology.horoscope.divisional import divisional
from astrology.jaimini.engine import all_arudhas, chara_karakas
from astrology.utils import get_planet_dignity
from astronomy.ephemeris import (
    get_ascendant,
    get_ayanamsa,
    get_full_orbital_data,
    get_julian_day,
)

BIRTH_DATE = (2005, 9, 19)
START = datetime(2005, 9, 19, 17, 0, 0)
END = datetime(2005, 9, 19, 18, 0, 0)
FOCUS_START = datetime(2005, 9, 19, 17, 7, 0)
TIMEZONE = "Asia/Kolkata"
LATITUDE = 23.25
LONGITUDE = 69.67
ALTITUDE_M = 110.0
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
GRAHAS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
DIVISIONS = [1, 2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 40, 45, 60]
PRIMARY_DIVISIONS = [1, 9, 10, 24]
SUPPORTING_DIVISIONS = [2, 3, 4, 7, 12, 16, 20, 27, 30, 40, 45, 60]

OUTPUT_DIR = Path(__file__).resolve().parent
SNAPSHOT_DIR = OUTPUT_DIR / "full_chart_snapshots"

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


def birth_for(dt: datetime) -> dict[str, Any]:
    return {
        "year": dt.year,
        "month": dt.month,
        "day": dt.day,
        "hour": dt.hour,
        "minute": dt.minute,
        "second": dt.second,
        "microsecond": 0,
        "timezone": TIMEZONE,
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "altitude": ALTITUDE_M,
        "place": PLACE,
    }


def sign_index(lon: float) -> int:
    return int(lon % 360.0 / 30.0) % 12


def sign_name(idx: int) -> str:
    return ZODIAC_SIGNS[idx % 12]


def sign_degree(lon: float) -> float:
    return lon % 30.0


def nakshatra_of(lon: float) -> dict[str, Any]:
    x = lon % 360.0
    idx = min(26, int(x / NAKSHATRA_SPAN))
    within = x - idx * NAKSHATRA_SPAN
    pada = min(4, int(within / PADA_SPAN) + 1)
    return {
        "name": NAKSHATRAS[idx],
        "pada": pada,
        "lord": NAKSHATRA_LORDS[idx],
        "longitude_within_nakshatra_deg": within,
    }


def whole_sign_house(body_sign: int, lagna_sign: int) -> int:
    return ((body_sign - lagna_sign) % 12) + 1


def clock(dt: datetime) -> str:
    return dt.strftime("%H:%M:%S")


def stamp(dt: datetime) -> str:
    return dt.strftime("%H_%M_%S")


def conjunction_groups(signs: dict[str, str]) -> list[list[str]]:
    by_sign: dict[str, list[str]] = {}
    for planet in PLANETS:
        by_sign.setdefault(signs[planet], []).append(planet)
    groups = [members for members in by_sign.values() if len(members) >= 2]
    groups.sort(key=lambda members: members[0])
    return groups


def aspect_pairs(longitudes: dict[str, float]) -> list[str]:
    pairs = []
    for target in GRAHAS:
        for source in get_aspects_to_planet(target, longitudes):
            if source in GRAHAS:
                pairs.append(f"{source} aspects {target}")
    return sorted(pairs)


def compute(dt: datetime) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    birth = birth_for(dt)
    longitudes, latitudes, speeds = get_full_orbital_data(birth)
    asc = float(get_ascendant(birth))
    jd = float(get_julian_day(birth))
    ayanamsa = float(get_ayanamsa(jd))
    asc_sign = sign_index(asc)
    asc_nak = nakshatra_of(asc)

    planets: dict[str, Any] = {}
    signs: dict[str, str] = {}
    for name in PLANETS:
        lon = float(longitudes[name])
        sidx = sign_index(lon)
        signs[name] = sign_name(sidx)
        nak = nakshatra_of(lon)
        sun_lon = float(longitudes["Sun"])
        separation = abs(((lon - sun_lon + 180.0) % 360.0) - 180.0)
        planets[name] = {
            "longitude_deg": lon,
            "latitude_deg": float(latitudes[name]),
            "speed_deg_per_day": float(speeds[name]),
            "retrograde": float(speeds[name]) < 0.0,
            "sign": signs[name],
            "sign_index_0based": sidx,
            "degree_in_sign": sign_degree(lon),
            "dignity": get_planet_dignity(name, lon),
            "whole_sign_house": whole_sign_house(sidx, asc_sign),
            "nakshatra": nak["name"],
            "pada": nak["pada"],
            "nakshatra_lord": nak["lord"],
            "separation_from_sun_deg": separation,
        }

    charts: dict[str, Any] = {}
    for division in DIVISIONS:
        a_sign, a_deg = divisional(asc, division)
        a_sign = int(a_sign)
        chart_planets = {}
        for name in PLANETS:
            p_sign, p_deg = divisional(float(longitudes[name]), division)
            p_sign = int(p_sign)
            chart_planets[name] = {
                "sign": sign_name(p_sign),
                "degree_in_sign": float(p_deg),
                "whole_sign_house": whole_sign_house(p_sign, a_sign),
            }
        charts[f"D{division}"] = {
            "ascendant": {
                "sign": sign_name(a_sign),
                "degree_in_sign": float(a_deg),
                "longitude_in_varga_deg": a_sign * 30.0 + float(a_deg),
            },
            "planets": chart_planets,
        }

    seven = {name: float(longitudes[name]) for name in PLANETS}
    karaka7 = chara_karakas(seven, scheme="7")
    karaka8 = chara_karakas(seven, scheme="8")
    karaka_rank = {}
    for scheme, mapping in (("7", karaka7), ("8", karaka8)):
        rows = []
        for name, role in mapping.items():
            lon = float(longitudes[role])
            degree = sign_degree(lon)
            effective = (30.0 - degree) if role == "Rahu" else degree
            rows.append(
                {
                    "role": name,
                    "planet": role,
                    "degree_in_sign": degree,
                    "effective_degree": effective,
                }
            )
        karaka_rank[scheme] = rows

    arudha_longitudes = {
        key: float(value) for key, value in all_arudhas(asc, seven).items()
    }
    arudha_signs = {
        key: sign_name(sign_index(value)) for key, value in arudha_longitudes.items()
    }

    def karakamsha(mapping: dict[str, str]) -> str | None:
        ak = mapping.get("Atmakaraka")
        if not ak:
            return None
        return charts["D9"]["planets"][ak]["sign"]

    houses = []
    for house in range(1, 13):
        h_sign = (asc_sign + house - 1) % 12
        lord = SIGN_LORDS[h_sign]
        houses.append(
            {
                "house": house,
                "sign": sign_name(h_sign),
                "lord": lord,
                "lord_sign": signs[lord],
                "lord_house": planets[lord]["whole_sign_house"],
                "occupants": [
                    name
                    for name in PLANETS
                    if planets[name]["whole_sign_house"] == house
                ],
            }
        )

    snapshot = {
        "timestamp_local_ist": dt.isoformat(timespec="seconds"),
        "timezone": TIMEZONE,
        "place": PLACE,
        "latitude_deg": LATITUDE,
        "longitude_deg": LONGITUDE,
        "altitude_m": ALTITUDE_M,
        "julian_day_ut": jd,
        "ayanamsa": "TRUE_LAHIRI / True Citra (Spica at 180 degrees on the true equinox of date)",
        "ayanamsa_deg": ayanamsa,
        "ephemeris": "JPL Moshier via jpl-moshier-ephemeris-python",
        "ascendant_d1": {
            "longitude_deg": asc,
            "sign": sign_name(asc_sign),
            "degree_in_sign": sign_degree(asc),
            "nakshatra": asc_nak["name"],
            "pada": asc_nak["pada"],
            "nakshatra_lord": asc_nak["lord"],
            "longitude_within_nakshatra_deg": asc_nak["longitude_within_nakshatra_deg"],
        },
        "planets_d1": planets,
        "house_lords_whole_sign": houses,
        "conjunctions_same_sign": conjunction_groups(signs),
        "graha_drishti_seven_planets_nodes_do_not_aspect": aspect_pairs(seven),
        "divisional_charts": charts,
        "jaimini": {
            "chara_karakas_7": karaka7,
            "chara_karakas_8": karaka8,
            "ranked_7": karaka_rank["7"],
            "ranked_8": karaka_rank["8"],
            "karakamsha_7": karakamsha(karaka7),
            "karakamsha_8": karakamsha(karaka8),
            "swamsha_definition": (
                "Swamsha is recorded as the navamsha sign of the Atmakaraka, "
                "the same sign as Karakamsha. Navamsha lagna is stored separately "
                "and is not labelled Swamsha."
            ),
            "swamsha_7": karakamsha(karaka7),
            "swamsha_8": karakamsha(karaka8),
            "navamsha_lagna": charts["D9"]["ascendant"]["sign"],
            "arudha_longitudes_deg": arudha_longitudes,
            "arudha_signs": arudha_signs,
            "arudha_lord_rule": (
                "Repository all_arudhas uses the single sign lord: Mars for Scorpio, "
                "Saturn for Aquarius. Rahu and Ketu are not co-lords in this calculation."
            ),
        },
    }

    primary: dict[str, Any] = {}
    supporting: dict[str, Any] = {}
    primary["D1 Asc sign"] = sign_name(asc_sign)
    primary["D1 Asc nakshatra"] = asc_nak["name"]
    primary["D1 Asc pada"] = asc_nak["pada"]
    for name in PLANETS:
        body = planets[name]
        for field in ("sign", "whole_sign_house", "nakshatra", "pada", "dignity"):
            primary[f"D1 {name} {field}"] = body[field]
    for division in PRIMARY_DIVISIONS:
        if division == 1:
            continue
        chart = charts[f"D{division}"]
        primary[f"D{division} Asc sign"] = chart["ascendant"]["sign"]
        for name in PLANETS:
            point = chart["planets"][name]
            primary[f"D{division} {name} sign"] = point["sign"]
            primary[f"D{division} {name} house"] = point["whole_sign_house"]
    for scheme, mapping in (("7", karaka7), ("8", karaka8)):
        for role, planet in mapping.items():
            primary[f"Karaka{scheme} {role}"] = planet
    primary["Karakamsha7"] = snapshot["jaimini"]["karakamsha_7"] or ""
    primary["Karakamsha8"] = snapshot["jaimini"]["karakamsha_8"] or ""
    for key in ("AL", "A7", "UL"):
        primary[f"Arudha {key}"] = arudha_signs[key]
    for division in SUPPORTING_DIVISIONS:
        chart = charts[f"D{division}"]
        supporting[f"D{division} Asc sign"] = chart["ascendant"]["sign"]
        for name in PLANETS:
            point = chart["planets"][name]
            supporting[f"D{division} {name} sign"] = point["sign"]
            supporting[f"D{division} {name} house"] = point["whole_sign_house"]
    return snapshot, primary, supporting


def changed_fields(old: dict[str, Any], new: dict[str, Any]) -> list[dict[str, Any]]:
    keys = sorted(set(old) | set(new))
    return [
        {"field": key, "old": old.get(key), "new": new.get(key)}
        for key in keys
        if old.get(key) != new.get(key)
    ]


def write_json(path: Path, data: Any) -> None:
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def decision_card(snapshot: dict[str, Any]) -> dict[str, Any]:
    planets = snapshot["planets_d1"]
    charts = snapshot["divisional_charts"]
    jaimini = snapshot["jaimini"]
    return {
        "time_local_ist": snapshot["timestamp_local_ist"][11:19],
        "ayanamsa_deg": snapshot["ayanamsa_deg"],
        "ascendant": snapshot["ascendant_d1"],
        "planets": {
            name: {
                "longitude_deg": body["longitude_deg"],
                "sign": body["sign"],
                "degree_in_sign": body["degree_in_sign"],
                "house": body["whole_sign_house"],
                "nakshatra": body["nakshatra"],
                "pada": body["pada"],
                "dignity": body["dignity"],
                "retrograde": body["retrograde"],
            }
            for name, body in planets.items()
        },
        "houses": snapshot["house_lords_whole_sign"],
        "conjunctions_same_sign": snapshot["conjunctions_same_sign"],
        "graha_drishti": snapshot["graha_drishti_seven_planets_nodes_do_not_aspect"],
        "d9_asc": charts["D9"]["ascendant"]["sign"],
        "d10_asc": charts["D10"]["ascendant"]["sign"],
        "d24_asc": charts["D24"]["ascendant"]["sign"],
        "supporting_asc": {
            key: charts[key]["ascendant"]["sign"]
            for key in (
                "D2",
                "D3",
                "D4",
                "D7",
                "D12",
                "D16",
                "D20",
                "D27",
                "D30",
                "D40",
                "D45",
                "D60",
            )
        },
        "varga_planet_houses": {
            key: {
                name: point["whole_sign_house"]
                for name, point in charts[key]["planets"].items()
            }
            for key in ("D9", "D10", "D24", "D3", "D4", "D12", "D20", "D27", "D30")
        },
        "varga_planet_signs": {
            key: {name: point["sign"] for name, point in charts[key]["planets"].items()}
            for key in ("D9", "D10", "D24")
        },
        "karaka7": jaimini["chara_karakas_7"],
        "karaka8": jaimini["chara_karakas_8"],
        "karakamsha_7": jaimini["karakamsha_7"],
        "karakamsha_8": jaimini["karakamsha_8"],
        "navamsha_lagna": jaimini["navamsha_lagna"],
        "AL": jaimini["arudha_signs"]["AL"],
        "A7": jaimini["arudha_signs"]["A7"],
        "UL": jaimini["arudha_signs"]["UL"],
    }


def zones_from(points: list[tuple[datetime, str]]) -> list[dict[str, Any]]:
    rows = []
    for (left, left_label), (right, _right_label) in zip(points, points[1:]):
        if right <= left:
            continue
        rows.append(
            {
                "start_local_ist": clock(left),
                "end_local_ist": clock(right),
                "duration_seconds": int((right - left).total_seconds()),
                "opened_by": left_label,
            }
        )
    return rows


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    minute_states: list[tuple[datetime, dict[str, Any], dict[str, Any]]] = []
    minute_rows: list[dict[str, Any]] = []
    current = START
    while current <= END:
        snapshot, primary, supporting = compute(current)
        minute_states.append((current, primary, supporting))
        asc = snapshot["ascendant_d1"]
        minute_rows.append(
            {
                "time_local_ist": clock(current),
                "asc_longitude_deg": repr(asc["longitude_deg"]),
                "asc_sign": asc["sign"],
                "asc_degree_in_sign": repr(asc["degree_in_sign"]),
                "asc_nakshatra": asc["nakshatra"],
                "asc_pada": asc["pada"],
                "d9_asc": snapshot["divisional_charts"]["D9"]["ascendant"]["sign"],
                "d10_asc": snapshot["divisional_charts"]["D10"]["ascendant"]["sign"],
                "d24_asc": snapshot["divisional_charts"]["D24"]["ascendant"]["sign"],
                "d3_asc": snapshot["divisional_charts"]["D3"]["ascendant"]["sign"],
                "d4_asc": snapshot["divisional_charts"]["D4"]["ascendant"]["sign"],
                "d12_asc": snapshot["divisional_charts"]["D12"]["ascendant"]["sign"],
                "d20_asc": snapshot["divisional_charts"]["D20"]["ascendant"]["sign"],
                "d27_asc": snapshot["divisional_charts"]["D27"]["ascendant"]["sign"],
                "d30_asc": snapshot["divisional_charts"]["D30"]["ascendant"]["sign"],
                "d60_asc": snapshot["divisional_charts"]["D60"]["ascendant"]["sign"],
                "ak7": snapshot["jaimini"]["chara_karakas_7"].get("Atmakaraka", ""),
                "dk7": snapshot["jaimini"]["chara_karakas_7"].get("Darakaraka", ""),
                "ak8": snapshot["jaimini"]["chara_karakas_8"].get("Atmakaraka", ""),
                "dk8": snapshot["jaimini"]["chara_karakas_8"].get("Darakaraka", ""),
                "karakamsha7": snapshot["jaimini"]["karakamsha_7"] or "",
                "karakamsha8": snapshot["jaimini"]["karakamsha_8"] or "",
                "AL": snapshot["jaimini"]["arudha_signs"]["AL"],
                "A7": snapshot["jaimini"]["arudha_signs"]["A7"],
                "UL": snapshot["jaimini"]["arudha_signs"]["UL"],
                "ayanamsa_deg": repr(snapshot["ayanamsa_deg"]),
            }
        )
        current += timedelta(minutes=1)

    transitions: list[dict[str, Any]] = []
    snapshot_times = {START, END, FOCUS_START}
    for (left, left_primary, left_supporting), (
        right,
        right_primary,
        right_supporting,
    ) in zip(minute_states, minute_states[1:]):
        if left_primary == right_primary and left_supporting == right_supporting:
            continue
        prev_dt = left
        prev_primary = left_primary
        prev_supporting = left_supporting
        for second in range(1, 61):
            probe = left + timedelta(seconds=second)
            _snapshot, primary, supporting = compute(probe)
            primary_changes = changed_fields(prev_primary, primary)
            supporting_changes = changed_fields(prev_supporting, supporting)
            if not primary_changes and not supporting_changes:
                continue
            transitions.append(
                {
                    "time_local_ist": clock(probe),
                    "previous_second": clock(prev_dt),
                    "primary_change_count": len(primary_changes),
                    "supporting_change_count": len(supporting_changes),
                    "primary_changes": primary_changes,
                    "supporting_changes": supporting_changes,
                    "changed_fields": "; ".join(
                        f"{row['field']}: {row['old']} -> {row['new']}"
                        for row in primary_changes + supporting_changes
                    ),
                }
            )
            snapshot_times.add(probe)
            prev_dt = probe
            prev_primary = primary
            prev_supporting = supporting

    manifest = []
    cards = []
    for dt in sorted(snapshot_times):
        snapshot, _primary, _supporting = compute(dt)
        filename = f"snapshot_{stamp(dt)}.json"
        write_json(SNAPSHOT_DIR / filename, snapshot)
        is_focus = dt in {START, END, FOCUS_START}
        is_transition = any(row["time_local_ist"] == clock(dt) for row in transitions)
        manifest.append(
            {
                "time_local_ist": clock(dt),
                "file": f"full_chart_snapshots/{filename}",
                "kind": "endpoint_or_focus"
                if is_focus and not is_transition
                else "transition",
            }
        )
        if is_focus or any(
            row["primary_change_count"]
            for row in transitions
            if row["time_local_ist"] == clock(dt)
        ):
            cards.append(decision_card(snapshot))

    primary_points = [(START, "START")]
    supporting_points = [(START, "START")]
    for row in transitions:
        when = datetime.strptime(row["time_local_ist"], "%H:%M:%S").replace(
            year=2005, month=9, day=19
        )
        if row["primary_change_count"]:
            primary_points.append((when, row["changed_fields"]))
        if row["supporting_change_count"] or row["primary_change_count"]:
            supporting_points.append((when, row["changed_fields"]))
    primary_points.append((END, "END"))
    supporting_points.append((END, "END"))

    csv_rows = []
    for row in transitions:
        csv_rows.append(
            {
                "time_local_ist": row["time_local_ist"],
                "previous_second": row["previous_second"],
                "primary_change_count": row["primary_change_count"],
                "supporting_change_count": row["supporting_change_count"],
                "changed_fields": row["changed_fields"],
            }
        )

    with (OUTPUT_DIR / "minute_grid.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=list(minute_rows[0].keys()))
        writer.writeheader()
        writer.writerows(minute_rows)
    with (OUTPUT_DIR / "transitions.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        fieldnames = [
            "time_local_ist",
            "previous_second",
            "primary_change_count",
            "supporting_change_count",
            "changed_fields",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(csv_rows)

    write_json(OUTPUT_DIR / "transitions.json", transitions)
    write_json(OUTPUT_DIR / "primary_zones.json", zones_from(primary_points))
    write_json(OUTPUT_DIR / "all_zones.json", zones_from(supporting_points))
    write_json(OUTPUT_DIR / "snapshot_manifest.json", manifest)
    write_json(OUTPUT_DIR / "decision_cards.json", cards)
    summary = {
        "date": "2005-09-19",
        "place": PLACE,
        "latitude_deg": LATITUDE,
        "longitude_deg": LONGITUDE,
        "altitude_m": ALTITUDE_M,
        "altitude_note": "Not supplied in the brief. 110 m is the repository Bhuj station height.",
        "timezone": TIMEZONE,
        "sampled_window_local_ist": ["17:00:00", "18:00:00"],
        "stated_primary_window_local_ist": ["17:07:00", "18:00:00"],
        "sampling": "60-second grid, then a 1-second walk inside every minute whose endpoints differ",
        "ayanamsa": "TRUE_LAHIRI / True Citra",
        "ephemeris": "JPL Moshier",
        "minute_samples": len(minute_rows),
        "transition_count": len(transitions),
        "primary_transition_count": sum(
            1 for row in transitions if row["primary_change_count"]
        ),
        "snapshot_count": len(manifest),
        "primary_zone_count": len(primary_points) - 1,
        "divisions": DIVISIONS,
        "config_py_modified": False,
        "prior_case_files_read": False,
    }
    write_json(OUTPUT_DIR / "summary.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
