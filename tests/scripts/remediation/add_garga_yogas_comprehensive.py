import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def add_garga_yogas():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # Existing names check to avoid duplicates
    existing_names = {y["name"] for y in data["yogas"]}

    new_yogas = [
        {
            "name": "Rajayoga (Garga - Jupiter in 8th, Venus in 3rd)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "A specific Garga Hora Rajayoga. If Jupiter is in the 8th house and Venus is in the 3rd house, the text states 'undoubtedly the native becomes a king' (highly auspicious status).",
            "rule": "Jupiter in the 8th house and Venus in the 3rd house.",
            "aliases": ["Garga Raja Yoga (Jup 8/Ven 3)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Rajayoga Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Saturn/Moon Lagna, Mars 10th)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Forms when Saturn and Moon are in the Lagna (Ascendant), Sun and Jupiter are in the trines (5th/9th), and Mars is in the 10th house. Stated to confer Rajayoga (kingly status).",
            "rule": "Saturn and Moon in Lagna; Sun and Jupiter in Trines; Mars in 10th house.",
            "aliases": ["Garga Raja Yoga (Sat+Moon Lagna)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Rajayoga Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Forms when Moon and Saturn are in the 2nd house, Jupiter is in Aries, and Rahu + Venus are in the 10th house. Confers Rajayoga.",
            "rule": "Moon and Saturn in 2nd house; Jupiter in Aries; Rahu and Venus in 10th house.",
            "aliases": ["Garga Raja Yoga (Moon+Sat 2nd)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Rajayoga Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Sun/Moon/Mars)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Conjunction of Sun, Moon, and Mars. Specifically mentioned in Garga Hora as forming a Rajayoga, indicating respect for gods/preceptors and great fame.",
            "rule": "Conjunction of Sun, Moon, and Mars.",
            "aliases": ["Tripravara Rajayoga (Garga)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Rajayoga Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Four Planets in 9th)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "When Jupiter, Mercury, Venus, and Moon occupy the 9th house. The native achieves success in all undertakings and is honored by kings/authority.",
            "rule": "Jupiter, Mercury, Venus, and Moon together in the 9th house.",
            "aliases": ["Chaturagraha Rajayoga (Garga 9th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Rajayoga Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Malefic in Angle with Strength)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "If a malefic planet occupies an Angle (Kendra - 1/4/7/10) and possesses 'Positional Strength' (Sthanabala), it forms a Rajayoga leading to kingship.",
            "rule": "Malefic planet in Kendra (1, 4, 7, 10) with Sthanabala (Positional placement strength).",
            "aliases": ["Malefic Kendra Rajayoga (Garga)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Rajayoga Section",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
    ]

    # Add new yogas if not present
    added_count = 0
    for yoga in new_yogas:
        if yoga["name"] not in existing_names:
            print(f"Adding: {yoga['name']}")
            data["yogas"].append(yoga)
            added_count += 1

    # Update existing "Garga Rajayoga" to specific Libra one if generic
    # Note: Previous script added "Garga Rajayoga" with Jup-Tau/Moon-Gem rule.
    # We will refine its name to "Rajayoga (Garga - Libra Lagna Specific)"
    for yoga in data["yogas"]:
        if yoga["name"] == "Garga Rajayoga":
            print(
                "Refining 'Garga Rajayoga' to 'Rajayoga (Garga - Libra Lagna Specific)'"
            )
            yoga["name"] = "Rajayoga (Garga - Libra Lagna Specific)"
            yoga["rule"] = (
                "Libra Lagna; Saturn in Libra (exalted/Lagna); Jupiter in Taurus; Moon in Gemini; Mars in Capricorn; Venus in Leo; Sun & Mercury in Virgo."
            )
            yoga["description"] = (
                "Specific high-powered Rajayoga for Libra Lagna with exalted Saturn in Lagna and specific planetary placements. Confers justice, good deeds, and auspiciousness."
            )
            yoga["aliases"] = ["Garga Libra Rajayoga"]

    # Resort
    data["yogas"].sort(key=lambda x: x["name"])

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nAdded {added_count} new Garga yogas.")
    print("Dataset updated.")


if __name__ == "__main__":
    add_garga_yogas()
