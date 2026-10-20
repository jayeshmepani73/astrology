import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from itertools import pairwise

from astrology.constants import ZODIAC_SIGNS
from astrology.horoscope.divisional import divisional
from astrology.jaimini.engine import all_arudhas, chara_karakas
from astronomy.ephemeris import get_ascendant, get_planets
from config import BIRTH

DATE = (2002, 9, 16)
START_TIME = (22, 3, 0)
END_TIME = (23, 59, 0)
OUTPUT_DIR = ROOT / "output" / "rectification" / "2002_09_16_22_03_to_23_59"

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
DIVISIONS = [9, 10, 20, 24, 60]
KARAKA_MAP = {
    "AK": "Atmakaraka",
    "AmK": "Amatyakaraka",
    "BK": "Bhratrikaraka",
    "MK": "Matrikaraka",
    "PK": "Putrakaraka",
    "GK": "Gnatikaraka",
    "DK": "Darakaraka",
}
DISPLAY_COLUMNS = [
    "Time",
    "Previous Time",
    "Next Time",
    "D9 Asc",
    "D10 Asc",
    "D20 Asc",
    "D24 Asc",
    "D60 Asc",
    "AK",
    "AmK",
    "DK",
    "Karakamsha",
    "Swamsha",
    "UL",
    "A7",
    "AL",
    "Changes",
    "Exact Trigger",
]
PRIORITY_TERMS = [
    "D9",
    "D10",
    "D20",
    "D24",
    "D60",
    "DK",
    "Karakamsha",
    "UL",
    "A7",
    "AL",
]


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


def d_chart_sign(lon, division):
    return sign_name(divisional(lon, division)[0])


def state_at(dt):
    birth = birth_for_dt(dt)
    planets = get_planets(birth)
    asc = get_ascendant(birth)
    karakas = chara_karakas(planets)
    arudhas = all_arudhas(asc, planets)

    state = {}
    for division in DIVISIONS:
        prefix = f"D{division}"
        state[f"{prefix} Asc"] = d_chart_sign(asc, division)
        for planet in PLANETS:
            state[f"{prefix} {planet}"] = d_chart_sign(planets[planet], division)

    for short_name, full_name in KARAKA_MAP.items():
        state[short_name] = karakas.get(full_name, "")

    ak = karakas.get("Atmakaraka")
    swamsha = d_chart_sign(planets[ak], 9) if ak else ""
    state["Swamsha"] = swamsha
    state["Karakamsha"] = swamsha
    state["UL"] = sign_name(int(arudhas["UL"] / 30))
    state["A7"] = sign_name(int(arudhas["A7"] / 30))
    state["AL"] = sign_name(int(arudhas["AL"] / 30))
    return state


def diff_state(before, after):
    changes = []
    for key in sorted(after):
        old = before.get(key)
        new = after.get(key)
        if old != new:
            changes.append({"field": key, "old": old, "new": new})
    return changes


def first_change_second(lo, hi, old_state):
    left = int((lo + timedelta(seconds=1) - lo).total_seconds())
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


def time_label(dt):
    return dt.strftime("%I:%M:%S %p").lstrip("0")


def exact_trigger(changes):
    return "; ".join(f"{c['field']}: {c['old']} -> {c['new']}" for c in changes)


def priority_score(changes):
    score = 0
    for change in changes:
        field = change["field"]
        if field.startswith("D9"):
            score += 25
        elif field.startswith("D60"):
            score += 20
        elif field.startswith(("D10", "D20", "D24")):
            score += 10
        if field in {"DK", "UL", "A7", "AL"}:
            score += 25
        if field == "Karakamsha":
            score += 30
        if field in KARAKA_MAP:
            score += 12
    return score


def row_from_change(trigger_time, previous_time, next_time, trigger_state, changes):
    row = {
        "Time": time_label(trigger_time),
        "Previous Time": time_label(previous_time),
        "Next Time": time_label(next_time),
        "Changes": "\n".join(
            f"{c['field']}: {c['old']} -> {c['new']}" for c in changes
        ),
        "Exact Trigger": exact_trigger(changes),
        "_trigger_dt": trigger_time,
        "_previous_dt": previous_time,
        "_next_dt": next_time,
        "_changes": changes,
        "_priority_score": priority_score(changes),
    }
    for division in DIVISIONS:
        row[f"D{division} Asc"] = trigger_state[f"D{division} Asc"]
    for key in [
        "AK",
        "AmK",
        "BK",
        "MK",
        "PK",
        "GK",
        "DK",
        "Karakamsha",
        "Swamsha",
        "UL",
        "A7",
        "AL",
    ]:
        row[key] = trigger_state[key]
    for planet in PLANETS:
        row[f"D60 {planet}"] = trigger_state[f"D60 {planet}"]
    return row


def build_rows(sample_seconds):
    start = datetime(*DATE, *START_TIME)
    end = datetime(*DATE, *END_TIME)
    step = timedelta(seconds=sample_seconds)

    rows = []
    prev_sample = start
    prev_state = state_at(start)
    current = start + step
    while current <= end:
        current_state = state_at(current)
        if current_state != prev_state:
            trigger_time = first_change_second(prev_sample, current, prev_state)
            trigger_state = state_at(trigger_time)
            changes = diff_state(prev_state, trigger_state)
            rows.append(
                row_from_change(
                    trigger_time, prev_sample, current, trigger_state, changes
                )
            )
            prev_sample = trigger_time
            prev_state = trigger_state
            current = trigger_time + step
        else:
            prev_sample = current
            current += step
    return rows


def public_rows(rows):
    return [{k: v for k, v in row.items() if not k.startswith("_")} for row in rows]


def write_csv(path, rows):
    public = public_rows(rows)
    if not public:
        path.write_text("", encoding="utf-8")
        return
    columns = list(public[0].keys())
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(public)


def markdown_table(rows):
    public = public_rows(rows)
    lines = [
        "| " + " | ".join(DISPLAY_COLUMNS) + " |",
        "| " + " | ".join(["---"] * len(DISPLAY_COLUMNS)) + " |",
    ]
    for row in public:
        values = [str(row[col]).replace("\n", "<br>") for col in DISPLAY_COLUMNS]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def stable_zones(rows):
    start = datetime(*DATE, *START_TIME)
    end = datetime(*DATE, *END_TIME)
    points = [start] + [row["_trigger_dt"] for row in rows] + [end]
    zones = []
    for left, right in pairwise(points):
        if left < right:
            zones.append(
                {
                    "start": time_label(left),
                    "end": time_label(right),
                    "duration_seconds": int((right - left).total_seconds()),
                }
            )
    return zones


def sensitive_zones(rows):
    return [
        {
            "time": row["Time"],
            "change_count": len(row["_changes"]),
            "changes": row["Exact Trigger"],
        }
        for row in rows
        if len(row["_changes"]) >= 2
    ]


def priority_zones(rows):
    candidates = []
    for row in rows:
        fields = [change["field"] for change in row["_changes"]]
        hits = [
            term
            for term in PRIORITY_TERMS
            if any(field == term or field.startswith(f"{term} ") for field in fields)
        ]
        if hits:
            candidates.append(
                {
                    "time": row["Time"],
                    "previous_time": row["Previous Time"],
                    "next_time": row["Next Time"],
                    "priority_hits": hits,
                    "score": row["_priority_score"],
                    "changes": row["Exact Trigger"],
                }
            )
    return sorted(candidates, key=lambda item: (-item["score"], item["time"]))


def write_markdown(path, datasets):
    lines = [
        "# Rectification Change-Point Dataset",
        "",
        "Date: 2002-09-16",
        "Range: 10:03:00 PM to 11:59:00 PM",
        f"Location/timezone inherited from config.py: {BIRTH.get('place', '')}, {BIRTH.get('timezone', '')}",
        "",
        "Rows are emitted only when at least one tracked value changes. Trigger times are refined to the nearest second inside the sample window.",
    ]
    for label, rows in datasets.items():
        lines.extend(["", f"## {label}", "", markdown_table(rows)])
        lines.extend(["", "### Stable Zones", ""])
        for zone in stable_zones(rows):
            lines.append(
                f"- {zone['start']} to {zone['end']} ({zone['duration_seconds']}s)"
            )
        lines.extend(["", "### Sensitive Zones", ""])
        sensitive = sensitive_zones(rows)
        if sensitive:
            for zone in sensitive:
                lines.append(
                    f"- {zone['time']} ({zone['change_count']} changes): {zone['changes']}"
                )
        else:
            lines.append("- None")
        lines.extend(["", "### Rectification Priority Zones", ""])
        for idx, zone in enumerate(priority_zones(rows), start=1):
            hits = ", ".join(zone["priority_hits"])
            lines.append(
                f"{idx}. {zone['time']} [{zone['previous_time']} to {zone['next_time']}] "
                f"score={zone['score']} hits={hits}: {zone['changes']}"
            )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    datasets = {
        "1-Minute Sampling": build_rows(60),
        "30-Second Sampling": build_rows(30),
    }
    for label, rows in datasets.items():
        slug = label.lower().replace("-", "").replace(" ", "_")
        write_csv(OUTPUT_DIR / f"{slug}.csv", rows)
        (OUTPUT_DIR / f"{slug}.json").write_text(
            json.dumps(public_rows(rows), indent=2), encoding="utf-8"
        )
    summary = {
        label: {
            "rows": public_rows(rows),
            "stable_zones": stable_zones(rows),
            "sensitive_zones": sensitive_zones(rows),
            "rectification_priority_zones": priority_zones(rows),
        }
        for label, rows in datasets.items()
    }
    (OUTPUT_DIR / "summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    write_markdown(OUTPUT_DIR / "rectification_change_points.md", datasets)

    for label, rows in datasets.items():
        print(f"{label}: {len(rows)} change rows")
        for row in rows[:20]:
            print(f"  {row['Time']}: {row['Exact Trigger']}")
        if len(rows) > 20:
            print(f"  ... {len(rows) - 20} more")
    print(f"Saved outputs to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
