from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# Enriched descriptions - Batch 11 (Final Polish & Missing)
updates = {
    "Sivaraja Yoga": {
        "description": "Sivaraja Yoga (or Siva Yoga) is a powerful Rajayoga indicating leadership and authority. **Formation Logic**: Strong connection between the lords of the 5th (Creativity/Poorvapunya), 9th (Sage / Luck), and 10th (Authority) houses. Specifically: 5th Lord in 9th, 9th Lord in 10th, and 10th Lord in 5th (Parivartana chain). Alternatively: Jupiter aspecting the Sun in good dignity. **Effects**: The native becomes a ruler, high official, or administrative head; immense political power; strategic wisdom; virtuous nature. **Context**: Connects the Dharma (9), Karma (10), and Punya (5) houses in a circuit of power.",
        "rule": "Exchange/Connection between 5th, 9th, and 10th Lords. OR Jupiter aspecting Sun (in strong position).",
    },
    "Poornargala": {
        "description": "Poornargala Rajayoga ('Full Bolt/Support') is the highest form of Argala yoga in Jaimini astrology. **Formation Logic**: A Yogada planet (Aspecting Planet) placed in a Movable Sign, supported by planets in at least THREE Argala positions (2nd, 4th, 11th, 5th, or 9th from it) without obstruction (Virodha). **Effects**: Supreme Royal Status; kingly fortune; unstoppable rise; support from all quarters (financial, social, political); obstacles are removed automatically. **Context**: 'Poorna' means Full/Complete - maximum planetary support mechanism.",
        "rule": "Yogada in Movable Sign + Planets in 3+ Argala signs (2/4/11/5/9) without obstruction. Highest Jaimini Rajayoga.",
    },
    "Vallaki": {
        "description": "Vallaki Yoga (also known as Vina Yoga) is a Nabhasa Sankhya yoga formed by the distribution of planets. **Formation Logic**: All 7 planets (Sun to Saturn) occupying exactly 7 distinct signs (1 planet per sign). **Effects**: The native is skilled in arts, music, and dance; has many friends; wealthy; fond of pleasure; eloquent; distinct individuality. **Context**: Unlike other Sankhya yogas (clustering), this represents maximum distribution and balance. 'Vallaki' is a stringed instrument (Vina).",
        "rule": "7 Planets occupying 7 distinct signs. (Sankhya Yoga).",
    },
    "Dhana Yoga (Lunar)": {
        "description": "Dhana Yoga (Lunar) refers to specific wealth-generating combinations centered on the Moon (Chandra Lagna). **Formation Logic**: (1) Benefics (Jupiter, Venus, Mercury) in Upachaya houses (3, 6, 10, 11) from the Moon (also known as Vasumathi Yoga). (2) Moon in Taurus/Cancer in Kendra/Trikona aspected by Jupiter (Gauri Yoga). (3) Moon in Taurus in 2nd house with benefics. **Effects**: Independent wealth; financial reliance on one's own efforts; continuous flow of funds; prosperity rising over time. **Context**: Moon represents the mind/resources; benefics in Upachayas from Moon ensure growth of resources.",
        "rule": "Benefics in Upachayas (3/6/10/11) from Moon. OR Moon in Taurus/Cancer aspected by Jupiter.",
    },
    "Dhana Yoga": {
        "description": "Dhana Yoga (General) represents the classic Wealth combinations. **Formation Logic**: Interaction (Conjunction/exchange/aspect) between the Lords of Wealth (2nd), Speculation (5th), Luck (9th), and Gains (11th). Strong Lagna Lord is essential. **Effects**: Financial prosperity; accumulation of assets; success in business/investments; luck in money matters. **Context**: The more connections between these 'money houses', the stronger the yoga. 2nd/11th connection is most direct.",
        "rule": "Connection between lords of 2nd, 5th, 9th, 11th. (Any pair, stronger if multiple).",
    },
    # Polishing recently touched ones to ensure length > 450
    "Asubha Yoga": {
        "description": "Asubha Yoga ('Inauspicious') is a general category for malefic-dominant charts. **Formation Logic**: Malefic planets (Saturn, Mars, Rahu, Ketu, Sun) occupying the Lagna (Ascendant) OR concentrated in Dusthana houses (6th, 8th, 12th) without sufficient benefic aspect. **Effects**: Struggles and obstacles in early life; potential health issues; pessimism; delays in success; difficult environment; need for perseverance. **Context**: 'Asubha' means unpleasant/inauspicious. It highlights areas of life requiring remedial karma or endurance.",
        "rule": "Malefics occupying Lagna or concentrated in Dusthanas (6/8/12). General malefic dominance.",
    },
    "Srikantha Yoga": {
        "description": "Srikantha Yoga is one of the three 'Trimurti Yogas' dedicated to Shiva. **Formation Logic**: The Lagna Lord, the Sun, and the Moon must ALL be placed in Kendra (1/4/7/10) or Trikona (5/9) houses, AND simultaneously be in their Own, Exalted, or Friendly signs. **Effects**: The native is a devotee of Shiva; virtuous; radiates power and authority; endowed with Shiva-like qualities (benevolence mixed with power); wealthy; spiritually inclined; wears sacred symbols (Rudraksha). **Context**: Strengthening the three anchors of the chart (Lagna, Sun, Moon) creates an unshakable personality.",
        "rule": "Lagna Lord + Sun + Moon all in Kendra/Trikona AND in good dignity (Own/Exalted/Friendly).",
    },
}

# Apply updates
updated_count = 0
for name, new_data in updates.items():
    found = False
    for y in data["yogas"]:
        if y["name"].lower() == name.lower():
            y["description"] = new_data["description"]
            y["rule"] = new_data["rule"]
            print(f"Updated: {y['name']}")
            updated_count += 1
            found = True
            break

    # Handle fuzzy matches if needed (e.g. Dhana Yoga (Lunar) vs Dhana Yoga)
    if not found:
        # Try finding without "Yoga" suffix or similar
        clean_name = name.replace(" Yoga", "").lower()
        for y in data["yogas"]:
            if y["name"].lower() == clean_name:
                y["description"] = new_data["description"]
                y["rule"] = new_data["rule"]
                print(f"Updated (fuzzy match): {y['name']}")
                updated_count += 1
                found = True
                break

# Save
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n{updated_count} yogas updated and saved!")
