import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.chart_generation import generate_main_equivalent_charts
from astrology.horoscope.divisional import divisional
from astronomy.ephemeris import get_ascendant, get_planets
from config import BIRTH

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

START_TIME = (7, 0, 0)
END_TIME = (8, 38, 0)
OUTPUT_DIR = ROOT / "output" / "Divisional_Charts" / "D9_7_00_to_8_38_changes"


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


def d9_state(dt):
    birth = birth_for_dt(dt)
    planets = get_planets(birth)
    asc = get_ascendant(birth)
    state = {"Asc": divisional(asc, 9)[0]}
    for planet in TRACKED_BODIES[1:]:
        state[planet] = divisional(planets[planet], 9)[0]
    return state


def changed_bodies(before, after):
    return [body for body in TRACKED_BODIES if before[body] != after[body]]


def first_change_second(lo, hi, old_state):
    """
    Return the first second in (lo, hi] whose tracked D9 state differs from old_state.
    """
    left = int(lo.timestamp()) + 1
    right = int(hi.timestamp())
    answer = right
    while left <= right:
        mid_ts = (left + right) // 2
        mid = datetime.fromtimestamp(mid_ts)
        if d9_state(mid) == old_state:
            left = mid_ts + 1
        else:
            answer = mid_ts
            right = mid_ts - 1
    return datetime.fromtimestamp(answer)


def chart_for_time(dt):
    charts = generate_main_equivalent_charts(birth_for_dt(dt), [9])
    for chart in charts:
        if chart["key"] == "D9":
            return chart["data"]
    raise RuntimeError("D9 chart was not generated")


def filename_for_time(dt):
    suffix = f"{dt.hour}_{dt.minute:02d}"
    if dt.second:
        suffix += f"_{dt.second:02d}"
    return f"d9_{suffix}.json"


def main():
    start = datetime(BIRTH["year"], BIRTH["month"], BIRTH["day"], *START_TIME)
    end = datetime(BIRTH["year"], BIRTH["month"], BIRTH["day"], *END_TIME)
    step = timedelta(seconds=30)

    events = []
    current_dt = start
    current_state = d9_state(start)
    events.append(
        {
            "time": start,
            "reason": "range_start",
            "changed_bodies": TRACKED_BODIES,
            "state": current_state,
        }
    )

    probe = start + step
    while probe <= end:
        next_state = d9_state(probe)
        if next_state != current_state:
            boundary = first_change_second(current_dt, probe, current_state)
            boundary_state = d9_state(boundary)
            events.append(
                {
                    "time": boundary,
                    "reason": "d9_rashi_change",
                    "changed_bodies": changed_bodies(current_state, boundary_state),
                    "state": boundary_state,
                }
            )
            current_dt = boundary
            current_state = boundary_state
            probe = boundary + step
        else:
            current_dt = probe
            probe += step

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    generated = []

    for event in events:
        chart = chart_for_time(event["time"])
        filename = filename_for_time(event["time"])
        path = OUTPUT_DIR / filename
        path.write_text(json.dumps(chart, indent=2), encoding="utf-8")
        generated.append(
            {
                "file": filename,
                "time": event["time"].isoformat(),
                "reason": event["reason"],
                "changed_bodies": event["changed_bodies"],
                "tracked_d9_state": event["state"],
            }
        )

    print(f"Generated {len(events)} D9 files in {OUTPUT_DIR}")
    for item in generated:
        print(
            f"{item['file']}: {item['time']} "
            f"changed={','.join(item['changed_bodies'])}"
        )


if __name__ == "__main__":
    main()
