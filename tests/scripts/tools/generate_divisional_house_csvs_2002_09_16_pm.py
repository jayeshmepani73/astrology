import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

SNAPSHOT_DIR = (
    ROOT
    / "output"
    / "rectification"
    / "2002_09_16_22_03_to_23_59"
    / "full_chart_snapshots_flat"
)
OUTPUT_DIR = SNAPSHOT_DIR / "house_csvs"
DIVISIONS = ["d9", "d10", "d24", "d60"]


def time_sort_key(path):
    match = re.search(r"_(\d{1,2})_(\d{2})_(\d{2})\.json$", path.name)
    if not match:
        return (99, 99, 99)
    hour, minute, second = (int(part) for part in match.groups())
    return (hour, minute, second)


def time_label(path):
    hour, minute, second = time_sort_key(path)
    return f"{hour}:{minute:02d}:{second:02d} PM"


def house_cells(chart):
    cells = {}
    for house in chart.get("houses", []):
        house_num = house.get("house")
        rashi = house.get("rashi", "")
        values = []
        for position in house.get("planetary_positions", []):
            planet = position.get("planet", "")
            values.append(f"{planet} ({rashi})")
        cells[house_num] = "; ".join(values)
    return cells


def write_division_csv(division):
    files = sorted(SNAPSHOT_DIR.glob(f"{division}_*.json"), key=time_sort_key)
    if not files:
        raise FileNotFoundError(f"No snapshots found for {division} in {SNAPSHOT_DIR}")

    labels = [time_label(path) for path in files]
    per_time = []
    for path in files:
        chart = json.loads(path.read_text(encoding="utf-8"))
        per_time.append(house_cells(chart))

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / f"{division}_houses_by_time.csv"
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["House", *labels])
        for house_num in range(1, 13):
            writer.writerow(
                [
                    f"House {house_num}",
                    *[cells.get(house_num, "") for cells in per_time],
                ]
            )
    return out_path, len(files)


def main():
    for division in DIVISIONS:
        out_path, count = write_division_csv(division)
        print(f"{division.upper()}: {count} timing columns -> {out_path}")


if __name__ == "__main__":
    main()
