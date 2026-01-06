#!/usr/bin/env python3
"""
Add missing yogas identified from deep web research.
"""

import json

FILE_PATH = "tests/data/yogas_merged_comprehensive.json"

NEW_YOGAS = [
    {
        "name": "Dainya Parivartana Yoga",
        "category": "Parivartana",
        "system": "Parashara",
        "description": "Dainya Parivartana Yoga ('Mutual Misery Exchange') is one of the three types of Parivartana Yogas described in BPHS, formed when the lord of an auspicious house (1st, 2nd, 4th, 5th, 7th, 9th, 10th, or 11th) exchanges signs with the lord of a Dusthana house (6th, 8th, or 12th). This exchange creates a challenging combination where the benefic house becomes tainted by association with malefic significations. **Effects**: The native may face troubles from enemies, diseases, debts (6th house involvement); sudden obstacles, transformations, losses, or hidden enemies (8th house); or expenses, losses, isolation, and spiritual challenges (12th house). The mind may be unsteady, and there can be delays and struggles in the areas ruled by the auspicious house involved. **Mitigation**: Strong benefic aspects, particularly from Jupiter, can reduce negative effects. The yoga should be analyzed in context of the overall chart strength. There are 30 possible Dainya Parivartana combinations.",
        "rule": "Exchange of signs between the lord of an auspicious house (1, 2, 4, 5, 7, 9, 10, 11) and the lord of a Dusthana house (6th, 8th, or 12th).",
        "aliases": [
            "Dainya Yoga",
            "Dainya Parivartana",
            "Mutual Misery Yoga"
        ],
        "systems": [
            "Parashara"
        ],
        "categories": [
            "Parivartana",
            "Arishta"
        ],
        "sources": [
            {
                "system": "Parashara",
                "text": "Brihat Parashara Hora Shastra",
                "chapter": "36"
            }
        ],
        "nadi_attribution": None,
        "cancellation_rules": [
            "Strong aspect from Jupiter on the exchanging planets or houses can mitigate negative effects.",
            "If the Dusthana lord is also a functional benefic for the ascendant, effects are less severe.",
            "Overall chart strength and the presence of Raja Yogas can outweigh the Dainya effects."
        ],
        "strength_conditions": [
            "More problematic when the Dusthana lord is a natural malefic (Mars, Saturn).",
            "Effects are stronger during the Dasha/Antardasha of the planets involved in the exchange.",
            "Worse if the Moon or Lagna is also afflicted."
        ]
    },
    {
        "name": "Vaitanik Yoga",
        "category": "Raja",
        "system": "Jaimini",
        "description": "Vaitanik Yoga is a specialized Jaimini Raja Yoga formed when Mars, Venus, and Ketu are positioned in the 3rd house from each other and mutually aspect one another according to Jaimini's sign-based aspects. This triangular arrangement creates a powerful combination for success and fame. Mars brings courage, action, and competitive drive; Venus provides charm, artistic abilities, and social grace; Ketu adds spiritual depth, unconventional thinking, and past-life merit. **Effects**: The native achieves success through bold, innovative actions; gains fame and recognition in their field; possesses a unique blend of aggression and refinement; may excel in artistic or creative pursuits with spiritual undertones; attracts public attention and follows an unconventional path to success. This yoga is particularly powerful when the planets are well-placed by sign and aspected by benefics.",
        "rule": "Mars, Venus, and Ketu positioned in 3rd house from each other with mutual Jaimini aspects.",
        "aliases": [
            "Vaitanik",
            "Vaitaanik Yoga"
        ],
        "systems": [
            "Jaimini"
        ],
        "categories": [
            "Raja",
            "Special"
        ],
        "sources": [
            {
                "system": "Jaimini",
                "text": "Jaimini Sutras",
                "chapter": "Unspecified"
            }
        ],
        "nadi_attribution": None,
        "cancellation_rules": [
            "Effects reduced if any of the three planets (Mars, Venus, Ketu) are severely afflicted or debilitated.",
            "Weaker if the triangular formation is broken by combustion or planetary war."
        ],
        "strength_conditions": [
            "Stronger when Mars, Venus, and Ketu are in their own, exalted, or friendly signs.",
            "Enhanced when the formation occurs in Kendras or Trikonas from the Lagna or Karakamsha.",
            "Results manifest primarily during the Dasha periods of the involved planets."
        ]
    }
]


def add_yogas():
    with open(FILE_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    yogas = data.get("yogas", [])
    existing_names = {y.get("name") for y in yogas}
    
    added = 0
    for yoga in NEW_YOGAS:
        if yoga["name"] not in existing_names:
            yogas.append(yoga)
            print(f"  Added: {yoga['name']}")
            added += 1
        else:
            print(f"  Skipped (already exists): {yoga['name']}")
    
    # Sort alphabetically
    yogas.sort(key=lambda x: x.get("name", "").lower())
    
    data["yogas"] = yogas
    
    with open(FILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"\nAdded {added} new yogas. Total count: {len(yogas)}")


if __name__ == "__main__":
    add_yogas()
