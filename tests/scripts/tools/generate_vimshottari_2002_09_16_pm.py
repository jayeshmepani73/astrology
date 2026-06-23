import csv
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrology.dasha import generate_vimsottari_sequence
from astronomy.ephemeris import get_planets
from astronomy.sun_times import get_birth_datetime
from config import BIRTH

OUTPUT_DIR = ROOT / "output" / "rectification" / "2002_09_16_22_03_to_23_59"
ANCHORS = [(22, 3, 0), (23, 0, 0), (23, 59, 0)]
TODAY = datetime(2026, 6, 21, 0, 0, 0)
FOCUS_START = datetime(2018, 1, 1, 0, 0, 0)
FOCUS_END = datetime(2026, 12, 31, 23, 59, 59)


def birth_for_time(hour, minute, second):
    birth = dict(BIRTH)
    birth.update(
        {
            "year": 2002,
            "month": 9,
            "day": 16,
            "hour": hour,
            "minute": minute,
            "second": second,
        }
    )
    return birth


def naive(dt):
    if getattr(dt, "tzinfo", None) is not None:
        return dt.replace(tzinfo=None)
    return dt


def overlaps(start, end, window_start, window_end):
    start = naive(start)
    end = naive(end)
    return start < window_end and end > window_start


def fmt(dt):
    return naive(dt).isoformat(sep=" ", timespec="seconds")


def anchor_label(hour, minute, second):
    return (
        datetime(2002, 9, 16, hour, minute, second).strftime("%I:%M:%S %p").lstrip("0")
    )


def rows_for_anchor(hour, minute, second):
    birth = birth_for_time(hour, minute, second)
    birth_dt = get_birth_datetime(birth)
    sequence = generate_vimsottari_sequence(
        {"planets": get_planets(birth), "date": birth_dt}, depth=3
    )
    rows = []
    anchor = anchor_label(hour, minute, second)

    for md in sequence:
        md_start = naive(md["start"])
        md_end = naive(md["end"])
        if md_start >= TODAY:
            continue
        for ad in md.get("sub_periods", []):
            ad_start = naive(ad["start"])
            ad_end = naive(ad["end"])
            if ad_start >= TODAY:
                continue
            for pd in ad.get("sub_periods", []):
                pd_start = naive(pd["start"])
                pd_end = naive(pd["end"])
                if pd_start >= TODAY or pd_end <= birth_dt.replace(tzinfo=None):
                    continue
                rows.append(
                    {
                        "Anchor Time": anchor,
                        "Mahadasha": md["lord"],
                        "Mahadasha Start": fmt(md["start"]),
                        "Mahadasha End": fmt(md["end"]),
                        "Antardasha": ad["lord"],
                        "Antardasha Start": fmt(ad["start"]),
                        "Antardasha End": fmt(ad["end"]),
                        "Pratyantar": pd["lord"],
                        "Pratyantar Start": fmt(pd["start"]),
                        "Pratyantar End": fmt(pd["end"]),
                    }
                )
    return rows


def write_csv(path, rows):
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def markdown_table(rows):
    columns = [
        "Anchor Time",
        "Mahadasha",
        "Antardasha",
        "Pratyantar",
        "Pratyantar Start",
        "Pratyantar End",
    ]
    lines = [
        "| " + " | ".join(columns) + " |",
        "| " + " | ".join(["---"] * len(columns)) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(row[col]) for col in columns) + " |")
    return "\n".join(lines)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    all_rows = []
    for anchor in ANCHORS:
        all_rows.extend(rows_for_anchor(*anchor))

    focus_rows = [
        row
        for row in all_rows
        if overlaps(
            datetime.fromisoformat(row["Pratyantar Start"]),
            datetime.fromisoformat(row["Pratyantar End"]),
            FOCUS_START,
            FOCUS_END,
        )
    ]

    write_csv(OUTPUT_DIR / "vimshottari_md_ad_pd_full_until_2026_06_21.csv", all_rows)
    write_csv(OUTPUT_DIR / "vimshottari_md_ad_pd_focus_2018_2026.csv", focus_rows)
    (OUTPUT_DIR / "vimshottari_md_ad_pd_full_until_2026_06_21.json").write_text(
        json.dumps(all_rows, indent=2), encoding="utf-8"
    )
    (OUTPUT_DIR / "vimshottari_md_ad_pd_focus_2018_2026.json").write_text(
        json.dumps(focus_rows, indent=2), encoding="utf-8"
    )
    (OUTPUT_DIR / "vimshottari_focus_2018_2026.md").write_text(
        "# Vimshottari MD/AD/PD Focus: 2018-2026\n\n"
        + markdown_table(focus_rows)
        + "\n",
        encoding="utf-8",
    )

    print(f"Full rows: {len(all_rows)}")
    print(f"Focus rows 2018-2026: {len(focus_rows)}")
    print(f"Saved outputs to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
