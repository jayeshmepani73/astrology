from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]
import re

ORIGINAL_FILE = ROOT / "all_yogas_cleaned.json"
REMEDIATED_FILE = ROOT / "all_yogas_remediated.json"


def normalize(name):
    s = str(name).lower()
    s = re.sub(r"\(.*?\)", "", s)
    s = s.replace("yoga", "")
    s = re.sub(r"[^a-z0-9]", "", s)
    return s.strip()


def compare():
    try:
        with open(ORIGINAL_FILE) as f:
            orig = json.load(f)
    except FileNotFoundError:
        print(f"File not found: {ORIGINAL_FILE}")
        return

    with open(REMEDIATED_FILE) as f:
        rem = json.load(f)

    print(f"Original Count: {len(orig)}")
    print(f"Remediated Count: {len(rem)}")

    # Analyze Removals
    # We can classify removals by System

    rem_ids = set()
    for item in rem:
        rem_ids.add(normalize(item["name"]))
        for alias in item.get("aliases", []):
            rem_ids.add(normalize(alias))

    removed_items = []
    kept_count = 0

    system_counts_removed = {}

    for item in orig:
        name = item.get("name", "Unknown")
        norm = normalize(name)
        sys = item.get("system", "Unknown")

        if norm in rem_ids:
            kept_count += 1
        else:
            removed_items.append(item)
            system_counts_removed[sys] = system_counts_removed.get(sys, 0) + 1

    print(f"\nKept (Matched via Name/Alias): {kept_count}")
    print(f"Removed: {len(removed_items)}")

    print("\nRemoved Items by System (Top 10):")
    sorted_sys = sorted(system_counts_removed.items(), key=lambda x: x[1], reverse=True)
    for s, c in sorted_sys:
        print(f"  {s}: {c}")

    # Check Specific Fixes
    print("\nSpecific Fixes Verification:")

    # Adhana
    adhana_orig = next((x for x in orig if "Adhana" in x.get("name", "")), None)
    adhana_rem = next(
        (
            x
            for x in rem
            if "Adhana" in x.get("name", "") or "Dhana Yoga (Nadi" in x.get("name", "")
        ),
        None,
    )

    if adhana_orig:
        print(
            f"  Original Adhana: {adhana_orig['name']} (System: {adhana_orig.get('system')})"
        )

    if adhana_rem:
        print(f"  Remediated Adhana: {adhana_rem['name']}")
        print(f"  Aliases: {adhana_rem.get('aliases')}")

    # Schema check
    print("\nSchema Comparison (Random Sample):")
    if rem:
        sample = rem[0]
        print(
            f"  New Fields present: aliases={bool(sample.get('aliases'))}, nadi_attribution={sample.get('nadi_attribution') is not None}"
        )


if __name__ == "__main__":
    compare()
