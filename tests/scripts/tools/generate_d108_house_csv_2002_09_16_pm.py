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
END_TIME = (23, 57, 45)
DIVISION = 108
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
    / "2002_09_16_23_55_40_to_23_57_45"
    / "d108_house_csv"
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

    asc_sign, _ = divisional(asc, DIVISION)
    state["Asc"] = sign_name(asc_sign)
    state["Asc House"] = 1

    for planet in TRACKED_BODIES[1:]:
        sign_idx, _ = divisional(planets[planet], DIVISION)
        state[planet] = sign_name(sign_idx)
        state[f"{planet} House"] = ((sign_idx - asc_sign) % 12) + 1

    return state


def diff_state(before, after):
    changes = []
    for body in TRACKED_BODIES:
        old = before.get(body)
        new = after.get(body)
        if old != new:
            changes.append({"field": f"D108 {body}", "old": old, "new": new})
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
    step = timedelta(seconds=10)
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


def cell_for_house(state, house_num):
    values = []
    for body in TRACKED_BODIES:
        sign = state[body]
        house = state[f"{body} House"]
        if house == house_num:
            values.append(f"{body} ({sign})")
    return "; ".join(values)


def write_house_csv(events):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "d108_houses_by_time.csv"
    labels = [time_label(event["time"]) for event in events]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["House", *labels])
        for house_num in range(1, 13):
            writer.writerow(
                [
                    f"House {house_num}",
                    *[cell_for_house(event["state"], house_num) for event in events],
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
    path = OUTPUT_DIR / "manifest.json"
    path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def main():
    events = build_events()
    csv_path = write_house_csv(events)
    manifest = write_manifest(events)
    print(f"Timing columns: {len(events)}")
    print(csv_path)
    for item in manifest:
        if item["changes"]:
            print(f"{item['time']}: {'; '.join(item['changes'])}")


if __name__ == "__main__":
    main()
