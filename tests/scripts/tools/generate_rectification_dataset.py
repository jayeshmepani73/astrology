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

START_TIME = (7, 52, 0)
END_TIME = (8, 15, 0)
OUTPUT_DIR = ROOT / "output" / "rectification" / "07_52_to_08_15"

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
DIVISIONS = [9, 10, 24, 30, 60]
KARAKA_MAP = {
    "AK": "Atmakaraka",
    "AmK": "Amatyakaraka",
    "BK": "Bhratrikaraka",
    "MK": "Matrikaraka",
    "PK": "Putrakaraka",
    "GK": "Gnatikaraka",
    "DK": "Darakaraka",
}
PRIORITY_KEYS = ["D9", "D60", "Karakamsha", "DK", "UL", "A7"]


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
    left = int(lo.timestamp()) + 1
    right = int(hi.timestamp())
    answer = right
    while left <= right:
        mid_ts = (left + right) // 2
        mid = datetime.fromtimestamp(mid_ts)
        if state_at(mid) == old_state:
            left = mid_ts + 1
        else:
            answer = mid_ts
            right = mid_ts - 1
    return datetime.fromtimestamp(answer)


def time_label(dt):
    return dt.strftime("%H:%M:%S")


def minute_label(dt):
    return dt.strftime("%I:%M:%S %p").lstrip("0")


def exact_trigger(changes):
    return "; ".join(f"{c['field']}: {c['old']} -> {c['new']}" for c in changes)


def priority_score(changes):
    score = 0
    for change in changes:
        field = change["field"]
        if field.startswith("D9"):
            score += 25
        if field.startswith("D60"):
            score += 20
        if field == "Karakamsha":
            score += 30
        if field == "DK":
            score += 25
        if field == "UL":
            score += 25
        if field == "A7":
            score += 25
        if field.startswith(("D10", "D24", "D30")):
            score += 8
        if field in KARAKA_MAP:
            score += 12
    return score


def build_rows(sample_seconds):
    start = datetime(BIRTH["year"], BIRTH["month"], BIRTH["day"], *START_TIME)
    end = datetime(BIRTH["year"], BIRTH["month"], BIRTH["day"], *END_TIME)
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
                {
                    "Time": minute_label(trigger_time),
                    "Previous Time": minute_label(prev_sample),
                    "Next Time": minute_label(current),
                    "D9 Asc": trigger_state["D9 Asc"],
                    "D10 Asc": trigger_state["D10 Asc"],
                    "D24 Asc": trigger_state["D24 Asc"],
                    "D30 Asc": trigger_state["D30 Asc"],
                    "D60 Asc": trigger_state["D60 Asc"],
                    "AK": trigger_state["AK"],
                    "AmK": trigger_state["AmK"],
                    "BK": trigger_state["BK"],
                    "MK": trigger_state["MK"],
                    "PK": trigger_state["PK"],
                    "GK": trigger_state["GK"],
                    "DK": trigger_state["DK"],
                    "Karakamsha": trigger_state["Karakamsha"],
                    "Swamsha": trigger_state["Swamsha"],
                    "UL": trigger_state["UL"],
                    "A7": trigger_state["A7"],
                    "Changes": "\n".join(
                        f"{c['field']}: {c['old']} -> {c['new']}" for c in changes
                    ),
                    "Exact Trigger": exact_trigger(changes),
                    "_trigger_dt": trigger_time,
                    "_previous_dt": prev_sample,
                    "_next_dt": current,
                    "_changes": changes,
                    "_state": trigger_state,
                    "_priority_score": priority_score(changes),
                }
            )
            prev_sample = trigger_time
            prev_state = trigger_state
            current = trigger_time + step
        else:
            prev_sample = current
            current += step

    return rows


def stable_zones(rows):
    start = datetime(BIRTH["year"], BIRTH["month"], BIRTH["day"], *START_TIME)
    end = datetime(BIRTH["year"], BIRTH["month"], BIRTH["day"], *END_TIME)
    points = [start] + [row["_trigger_dt"] for row in rows] + [end]
    zones = []
    for a, b in pairwise(points):
        if a < b:
            zones.append(
                {
                    "start": minute_label(a),
                    "end": minute_label(b),
                    "duration_seconds": int((b - a).total_seconds()),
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
        changes = row["_changes"]
        fields = [change["field"] for change in changes]
        priority_hits = [
            key
            for key in PRIORITY_KEYS
            if any(field == key or field.startswith(f"{key} ") for field in fields)
        ]
        if priority_hits:
            candidates.append(
                {
                    "time": row["Time"],
                    "previous_time": row["Previous Time"],
                    "next_time": row["Next Time"],
                    "priority_hits": priority_hits,
                    "score": row["_priority_score"],
                    "changes": row["Exact Trigger"],
                }
            )
    return sorted(candidates, key=lambda item: (-item["score"], item["time"]))


def public_rows(rows):
    private_keys = {k for row in rows for k in row if k.startswith("_")}
    return [{k: v for k, v in row.items() if k not in private_keys} for row in rows]


def write_csv(path, rows):
    public = public_rows(rows)
    if not public:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(public[0].keys()))
        writer.writeheader()
        writer.writerows(public)


def markdown_table(rows):
    columns = [
        "Time",
        "Previous Time",
        "Next Time",
        "D9 Asc",
        "D10 Asc",
        "D24 Asc",
        "D30 Asc",
        "D60 Asc",
        "AK",
        "AmK",
        "DK",
        "Karakamsha",
        "Swamsha",
        "UL",
        "A7",
        "Changes",
        "Exact Trigger",
    ]
    lines = [
        "| " + " | ".join(columns) + " |",
        "| " + " | ".join(["---"] * len(columns)) + " |",
    ]
    for row in rows:
        values = []
        for column in columns:
            value = str(row[column]).replace("\n", "<br>")
            values.append(value)
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def write_markdown(path, datasets):
    lines = [
        "# Birth-Time Rectification Comparison Dataset",
        "",
        "Range: 07:52:00 AM to 08:15:00 AM",
        "",
        "Rows are emitted only when at least one tracked value changes. Trigger times are refined to the nearest second inside the sample window.",
    ]
    for label, rows in datasets.items():
        lines.extend(["", f"## {label}", "", markdown_table(public_rows(rows))])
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
        priorities = priority_zones(rows)
        if priorities:
            for idx, zone in enumerate(priorities, start=1):
                hits = ", ".join(zone["priority_hits"])
                lines.append(
                    f"{idx}. {zone['time']} [{zone['previous_time']} to {zone['next_time']}] "
                    f"score={zone['score']} hits={hits}: {zone['changes']}"
                )
        else:
            lines.append("- None")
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
    write_markdown(OUTPUT_DIR / "rectification_dataset.md", datasets)

    for label, rows in datasets.items():
        print(f"{label}: {len(rows)} change rows")
        for row in rows:
            print(f"  {row['Time']}: {row['Exact Trigger']}")
    print(f"Saved outputs to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
