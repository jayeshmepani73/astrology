from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def perfection_garga_yogas_phase9():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    existing_names = {y["name"] for y in data["yogas"]}

    # 1. New Addition: Jupiter Lagna / Venus 12th
    # Research says this is not always explicitly named "Rajayoga" but user claims "complete Garga" has it.
    # User's quote: "Jupiter in Lagna, while Venus is in the 12th holding the other planets in between indicates RajaYoga"
    # This sounds like a variety of Mala Yoga or Ubhayachari, but specific to Garga.
    # We will add it as requested.

    new_yogas = [
        {
            "name": "Rajayoga (Garga - Jupiter Lagna, Venus 12th)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Jupiter in Lagna and Venus in the 12th house, with other planets held in between. User-cited Garga combination for Rajayoga.",
            "rule": "Jupiter in Lagna; Venus in 12th house; other planets between them.",
            "aliases": ["Garga Raja Yoga (Jup Lagna/Ven 12th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (User Cited/75 Principles Extension)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        }
    ]

    added_count = 0
    for yoga in new_yogas:
        if yoga["name"] not in existing_names:
            print(f"Adding: {yoga['name']}")
            data["yogas"].append(yoga)
            added_count += 1

    # 2. Corrections
    updated_count = 0
    for yoga in data["yogas"]:
        # Correct Gemini 9th to Mercury Only (User says Mercury alone in 9th Gemini is the rule)
        if "Moon & Mercury in Ninth house in Gemini" in yoga["name"]:
            print(f"Correcting {yoga['name']} to Mercury-only focus")
            yoga["name"] = "Rajayoga (Mercury in Ninth in Gemini)"
            yoga["aliases"] = ["Gemini Ninth Rajayoga (Mercury)"]
            yoga["description"] = (
                "According to Garga Hora Shastra, Mercury in the 9th house in Gemini forms a Rajayoga. (User correction: Focus on Mercury alone). Moon may be supportive but the core yoga is Mercury."
            )
            yoga["rule"] = "Mercury in the 9th house in Gemini."
            updated_count += 1

        # Verify Principle 27 warning for Moon/Saturn 2nd - Already done in Phase 8?
        # Let's ensure it's robust.
        if "Moon/Saturn 2nd" in yoga["name"]:
            if "mean descent" not in yoga["description"]:
                yoga["description"] += (
                    " Warning: Principle 27 states this may indicate 'mean descent'."
                )
                updated_count += 1

    # Resort
    system_order = {"Parashara": 1, "Jaimini": 2, "Nadi": 3, "Garga Hora": 4}

    def sort_key(yoga):
        sys_name = yoga.get("system", "Unknown")
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get("name", "")
        return (sys_rank, sys_name, name)

    data["yogas"].sort(key=sort_key)

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nAdded {added_count} new Garga yogas (Phase 9).")
    print(f"Updated {updated_count} descriptions/names.")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    perfection_garga_yogas_phase9()
