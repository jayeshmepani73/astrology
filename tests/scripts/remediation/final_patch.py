from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def final_patch():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    existing_names = {y["name"].lower() for y in data["yogas"]}

    # 1. Add Damini Yoga (Missing Nabhasa)
    if "damini yoga" not in existing_names:
        print("Adding Damini Yoga...")
        data["yogas"].append(
            {
                "name": "Damini Yoga",
                "category": "Nabhasa (Sankhya)",
                "system": "Parashara",
                "description": "A Sankhya Nabhasa Yoga formed when all seven planets are distributed across exactly 6 signs. The native is helpful, charitable, has many cattle/wealth, but may oppose family.",
                "rule": "All 7 planets occupy exactly 6 signs.",
                "aliases": ["Daamini Yoga", "Damini"],
                "sources": [{"text": "BPHS", "chapter": "35 (Nabhasa Yogas)"}],
                "cancellation_rules": [],
                "strength_conditions": [],
            }
        )

    # 2. Add Garga Specific Yogas
    print("Adding Garga Specific Yogas...")
    if "garga rajayoga" not in existing_names:
        data["yogas"].append(
            {
                "name": "Garga Rajayoga",
                "category": "Raja",
                "system": "Garga Hora",
                "description": "A specific powerful Rajayoga described in Garga Hora Shastra involving detailed planetary placement. Confers kingly status.",
                "rule": "Jupiter in Taurus, Moon in Gemini, Mars in Capricorn, Venus in Leo, Sun and Mercury in Virgo, Saturn in Libra.",
                "aliases": [],
                "sources": [
                    {"text": "Garga Hora Shastra", "chapter": "Rajayoga Section"}
                ],
                "cancellation_rules": [],
                "strength_conditions": [],
            }
        )

    if "garga daridra yoga" not in existing_names:
        data["yogas"].append(
            {
                "name": "Garga Daridra Yoga",
                "category": "Arishta",
                "system": "Garga Hora",
                "description": "A specific combination for poverty described in Garga Hora. Leads to self-destruction of wealth.",
                "rule": "Malefic planets placed in Libra in a Kendra (1, 4, 7, 10) or in the 2nd house.",
                "aliases": ["Daridrya Yoga (Garga)"],
                "sources": [
                    {"text": "Garga Hora Shastra", "chapter": "Daridrya Yoga Section"}
                ],
                "cancellation_rules": [],
                "strength_conditions": [],
            }
        )

    # 3. Add Aliases for standardizing
    for yoga in data["yogas"]:
        if yoga["name"] == "Chapa":
            if "Chap" not in yoga["aliases"]:
                yoga["aliases"].append("Chap")
        if yoga["name"] == "Yupa":
            if "Yup" not in yoga["aliases"]:
                yoga["aliases"].append("Yup")
        if yoga["name"] == "Vasi Yoga":
            if "Vosi" not in yoga["aliases"]:
                yoga["aliases"].append("Vosi")

    # Sort
    data["yogas"].sort(key=lambda x: x["name"])

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("Final patch applied.")
    print(f"Total yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    final_patch()
