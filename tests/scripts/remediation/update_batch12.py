from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# BATCH 12 UPDATES: Multi-Variant definitions (Kahala, Parvata, Chamara, Dhenu) + Hara Reformating

updates = [
    {
        "name": "Kahala Yoga",
        "category": "Named",
        "system": "Parashara",
        "description": "Kahala Yoga ('Large Drum') is a powerful Raja Yoga from BPHS (Ch. 36) that confers command, leadership, and aggressiveness. **Formation Logic**: It forms through three primary variations centering on strength and quadrant relationships: (1) The Lords of the 4th and 9th houses are in Mutual Kendras (Angles) to one another, and the Lagna Lord is strong. (2) The 4th Lord and Jupiter are in Mutual Kendras, and the Lagna Lord is strong. (3) The 4th Lord is Exalted or in its Own Sign, and is conjoined with or aspected by the 10th Lord. **Effects**: The native is energetic, adventurous, courageous, and charming; they command an army (or large teams/organization); they possess villages/cities (property/real estate) and vehicles; they may exhibit some aggression or brashness ('drum-like' loud authority) but command respect and obedience. **Strengths**: Requires Lagna Lord strength to ensure the aggression is channeled constructively. **Context**: Represents the power to declare authority and mobilize resources (4th house).",
        "rule": "Forms if ANY condition met: (1) 4th Lord & 9th Lord in Mutual Kendras AND Lagna Lord strong; (2) 4th Lord & Jupiter in Mutual Kendras AND Lagna Lord strong; (3) 4th Lord is Exalted/Own Sign AND conjoined/aspected by 10th Lord.",
        "aliases": ["Kahala"],
        "sources": [{"text": "BPHS", "chapter": "36"}],
    },
    {
        "name": "Parvata Yoga",
        "category": "Named",
        "system": "Parashara",
        "description": "Parvata Yoga ('Mountain') is a Nabhasa-class (sometimes classified as Named) Raja Yoga indicating stability, permanence, and elevation. **Formation Logic**: Forms via three variations: (1) Benefic planets occupy Kendras, and 7th/8th houses are vacant or occupied only by benefics. (2) Lagna Lord and 12th Lord are in mutual Kendras and aspected by beneficial planets. (3) Dispositor of the Lagna Lord is Exalted or in Own Sign and placed in a Kendra or Trikona. **Effects**: The native has a stable, mountain-like status; possesses everlasting wealth and happiness; is eloquent, charitable, and learned in Shastras; rules over the earth (land/property); has strong leadership; is lustrous and famous. **Context**: Emphasizes the strength of the Lagna and its dispositor, or the purity of the angles (Kendras), creating an unshakable foundation for life.",
        "rule": "Forms if ANY condition met: (1) Benefics in Kendras AND (7th/8th vacant OR benefics only); (2) Lagna Lord & 12th Lord in Mutual Kendras AND Aspected by Benefics; (3) Dispositor of Lagna Lord is Exalted/Own Sign AND in Kendra/Trikona.",
        "aliases": ["Parvata"],
        "sources": [{"text": "BPHS", "chapter": "35/36"}],
    },
    {
        "name": "Chamara Yoga",
        "category": "Named",
        "system": "Parashara",
        "description": "Chamara Yoga ('Chaurie/Royal Fan') is a Raja Yoga signifying royal honor and intellectual brilliance. **Formation Logic**: Forms via two main methods: (1) Lagna Lord is Exalted in a Kendra and aspected by Jupiter. (2) Two distinct benefic planets occupy the Lagna, 7th, 9th, or 10th house. **Effects**: The native grows in prosperity like the waxing moon; is eloquent, scholarly, and wise; is honored by kings/authority figures; lives a long life (70+ years); is a repository of Vedas/knowledge. **Context**: The Chamara (Fan) is a symbol of royalty and service to the divine. This yoga grants a position of high respect and intellectual command.",
        "rule": "Forms if ANY condition met: (1) Lagna Lord Exalted in Kendra AND Aspected by Jupiter; (2) Two Benefics occupy Lagna, 7th, 9th, or 10th House.",
        "aliases": ["Chamara"],
        "sources": [{"text": "BPHS", "chapter": "36"}],
    },
    {
        "name": "Dhenu Yoga",
        "category": "Named",
        "system": "Parashara",
        "description": "Dhenu Yoga ('Cow') is a Dhana Yoga (Wealth Yoga) focusing on the 2nd house of assets and sustenance. **Formation Logic**: Benefic planets occupy or aspect the 2nd House, AND the 2nd Lord is strong (placing in Own/Exaltation sign, in Kendra/Trikona) and Unafflicted (not combust, no malefic association). **Effects**: The native possesses immense gold, wealth, and grains (resources); lives equal to a king; has excellent speech and learning; feeds many people (charitable like the cow); enjoys high standard of living. **Context**: Vitalizes the 2nd house of accumulated wealth and family. Only valid if the 2nd Lord is strong.",
        "rule": "Benefic planets occupy/aspect 2nd House AND 2nd Lord is Strong (Own/Exalted in Kendra/Trikona) & Unafflicted.",
        "aliases": ["Dhenu"],
        "sources": [{"text": "BPHS", "chapter": "36"}],
    },
    {
        "name": "Hara Yoga",
        "category": "Named",
        "system": "Parashara",
        "description": "Hara Yoga is one of the Hari-Hara-Brahma yogas, related to Lord Shiva (Hara). Named after Lord Shiva in his Hara (Destroyer of Ignorance) aspect. **Formation Logic**: Benefic planets occupy the 4th, 8th, and 9th houses from the 7th house lord. **Effects**: The native possesses energy and strength to achieve ambitious goals; shows exceptional courage and bravery; gains success in competitive endeavors, battles, and litigation; achieves victory over adversaries. **Context**: This yoga emphasizes Shiva's role as the destroyer of illusion and ego, leading to spiritual awakening. When combined with Hari and Brahma yogas, it completes the Trimurti-level blessings.",
        "rule": "Benefic planets in 4th, 8th, and 9th houses from the 7th Lord. Alternate name for Shiva component of Trimurti.",
        "aliases": ["Hara", "Hara (Trimurti)", "Shiva Yoga"],
        "sources": [{"text": "BPHS", "chapter": "36"}],
    },
]

# Apply updates
for new_obj in updates:
    target_name = new_obj["name"]
    found = False
    for i, y in enumerate(data["yogas"]):
        if y["name"] == target_name:
            # Preservation of 'old' aliases if needed, but here we set definitive ones
            # We want to keep the detailed descriptions
            data["yogas"][i].update(new_obj)
            print(f"Updated: {target_name}")
            found = True
            break

    if not found:
        print(f"Adding New: {target_name}")
        data["yogas"].append(new_obj)

with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
