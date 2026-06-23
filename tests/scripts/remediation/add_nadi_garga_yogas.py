import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def add_yogas():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    existing_names = {y["name"].lower() for y in data["yogas"]}

    new_yogas = [
        {
            "name": "Dattatreya Yoga",
            "category": "Raja",
            "system": "Nadi",
            "description": "A powerful combination for wisdom, teaching, and spiritual knowledge. Named after Lord Dattatreya, the Adi-Guru. Indicates a person who is a natural teacher or advisor.",
            "rule": "Conjunction (or mutual trinal aspect in Nadi) of Jupiter, Mercury, and Sun.",
            "aliases": ["Datattreya Yoga"],
            "sources": [{"text": "Bhrigu Nandi Nadi", "chapter": "Unspecified"}],
            "nadi_attribution": "Sage Bhrigu",
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Kala Bhairava Yoga",
            "category": "Karma",
            "system": "Nadi",
            "description": "Represents the force of Time (Kala). Can indicate sudden events, unconventional destiny, or deep insight into life and death cycles. Often associated with intense karmic patterns.",
            "rule": "Conjunction of Saturn and Rahu.",
            "aliases": ["Shrapit Yoga"],
            "sources": [{"text": "Bhrigu Nandi Nadi", "chapter": "Unspecified"}],
            "nadi_attribution": "Sage Bhrigu",
            "cancellation_rules": [],
            "strength_conditions": ["Analysis of the house placement is crucial."],
        },
        {
            "name": "Mullu Yoga",
            "category": "Dosha",
            "system": "Nadi",
            "description": "Known as 'Thorn Yoga' (Mullu means thorn in Tamil/Dravidian Nadi context). Indicates sharpness, precision, surgical or technical skill, but also potential for physical injury, cuts, or obstacles.",
            "rule": "Conjunction of Mars and Ketu.",
            "aliases": ["Thorn Yoga"],
            "sources": [{"text": "Bhrigu Nandi Nadi", "chapter": "Unspecified"}],
            "nadi_attribution": "Sage Bhrigu",
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Agni Marutha Yoga",
            "category": "Karma",
            "system": "Nadi",
            "description": "Combination of Fire (Mars) and Wind (Saturn). Indicates dynamic energy, engineering abilities, and hard work. Can also lead to friction, volatility, or 'fanning the flames' of conflict.",
            "rule": "Conjunction of Mars and Saturn.",
            "aliases": ["Agni Maruta Yoga"],
            "sources": [{"text": "Bhrigu Nandi Nadi", "chapter": "Unspecified"}],
            "nadi_attribution": "Sage Bhrigu",
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Tejo Agni Yoga",
            "category": "Raja",
            "system": "Nadi",
            "description": "Radiant Fire Yoga. Indicates intense energy, high ambition, technical brilliance, and leadership qualities. The native possesses great vitality and drive.",
            "rule": "Conjunction of Sun and Mars.",
            "aliases": [],
            "sources": [{"text": "Bhrigu Nandi Nadi", "chapter": "Unspecified"}],
            "nadi_attribution": "Sage Bhrigu",
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Brihat Dhana Yoga",
            "category": "Dhana",
            "system": "Nadi",
            "description": "Yoga for immense wealth. Rahu amplifies the luxury and financial significations of Venus, leading to material abundance.",
            "rule": "Conjunction of Venus and Rahu.",
            "aliases": ["Bahu Dhana Yoga"],
            "sources": [{"text": "Bhrigu Nandi Nadi", "chapter": "Unspecified"}],
            "nadi_attribution": "Sage Bhrigu",
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Mithuna Rajayoga",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "A specific Rajayoga described in Garga Hora Shastra. Confers high status, intellect, and leadership abilities.",
            "rule": "Moon and Mercury placed in the 9th House in the sign of Gemini.",
            "aliases": ["Gemini Rajayoga"],
            "sources": [{"text": "Garga Hora Shastra", "chapter": "Unspecified"}],
            "nadi_attribution": None,
            "cancellation_rules": [],
            "strength_conditions": [],
        },
    ]

    added_count = 0
    for yoga in new_yogas:
        if yoga["name"].lower() not in existing_names:
            data["yogas"].append(yoga)
            existing_names.add(yoga["name"].lower())
            added_count += 1
            print(f"Added: {yoga['name']}")
        else:
            print(f"Skipped (Duplicate): {yoga['name']}")

    # Sort by name
    data["yogas"].sort(key=lambda x: x["name"])

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nTotal yogas added: {added_count}")
    print(f"Total yogas in file: {len(data['yogas'])}")


if __name__ == "__main__":
    add_yogas()
