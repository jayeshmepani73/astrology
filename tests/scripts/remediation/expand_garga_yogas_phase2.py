import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def expand_garga_yogas_phase2():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    existing_names = {y["name"] for y in data["yogas"]}

    new_yogas = [
        {
            "name": "Rajayoga (Garga - Sun in 9th Leo)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Sun in the 9th house in Leo. Can limit surviving co-borns, but if one exists, they or the native may attain Kingly status.",
            "rule": "Sun in 9th house in Leo.",
            "aliases": ["Garga Raja Yoga (Sun Leo 9th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (75 Key Principles)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Venus/Jupiter/Moon Pisces)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Venus in Pisces conjunct Jupiter and Moon. Indicated to bring kingly fortunes and many sons.",
            "rule": "Venus in Pisces in conjunction with Jupiter and Moon.",
            "aliases": ["Garga Raja Yoga (Ven+Jup+Moon Pisces)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (75 Key Principles)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Rahu/Moon 10th)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Rahu and Moon in the 10th house. Stated to form a Rajayoga.",
            "rule": "Rahu and Moon in the 10th house.",
            "aliases": ["Garga Raja Yoga (Rahu+Moon 10th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Dhana Yoga (Garga - Jupiter/Saturn/Mercury)",
            "category": "Dhana",
            "system": "Garga Hora",
            "description": "Jupiter in its own house conjunct Saturn and Mercury. Bestows wealth and long life.",
            "rule": "Jupiter in own house (Sagittarius/Pisces) conjunct Saturn and Mercury.",
            "aliases": ["Garga Dhana Yoga (Jup+Sat+Mer)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (75 Key Principles)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Rajayoga (Garga - Sun/Mercury 10th, Rahu 6th)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Sun and Mercury in the 10th house with Rahu in the 6th house. The native rules over many people.",
            "rule": "Sun and Mercury in 10th house; Rahu in 6th house.",
            "aliases": ["Garga Raja Yoga (Sun+Mer 10th/Rahu 6th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Auspicious Yoga (Garga - Jupiter Lagna)",
            "category": "Raja",
            "system": "Garga Hora",
            "description": "Jupiter in Ascendant, provided Mars is not in 7th, Venus not in 8th, and Sun not in 9th. Forms a highly auspicious yoga.",
            "rule": "Jupiter in Lagna; Mars NOT in 7th; Venus NOT in 8th; Sun NOT in 9th.",
            "aliases": ["Garga Auspicious Yoga (Jup Lagna Conditional)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (quoted in extracts)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Dainya Yoga (Garga - Sun/Moon/Mars/Sat 6th)",
            "category": "Arishta",
            "system": "Garga Hora",
            "description": "If Sun, Moon, Mars, and Saturn occupy the 6th house, it causes early death or severe adversity (Arishta).",
            "rule": "Conjunction of Sun, Moon, Mars, and Saturn in the 6th house.",
            "aliases": ["Garga Arishta Yoga (4 Planets 6th)"],
            "sources": [
                {
                    "text": "Garga Hora Shastra (75 Key Principles - Balarishta)",
                    "chapter": "Extracts/Principles",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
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

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nAdded {added_count} new Garga yogas (Phase 2).")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    expand_garga_yogas_phase2()
