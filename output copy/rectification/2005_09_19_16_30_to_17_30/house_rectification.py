#!/usr/bin/env python3
"""House-by-house rectification pass, 16:30-17:30 IST, all repository divisions.

A time range is one stretch in which a division's lagna sign and every planet's
sign in that division stay fixed, so all twelve houses stay fixed. Nakshatra is
not a test inside a division. The next range is the next real change of sign or
occupant, not a rearranged combination.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS
from astrology.horoscope.divisional import divisional
from astronomy.ephemeris import get_ascendant, get_full_orbital_data

SPEC = importlib.util.spec_from_file_location("rect1630", HERE / "run_rectification.py")
RECT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RECT)

DIVS = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    16,
    20,
    24,
    27,
    30,
    40,
    45,
    60,
    72,
    81,
    108,
    144,
    150,
    300,
]
PLANETS = RECT.PLANETS
CARE = ("Moon", "Venus", "Jupiter")
SPEECH = ("Moon", "Venus", "Mercury")
SOFT = {"Taurus", "Cancer", "Libra", "Pisces"}
START = datetime(2005, 9, 19, 16, 30, 0)
END = datetime(2005, 9, 19, 17, 30, 0)


def clock(dt: datetime) -> str:
    return dt.strftime("%H:%M:%S")


def sign_name(idx: int) -> str:
    return ZODIAC_SIGNS[int(idx) % 12]


def sample_second(dt: datetime) -> tuple[float, dict[str, float]]:
    birth = RECT.birth_for(dt)
    longs, _lats, _speeds = get_full_orbital_data(birth)
    asc = float(get_ascendant(birth))
    return asc, {name: float(longs[name]) for name in PLANETS}


def planet_signs(longs: dict[str, float], division: int) -> dict[str, int]:
    return {name: int(divisional(longs[name], division)[0]) for name in PLANETS}


def house_table(lagna_idx: int, signs: dict[str, int]) -> list[dict]:
    rows = []
    for house in range(1, 13):
        sign_idx = (lagna_idx + house - 1) % 12
        occupants = [name for name in PLANETS if signs[name] == sign_idx]
        rows.append(
            {
                "house": house,
                "sign": sign_name(sign_idx),
                "lord": SIGN_LORDS[sign_idx],
                "planets": occupants,
            }
        )
    return rows


def has(row: dict, names: tuple[str, ...]) -> bool:
    return any(name in row["planets"] for name in names)


def result_of(flags: list[str]) -> str:
    if "fail" in flags:
        return "fail"
    if flags and all(flag == "pass" for flag in flags):
        return "pass"
    if "pass" in flags:
        return "partial"
    return "partial"


def judge(division: int, houses: list[dict]) -> dict:
    by_house = {row["house"]: row for row in houses}
    notes: list[str] = []
    flags: list[str] = []

    def add(status: str, text: str) -> None:
        flags.append(status)
        notes.append(f"{status}: {text}")

    if division == 1:
        if has(by_house[4], ("Mars",)):
            add("fail", "4th holds Mars, so the home is heated")
        elif by_house[4]["sign"] in SOFT or has(by_house[4], CARE):
            add("pass", "4th is soft or holds Moon, Venus, or Jupiter")
        else:
            add("partial", "4th does not show the quiet surroundings")
        if has(by_house[2], SPEECH):
            add("pass", "2nd holds Moon, Venus, or Mercury")
        elif has(by_house[3], SPEECH):
            add("partial", "speech planets are in the 3rd, not the 2nd")
        else:
            add("fail", "2nd and 3rd lack Moon, Venus, and Mercury")
        if has(by_house[9], ("Ketu",)) and not has(by_house[9], ("Venus",)):
            add("fail", "Ketu is in the 9th without Venus")
        elif has(by_house[9], ("Venus", "Jupiter")):
            add("pass", "9th holds Venus or Jupiter")
        else:
            add("partial", "9th does not clearly show moderate dharma")
        if has(by_house[10], CARE + ("Mercury",)) or has(
            by_house[6], ("Saturn", "Moon")
        ):
            add("pass", "6th or 10th carries service or care")
        elif has(by_house[8], ("Mercury", "Jupiter")) and has(by_house[6], ("Saturn",)):
            add("pass", "Saturn is in the 6th and Mercury or Jupiter is in the 8th")
        else:
            add("partial", "service houses are only indirect")
    elif division == 2:
        add("not_scored", "D2 is wealth; this hour does not describe her wealth")
    elif division == 3:
        if (
            has(by_house[1], SPEECH)
            or has(by_house[2], SPEECH)
            or has(by_house[3], SPEECH)
        ):
            add("pass", "Moon, Venus, or Mercury is in the 1st, 2nd, or 3rd")
        else:
            add("fail", "speech planets are absent from the 1st, 2nd, and 3rd")
        if has(by_house[3], ("Mars",)) or has(by_house[1], ("Mars",)):
            add("pass", "Mars is in the 1st or 3rd, matching the quick reaction")
        else:
            add("partial", "Mars is not on the initiative houses")
    elif division == 4:
        if has(by_house[4], ("Mars",)):
            add("fail", "4th holds Mars")
        elif has(by_house[4], CARE) or by_house[4]["sign"] in SOFT:
            add("pass", "4th is soft or holds Moon, Venus, or Jupiter")
        elif has(by_house[4], ("Saturn",)):
            add("partial", "4th holds Saturn: cold surroundings, not the garden")
        else:
            add("fail", "4th does not show peace, water, or a garden")
    elif division in (7, 8, 11):
        add("not_scored", "no child, longevity, or Rudramsha event was supplied")
    elif division == 5:
        if (
            has(by_house[1], ("Mercury", "Jupiter"))
            or has(by_house[2], ("Mercury",))
            or has(by_house[5], ("Mercury", "Jupiter", "Moon"))
        ):
            add("pass", "learning houses hold Mercury, Jupiter, or the Moon")
        else:
            add("partial", "learning houses do not hold the study planets")
    elif division == 6:
        if (
            has(by_house[1], ("Saturn", "Moon", "Jupiter"))
            or has(by_house[6], ("Saturn", "Moon", "Mars"))
            or has(by_house[12], ("Moon", "Jupiter", "Saturn"))
        ):
            add("pass", "illness or service houses hold Saturn, Moon, or Jupiter")
        else:
            add("partial", "cold and illness are not on the 1st, 6th, or 12th")
    elif division == 9:
        if has(by_house[1], ("Ketu",)) or has(by_house[9], ("Ketu",)):
            add("fail", "Ketu rises or occupies the 9th")
        elif (
            has(by_house[1], ("Jupiter", "Venus"))
            or has(by_house[5], ("Jupiter", "Venus"))
            or has(by_house[9], ("Jupiter", "Venus"))
        ):
            add("pass", "Jupiter or Venus is in the 1st, 5th, or 9th")
        elif has(by_house[1], ("Moon",)) or has(by_house[4], ("Moon",)):
            add(
                "partial",
                "the Moon is in the 1st or 4th, without Jupiter or Venus in a dharma house",
            )
        else:
            add("fail", "dharma houses lack Jupiter and Venus")
    elif division == 10:
        care_houses = (1, 6, 10, 12)
        if (
            any(has(by_house[house], CARE + ("Mercury",)) for house in care_houses)
            or has(by_house[6], ("Saturn",))
            or has(by_house[10], ("Saturn",))
        ):
            add("pass", "care, skill, or Saturn is in the 1st, 6th, 10th, or 12th")
        else:
            add("fail", "career houses lack Moon, Venus, Mercury, Jupiter, and Saturn")
    elif division == 12:
        if any(has(by_house[house], CARE) for house in (1, 2, 4)):
            add("pass", "Moon, Venus, or Jupiter is in the 1st, 2nd, or 4th")
        else:
            add("fail", "family houses lack Moon, Venus, and Jupiter")
    elif division == 16:
        if has(by_house[1], ("Mars",)) or has(by_house[4], ("Mars",)):
            add("fail", "Mars is in the 1st or 4th")
        elif any(has(by_house[house], ("Moon", "Venus")) for house in (1, 4, 5)):
            add("pass", "Moon or Venus is in the 1st, 4th, or 5th")
        elif by_house[4]["sign"] in SOFT:
            add("partial", "4th sign is soft, without Moon or Venus there")
        else:
            add("fail", "comfort houses lack Moon and Venus")
    elif division == 20:
        if has(by_house[1], ("Ketu",)) or has(by_house[9], ("Ketu",)):
            add("fail", "Ketu rises or occupies the 9th")
        elif any(
            has(by_house[house], ("Jupiter", "Venus")) for house in (1, 5, 9)
        ) or has(by_house[12], ("Jupiter",)):
            add(
                "pass",
                "Jupiter or Venus is in a worship house, or Jupiter is in the 12th",
            )
        else:
            add("fail", "worship houses lack Jupiter and Venus")
    elif division == 24:
        commerce = any(has(by_house[house], ("Mercury",)) for house in (1, 2, 4, 5, 10))
        care = any(
            has(by_house[house], ("Moon", "Venus", "Jupiter"))
            for house in (1, 4, 5, 6, 10, 12)
        )
        if commerce and care:
            add(
                "pass",
                "Mercury is in a study house and Moon, Venus, or Jupiter is in a care house",
            )
        elif commerce or care:
            add("partial", "only one of commerce and care is present")
        else:
            add("fail", "neither the commerce planet nor a care planet is in its house")
    elif division == 27:
        if any(has(by_house[house], CARE) for house in (1, 4, 5)):
            add("pass", "Moon, Venus, or Jupiter is in the 1st, 4th, or 5th")
        elif has(by_house[1], ("Mars", "Saturn")):
            add(
                "fail",
                "Mars or Saturn rises and the mild planets are off the 1st, 4th, and 5th",
            )
        else:
            add("partial", "strength houses are mixed")
    elif division == 30:
        mild = any(
            has(by_house[house], ("Moon", "Venus", "Jupiter")) for house in (1, 2, 4, 5)
        )
        cold = any(has(by_house[house], ("Saturn", "Moon")) for house in (1, 4, 6, 12))
        if has(by_house[1], ("Mars",)) and not mild:
            add("fail", "Mars rises and the mild planets are off the temper houses")
        elif mild and cold:
            add("pass", "a mild planet and Saturn or the Moon mark temper and cold")
        elif mild or cold:
            add("partial", "only temper or only cold is shown")
        else:
            add("fail", "neither the sweet temper nor the cold is on its house")
    elif division in (40, 45):
        if any(has(by_house[house], CARE) for house in (1, 4, 5, 9)):
            add("pass", "Moon, Venus, or Jupiter is in the 1st, 4th, 5th, or 9th")
        else:
            add("partial", "those houses lack Moon, Venus, and Jupiter")
    else:
        # D60 and finer. The same house test is recorded, then set aside.
        mild = any(
            has(by_house[house], CARE + ("Mercury",)) for house in (1, 4, 5, 9, 10)
        )
        if mild:
            add("pass", "a care or skill planet is in the 1st, 4th, 5th, 9th, or 10th")
        else:
            add("fail", "those houses are empty of Moon, Venus, Mercury, and Jupiter")

    scored = [flag for flag in flags if flag != "not_scored"]
    if not scored:
        status = "not_scored"
    else:
        status = result_of(scored)
    if division >= 60:
        status = f"not_used:{status}"
    return {"status": status, "notes": notes}


def merge_intervals(rows: list[dict], statuses: set[str]) -> list[dict]:
    kept = [row for row in rows if row["status"] in statuses]
    if not kept:
        return []
    merged = [dict(kept[0])]
    for row in kept[1:]:
        if row["start"] == merged[-1]["end"] and row["status"] == merged[-1]["status"]:
            merged[-1]["end"] = row["end"]
            merged[-1]["seconds"] += row["seconds"]
        else:
            merged.append(dict(row))
    return merged


def intersect(groups: list[list[tuple[str, str]]]) -> list[tuple[str, str]]:
    if not groups:
        return []
    current = groups[0]
    for other in groups[1:]:
        nxt = []
        for left_start, left_end in current:
            for right_start, right_end in other:
                start = max(left_start, right_start)
                end = min(left_end, right_end)
                if start < end:
                    nxt.append((start, end))
        current = nxt
    return current


def main() -> None:
    series = []
    cursor = START
    while cursor <= END:
        asc, longs = sample_second(cursor)
        series.append((cursor, asc, longs))
        cursor += timedelta(seconds=1)

    by_division: dict[str, list[dict]] = {}
    for division in DIVS:
        zones = []
        open_at, asc0, longs0 = series[0]
        lagna0 = int(divisional(asc0, division)[0])
        signs0 = planet_signs(longs0, division)
        for cursor, asc, longs in series[1:]:
            lagna = int(divisional(asc, division)[0])
            signs = planet_signs(longs, division)
            if lagna == lagna0 and signs == signs0:
                continue
            houses = house_table(lagna0, signs0)
            verdict = judge(division, houses)
            zones.append(
                {
                    "start": clock(open_at),
                    "end": clock(cursor),
                    "seconds": int((cursor - open_at).total_seconds()),
                    "lagna": sign_name(lagna0),
                    "houses": houses,
                    **verdict,
                }
            )
            open_at, lagna0, signs0 = cursor, lagna, signs
        houses = house_table(lagna0, signs0)
        verdict = judge(division, houses)
        zones.append(
            {
                "start": clock(open_at),
                "end": clock(END),
                "seconds": int((END - open_at).total_seconds()),
                "lagna": sign_name(lagna0),
                "houses": houses,
                **verdict,
            }
        )
        by_division[f"D{division}"] = zones

    decisive = [1, 3, 4, 6, 9, 10, 12, 16, 20, 24, 27, 30]
    summary = {}
    for division in DIVS:
        zones = by_division[f"D{division}"]
        summary[f"D{division}"] = {
            "zones": len(zones),
            "pass": [
                {
                    "start": row["start"],
                    "end": row["end"],
                    "seconds": row["seconds"],
                    "lagna": row["lagna"],
                    "notes": row["notes"],
                }
                for row in merge_intervals(zones, {"pass"})
            ],
            "partial": [
                {
                    "start": row["start"],
                    "end": row["end"],
                    "seconds": row["seconds"],
                    "lagna": row["lagna"],
                    "notes": row["notes"],
                }
                for row in merge_intervals(zones, {"partial"})
            ],
            "fail": [
                {
                    "start": row["start"],
                    "end": row["end"],
                    "seconds": row["seconds"],
                    "lagna": row["lagna"],
                    "notes": row["notes"],
                }
                for row in merge_intervals(zones, {"fail"})
            ],
        }

    pass_groups = []
    for division in decisive:
        spans = [(row["start"], row["end"]) for row in summary[f"D{division}"]["pass"]]
        pass_groups.append(spans)
    surviving = intersect(pass_groups)

    payload = {
        "method": "Fixed sky at each second. A zone ends when the division lagna or a planet sign in that division changes. Houses are whole-sign houses from that division lagna.",
        "decisive_divisions": [f"D{division}" for division in decisive],
        "not_used_to_choose_a_second": [
            "D2",
            "D5",
            "D7",
            "D8",
            "D11",
            "D40",
            "D45",
            "D60",
            "D72",
            "D81",
            "D108",
            "D144",
            "D150",
            "D300",
        ],
        "pass_intersection": [{"start": start, "end": end} for start, end in surviving],
        "summary": summary,
    }
    (HERE / "house_tests_summary.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    (HERE / "house_zones_all_divisions.json").write_text(
        json.dumps(by_division, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "zones": {key: value["zones"] for key, value in summary.items()},
                "pass_counts": {
                    key: len(value["pass"]) for key, value in summary.items()
                },
                "intersection": payload["pass_intersection"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
