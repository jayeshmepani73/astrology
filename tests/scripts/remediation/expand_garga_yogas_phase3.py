from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def expand_garga_yogas_phase3():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    existing_names = {y["name"] for y in data["yogas"]}

    new_yogas = [
        {
            "name": "Rajayoga (Garga - Mercury/Venus 6th)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Mercury and Venus conjunction in the 6th house. explicitly stated as a Rajayoga in Garga Hora.",
            "rule": "Conjunction of Mercury and Venus in the 6th house.",
            "aliases": ["Garga Raja Yoga (Mer+Ven 6th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (75 Key Principles)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": ["Stronger if planets have positional strength."],
        },
        {
            "name": "Rajayoga (Garga - Saturn 6th Libra)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Saturn occupying the 6th house in the sign of Libra. Stated to form a Rajayoga.",
            "rule": "Saturn in the 6th house in Libra.",
            "aliases": ["Garga Raja Yoga (Saturn Exalted 6th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (75 Key Principles)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [
                "Saturn is exalted in Libra, adding to the strength."
            ],
        },
    ]

    added_count = 0
    for yoga in new_yogas:
        if yoga["name"] not in existing_names:
            print(f"Adding: {yoga['name']}")
            data["yogas"].append(yoga)
            added_count += 1

    # Resort
    data["yogas"].sort(key=lambda x: x["name"])

    # Re-sort by System group if needed, but simple name sort often breaks groups if names don't conform.
    # We should re-run the grouper or just trust strict alpha sort if names are prefixed.
    # The user asked for "System grouping".
    # I should re-apply the system grouping logic at the end.

    system_order = {"Parashara": 1, "Jaimini": 2, "Nadi": 3, "Garga Hora": 4}

    def sort_key(yoga):
        sys_name = yoga.get("system", "Unknown")
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get("name", "")
        return (sys_rank, sys_name, name)

    data["yogas"].sort(key=sort_key)

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nAdded {added_count} new Garga yogas (Phase 3).")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    expand_garga_yogas_phase3()
