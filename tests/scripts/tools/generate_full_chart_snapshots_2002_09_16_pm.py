import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.chart_generation import generate_main_equivalent_charts
from config import BIRTH

SOURCE_DIR = ROOT / "output" / "rectification" / "2002_09_16_22_03_to_23_59"
SOURCE_FILE = SOURCE_DIR / "30second_sampling.json"
OUTPUT_DIR = SOURCE_DIR / "full_chart_snapshots_flat"
DIVISIONS = [9, 10, 24, 60]
TRACKED_PREFIXES = tuple(f"D{division} " for division in DIVISIONS)


def parse_time(label):
    return datetime.strptime(f"2002-09-16 {label}", "%Y-%m-%d %I:%M:%S %p")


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


def suffix(dt):
    return f"{int(dt.strftime('%I'))}_{dt.minute:02d}_{dt.second:02d}"


def changed_requested_division(row):
    trigger = row.get("Exact Trigger", "")
    fields = [part.split(":", 1)[0].strip() for part in trigger.split(";")]
    return any(field.startswith(TRACKED_PREFIXES) for field in fields)


def main():
    rows = json.loads(SOURCE_FILE.read_text(encoding="utf-8"))
    change_rows = [
        row
        for row in rows
        if row["Time"].startswith("11:") and changed_requested_division(row)
    ]

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for row in change_rows:
        dt = parse_time(row["Time"])
        charts = {
            chart["key"].lower(): chart["data"]
            for chart in generate_main_equivalent_charts(birth_for_dt(dt), DIVISIONS)
            if chart["key"] in {f"D{division}" for division in DIVISIONS}
        }
        for division in DIVISIONS:
            key = f"d{division}"
            filename = f"{key}_{suffix(dt)}.json"
            (OUTPUT_DIR / filename).write_text(
                json.dumps(charts[key], indent=2), encoding="utf-8"
            )
            manifest.append(
                {
                    "file": filename,
                    "time": row["Time"],
                    "chart": key.upper(),
                    "trigger": row["Exact Trigger"],
                }
            )

    (OUTPUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(f"Change points: {len(change_rows)}")
    print(f"Chart files: {len(change_rows) * len(DIVISIONS)}")
    print(f"Saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
