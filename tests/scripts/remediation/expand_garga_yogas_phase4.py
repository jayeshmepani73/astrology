import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def expand_garga_yogas_phase4():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    existing_names = {y["name"] for y in data["yogas"]}

    # 1. New Additions from Deep Research
    new_yogas = [
        {
            "name": "Chatra Yoga (Garga)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Formed when all planets occupy the 1st, 2nd, 7th, and 12th houses. The native becomes a leader of their race or community and is highly honored.",
            "rule": "All planets located in houses 1, 2, 7, and 12.",
            "aliases": ["Chhatra Yoga (Garga)"],
            "sources": [
                {"text": "Garga Hora Shastra", "chapter": "Extracts/Principles"}
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Arishta Yoga (Garga - Rahu/Moon)",
            "category": "Arishta",
            "system": "Garga Hora",
            "description": "Rahu and Moon in the Lagna, 6th, 8th, or 9th house. Indicates danger to infant life (Balarishta) unless relieved by benefic aspects.",
            "rule": "Rahu and Moon conjunction in 1st, 6th, 8th, or 9th house.",
            "aliases": ["Garga Balarishta (Rahu+Moon)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (Principles 8-9)",
                    "chapter": "Arishta Section",
                }
            ],
            "cancellation_rules": ["Benefic aspects can mitigate."],
            "strength_conditions": [],
        },
        {
            "name": "Dhana Yoga (Garga - Saturn/Mars/Moon/Sun)",
            "category": "Dhana",
            "system": "Garga Hora",
            "description": "Saturn in Aquarius, Mars in Capricorn, Moon in Aries, and Sun in the 2nd house. Confers paternal or self-earned wealth.",
            "rule": "Saturn in Aquarius; Mars in Capricorn; Moon in Aries; Sun in 2nd house.",
            "aliases": ["Garga Dhana Yoga (Specific Signs)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (Principle 52)",
                    "chapter": "Dhana Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Arishta Yoga (Garga - Mars/Jupiter Exchange)",
            "category": "Arishta",
            "system": "Garga Hora",
            "description": "Exchange of signs between Mars and Jupiter (Mars in Sag/Pisces, Jupiter in Aries/Scorpio). Indicates short life (approx 12 years) unless Lagna is very strong.",
            "rule": "Parivartana (Exchange) between Mars and Jupiter.",
            "aliases": ["Garga Short Life (Mars-Jup Exchange)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (Principle 6)",
                    "chapter": "Arishta Section",
                }
            ],
            "cancellation_rules": ["Strong Lagna can mitigate."],
            "strength_conditions": [],
        },
    ]

    added_count = 0
    for yoga in new_yogas:
        if yoga["name"] not in existing_names:
            print(f"Adding: {yoga['name']}")
            data["yogas"].append(yoga)
            added_count += 1

    # 2. Corrections based on User Feedback/Principle 27
    updated_count = 0
    for yoga in data["yogas"]:
        # Correct Moon/Saturn 2nd
        if "Moon/Saturn 2nd" in yoga["name"]:
            print(f"Correcting description for {yoga['name']}")
            yoga["description"] += (
                " Note: While some sources cite this as Rajayoga, Garga Principle 27 warns it may indicate 'mean descent' or mixed results."
            )
            yoga["category"] = "Mixed"  # Changing from Raja to Mixed to be safe
            updated_count += 1

        # Correct Libra Lagna Specific
        if "Libra Lagna Specific" in yoga["name"]:
            print(f"Refining description for {yoga['name']}")
            yoga["description"] += (
                " Note: While generally auspicious, Garga text warns of potential Balarishta or danger to elder siblings."
            )
            updated_count += 1

    # Resort
    # System grouping logic again just to be safe
    system_order = {"Parashara": 1, "Jaimini": 2, "Nadi": 3, "Garga Hora": 4}

    def sort_key(yoga):
        sys_name = yoga.get("system", "Unknown")
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get("name", "")
        return (sys_rank, sys_name, name)

    data["yogas"].sort(key=sort_key)

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nAdded {added_count} new Garga yogas (Phase 4).")
    print(f"Updated {updated_count} descriptions.")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    expand_garga_yogas_phase4()
