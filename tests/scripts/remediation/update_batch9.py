import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# Enriched descriptions - Batch 9 (Garga Rajayogas & Misc)
updates = {
    # GARGA HORA RAJAYOGAS (Strict Specificity)
    "Rajayoga (Garga - Libra Lagna Specific)": {
        "description": "Rajayoga (Garga - Libra Lagna with Moon/Mercury) is a specific Rajayoga for Libra Ascendant formed when Moon and Mercury are conjunct in Gemini (9th house). **Formation Logic**: Lagna MUST be Libra; Moon (10th lord) and Mercury (9th/12th lord) must both be in the 9th house (Gemini). **Effects per Garga Hora**: High wealth, luck, and status; success through intellect and commerce; eloquent speech; integrated wisdom (9th) and career (10th); religious or philosophical prominence. **Context**: Specific Garga rule for Libra Lagna utilizing the 9th-10th lord conjunction in the 9th house.",
        "rule": "Lagna Libra AND Moon + Mercury in 9th house (Gemini). Strict Garga rule for Libra Ascendant.",
    },
    "Rajayoga (Garga - Moon & Mercury in Gemini 9th)": {
        "description": "Rajayoga (Garga - Moon & Mercury in Gemini 9th) is the same formation as the Libra Lagna specific yoga, emphasizing the sign placement. **Formation Logic**: Moon and Mercury simultaneous placement in Gemini in the 9th house (implying Libra Lagna). **Effects per Garga Hora**: Rajayoga results - status, power, wealth; brilliance in communication; favor from superiors. **Context**: Duplicate logic to 'Libra Lagna Specific' but often listed separately - confirms 9th house Gemini placement.",
        "rule": "Moon + Mercury in Gemini in 9th house. (Implies Libra Lagna). Strict sign/house specific.",
    },
    "Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries)": {
        "description": "Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries) is a precise chart configuration for Libra Ascendant. **Formation Logic**: Lagna Libra. Moon and Saturn in 2nd house (Scorpio); Jupiter in 7th house (Aries); Rahu and Venus in 10th house (Cancer). All conditions must be met. **Effects per Garga Hora**: Royal fortune and massive wealth; native becomes like a king/ruler; success despite initial struggles (Saturn 2nd); victory over enemies. **Context**: Extremely specific 'chart-like' yoga from Garga Hora combining multiple centers of power.",
        "rule": "Lagna Libra; Moon + Saturn in 2nd (Scorpio); Jupiter in 7th (Aries); Rahu + Venus in 10th (Cancer). All conditions mandatory.",
    },
    "Rajayoga (Garga - Rahu/Moon 10th)": {
        "description": "Rajayoga (Garga - Rahu/Moon 10th) refers to a specific rule: 'If Saturn and Moon are in Lagna, Sun and Jupiter in Trines, and Mars in 10th'. The name 'Rahu/Moon 10th' in some databases corresponds to this complex rule or alternatively the specific Rahu/Moon conjunction in 10th which Garga praises if well-aspected. **Formation Logic (Primary Garga Rule)**: Saturn + Moon in Lagna; Sun + Jupiter in Trikonas (5/9); Mars in 10th. **Alternative (Strict)**: Rahu and Moon conjunct in 10th house. **Effects per Garga Hora**: Kingly status; renown; authority; success in administration or miliary; public fame. **Context**: We use the Primary Garga Rule (Saturn/Moon Lagna, Mars 10th, etc.) as the main definition for high Rajayoga.",
        "rule": "Saturn + Moon in Lagna; Sun + Jupiter in Trikonas (5th/9th); Mars in 10th house. Strict chart configuration.",
    },
    "Rajayoga (Garga - Saturn 6th Libra)": {
        "description": "Rajayoga (Garga - Saturn 6th Libra) is formed when Saturn is in Libra AND in the 6th house. This implies Taurus Lagna. **Formation Logic**: Lagna Taurus; Saturn in 6th house (Libra). Saturn is Exalted here. **Effects per Garga Hora**: Victory over enemies; immense wealth; resilience and hard work leading to success; long life; service-oriented leadership; conquest of obstacles. **Context**: Saturn is Yogakaraka for Taurus (ruling 9th/10th) - its exaltation in 6th (Upachaya) makes it invincible.",
        "rule": "Lagna Taurus; Saturn in 6th house (Libra) Exalted. Strict sign/house specific.",
    },
    "Rajayoga (Garga - Saturn/Moon Lagna, Mars 10th)": {
        "description": "Rajayoga (Garga - Saturn/Moon Lagna, Mars 10th) is a complex chart configuration Rajayoga. **Formation Logic**: Saturn and Moon in Lagna (Ascendant); Sun and Jupiter in Trikonas (5th or 9th house); Mars in 10th house (Digbala). **Effects per Garga Hora**: The native becomes a king or equal to a king; supreme authority; wealth; fame; military or political success. **Context**: Combines emotional discipline (Saturn-Moon), divine blessing (Sun-Jupiter in Trikona), and executive power (Mars 10th).",
        "rule": "Saturn + Moon in Lagna; Sun + Jupiter in Trikonas; Mars in 10th. Complex multi-planet formation.",
    },
    "Rajayoga (Garga - Sun in 9th Leo)": {
        "description": "Rajayoga (Garga - Sun in 9th Leo) forms when the Sun is in its own sign (Leo) and placed in the 9th house. This implies Sagittarius Lagna. **Formation Logic**: Lagna Sagittarius; Sun in 9th house (Leo). **Effects per Garga Hora**: Father's prosperity; highly religious and dharmic nature; fame; fortune; spiritual leadership; success in foreign lands; royal status. **Context**: Sun (9th lord) in 9th house in own sign creates Bhagyudaya (rise of fortune).",
        "rule": "Lagna Sagittarius; Sun in 9th house (Leo). Strict sign/house specific.",
    },
    "Rajayoga (Garga - Sun/Mercury 10th, Rahu 6th)": {
        "description": "Rajayoga (Garga - Sun/Mercury 10th, Rahu 6th) is a powerful career yoga. **Formation Logic**: Sun and Mercury conjunct in the 10th house (Budhaditya in Karma Bhava) AND Rahu placed in the 6th house. **Effects per Garga Hora**: Professional brilliance; crushing of enemies and competitors (Rahu 6th); government authority; high administrative success; fame in career. **Context**: Combines Kingly authority (Sun in 10th) with tactical victory (Rahu 6th).",
        "rule": "Sun + Mercury in 10th house AND Rahu in 6th house. Strict placement.",
    },
    "Rajayoga (Garga - Sun/Moon/Mars)": {
        "description": "Rajayoga (Garga - Sun/Moon/Mars) refers to the conjunction of these three planets in specific auspicious houses (Kendra/Trikona). **Formation Logic**: Sun, Moon, and Mars conjunct in a single sign, placed in 1st, 4th, 7th, 10th, 5th, or 9th house. **Effects per Garga Hora**: Brave and valorous; wealthy; leadership qualities; success in political or military fields; fluctuating emotions but strong will. **Context**: Conjunction of the three fiery/active planets. Needs good house placement.",
        "rule": "Sun + Moon + Mars conjunct in Kendra (1/4/7/10) or Trikona (5/9). Strength depends on sign.",
    },
    # OTHER UNENRICHED YOGAS - Batch 9
    "Kusuma Yoga": {
        "description": "Kusuma Yoga ('Flower') is a complex Rajayoga described in Jaimini and Phaladipika. **Formation Logic**: (1) Venus in Kendra in a Fixed Sign (Taurus/Leo/Scorpio/Aquarius); (2) Moon in 5th or 9th house with benefics; (3) Saturn in 10th house. OR: Jupiter in Lagna, Moon in 7th, Sun in 8th from Moon (2nd house). **Effects**: Native is equal to a king; protector of kinsmen; wealthy; clear intellect; illustrious reputation (like a flower's fragrance). **Context**: Rare combination creating high status.",
        "rule": "Venus in Fixed Sign Kendra + Moon in 5/9 + Saturn in 10th. OR Jupiter Lagna + Moon 7th + Sun 2nd.",
    },
    "Srinatha Yoga": {
        "description": "Srinatha Yoga ('Lord of Prosperity') is a powerful wealth and status yoga, specifically favored for Sagittarius Lagna. **Formation Logic**: (1) 7th Lord resides in 10th House; (2) 10th Lord is with 9th Lord. OR: Mercury, Venus, 9th Lord in Kendra/Trikona in good dignity. **Effects**: Wealth; lord of wealth (Kubera); religious; eloquent; successful leader; attainments in spirituality and materialism. **Context**: Specific connection of 7th, 9th, 10th lords creating Lakshmi-Narayana energy.",
        "rule": "7th Lord in 10th house AND 10th Lord conjunct 9th Lord. OR Mercury+Venus+9th Lord in Kendra/Trikona.",
    },
    "Srikantha Yoga": {
        "description": "Srikantha Yoga is one of the Trimurti (Shiva) yogas. **Formation Logic**: Lagna Lord, Sun, and Moon are ALL in Exaltation, Own, or Friendly signs AND placed in Kendras or Trikonas. **Effects**: Devotee of Shiva; virtuous; wealthy; radiates power; spiritual attainments; benevolent leader; wears rudraksha/sacred symbols. **Context**: Strength of the three key identity factors (Lagna Lord, Sun, Moon).",
        "rule": "Lagna Lord + Sun + Moon all in Kendra/Trikona AND in Own/Exalted/Friendly signs.",
    },
    "Tripadargala": {
        "description": "Tripadargala Rajayoga is a Jaimini Argala yoga. **Formation Logic**: Yogada (Aspecting Planet) in Fixed Sign. Benefic planets occupy THREE Argala signs (2nd, 4th, 11th from Yogada) without obstruction (Virodha). **Effects**: High status; wealth flows from multiple sources; successful interventions; sustained prosperity. 'Tripada' means three-footed/three-pillared support.",
        "rule": "Yogada in Fixed Sign + Benefics in 2nd, 4th, 11th from it (unobstructed). Jaimini Argala system.",
    },
    "Ardhargala": {
        "description": "Ardhargala Rajayoga is a Jaimini Argala yoga. **Formation Logic**: Yogada (Aspecting Planet) in Dual Sign. Benefics occupy Argala signs (2nd, 4th, 11th). 'Ardha' implies partial or half - typically involving fewer Argala positions than Tripada, or specific to Dual signs. **Effects**: Moderate to high success; wealth; support from family and career. **Context**: Jaimini system - Argala support for the Yogada.",
        "rule": "Yogada in Dual Sign + Benefics in Argala positions (2nd/4th/11th). Jaimini system.",
    },
    "Padargala": {
        "description": "Padargala Rajayoga is a Jaimini Argala yoga. **Formation Logic**: Benefic planets or Exalted Malefics in the 5th or 9th house (Trikona Argala) from the Yogada. **Effects**: Success through intelligence, children, or luck (5th/9th matters); spiritual merit supporting status. 'Pada' relates to the foot or foundation. **Context**: Jaimini Argala based on Trikonas.",
        "rule": "Benefic/Exalted Malefic in 5th or 9th from Yogada. Jaimini Trikona Argala.",
    },
}

# Apply updates
updated_count = 0
for name, new_data in updates.items():
    for y in data["yogas"]:
        if y["name"].lower() == name.lower():
            y["description"] = new_data["description"]
            y["rule"] = new_data["rule"]
            print(f"Updated: {y['name']}")
            updated_count += 1
            break

# Save
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n{updated_count} yogas updated and saved!")
