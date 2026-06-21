import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.constants import ZODIAC_SIGNS
from astrology.horoscope.divisional import divisional
from astronomy.ephemeris import get_ascendant, get_planets
from config import BIRTH

DATE = (2002, 9, 16)
START_TIME = (23, 55, 40)
END_TIME = (23, 56, 21)
DIVISIONS = [144, 150]
TRACKED_BODIES = [
    "Asc",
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
OUTPUT_DIR = (
    ROOT
    / "output"
    / "rectification"
    / "2002_09_16_23_55_40_to_23_56_21"
    / "d144_d150_house_csvs"
)


def birth_for_dt(dt):
    birth = dict(BIRTH)
    birth.update(
        {
            "year": dt.year,
            "month": dt.month,
            "day": dt.day,
            "hour": dt.hour,
            "minute": dt.minute,
            "second": dt.second,
        }
    )
    return birth


def sign_name(sign_idx):
    return ZODIAC_SIGNS[int(sign_idx) % 12]


def time_label(dt):
    return dt.strftime("%I:%M:%S %p").lstrip("0")


def state_at(dt):
    birth = birth_for_dt(dt)
    planets = get_planets(birth)
    asc = get_ascendant(birth)
    state = {}

    for division in DIVISIONS:
        asc_sign, _ = divisional(asc, division)
        prefix = f"D{division}"
        state[f"{prefix} Asc"] = sign_name(asc_sign)
        state[f"{prefix} Asc House"] = 1

        for planet in TRACKED_BODIES[1:]:
            sign_idx, _ = divisional(planets[planet], division)
            state[f"{prefix} {planet}"] = sign_name(sign_idx)
            state[f"{prefix} {planet} House"] = ((sign_idx - asc_sign) % 12) + 1

    return state


def diff_state(before, after):
    changes = []
    for key in sorted(after):
        if key.endswith(" House"):
            continue
        old = before.get(key)
        new = after.get(key)
        if old != new:
            changes.append({"field": key, "old": old, "new": new})
    return changes


def first_change_second(lo, hi, old_state):
    left = 1
    right = int((hi - lo).total_seconds())
    answer = right
    while left <= right:
        mid_offset = (left + right) // 2
        mid = lo + timedelta(seconds=mid_offset)
        if state_at(mid) == old_state:
            left = mid_offset + 1
        else:
            answer = mid_offset
            right = mid_offset - 1
    return lo + timedelta(seconds=answer)


def build_events():
    start = datetime(*DATE, *START_TIME)
    end = datetime(*DATE, *END_TIME)
    step = timedelta(seconds=5)

    events = [
        {
            "time": start,
            "reason": "range_start",
            "changes": [],
            "state": state_at(start),
        }
    ]

    prev_sample = start
    prev_state = events[0]["state"]
    current = start + step
    while current <= end:
        current_state = state_at(current)
        if current_state != prev_state:
            trigger_time = first_change_second(prev_sample, current, prev_state)
            trigger_state = state_at(trigger_time)
            changes = diff_state(prev_state, trigger_state)
            events.append(
                {
                    "time": trigger_time,
                    "reason": "change",
                    "changes": changes,
                    "state": trigger_state,
                }
            )
            prev_sample = trigger_time
            prev_state = trigger_state
            current = trigger_time + step
        else:
            prev_sample = current
            current += step
    return events


def cell_for_house(state, division, house_num):
    prefix = f"D{division}"
    values = []
    for body in TRACKED_BODIES:
        sign = state[f"{prefix} {body}"]
        house = state[f"{prefix} {body} House"]
        if house == house_num:
            values.append(f"{body} ({sign})")
    return "; ".join(values)


def write_house_csv(events, division):
    path = OUTPUT_DIR / f"d{division}_houses_by_time.csv"
    labels = [time_label(event["time"]) for event in events]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["House", *labels])
        for house_num in range(1, 13):
            writer.writerow(
                [
                    f"House {house_num}",
                    *[
                        cell_for_house(event["state"], division, house_num)
                        for event in events
                    ],
                ]
            )
    return path


def write_manifest(events):
    manifest = []
    for event in events:
        manifest.append(
            {
                "time": time_label(event["time"]),
                "iso_time": event["time"].isoformat(),
                "reason": event["reason"],
                "changes": [
                    f"{change['field']}: {change['old']} -> {change['new']}"
                    for change in event["changes"]
                ],
            }
        )
    (OUTPUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    return manifest


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    events = build_events()
    paths = [write_house_csv(events, division) for division in DIVISIONS]
    manifest = write_manifest(events)

    print(f"Timing columns: {len(events)}")
    for path in paths:
        print(path)
    for item in manifest:
        if item["changes"]:
            print(f"{item['time']}: {'; '.join(item['changes'])}")


if __name__ == "__main__":
    main()
