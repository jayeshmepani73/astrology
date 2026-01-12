
import json

def enrich_batch13():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    updates = [
        {
            "name": "Amsavatara Yoga",
            "rule": "Venus and Jupiter in Kendra (1/4/7/10) AND Saturn Exalted in Kendra (Libra) AND Movable Lagna (Aries/Cancer/Libra/Capricorn).",
            "description": "Amsavatara Yoga ('Incarnation of a Portion of God') is a rare and powerful yoga described in BPHS (Chapter 35/36). It forms when Venus and Jupiter are in Kendra houses, while Saturn is exalted in a Kendra house, and the Ascendant is a Movable sign. **Formation Logic**: Combines the wisdom of Jupiter, the luxury/arts of Venus, and the disciplined power of Exalted Saturn (Shasha Yoga component) in a dynamic Movable Lagna. **Effects**: The native is said to be an unsullied scholar, equal to a ruler, fond of pleasures but with controlled passions, highly intelligent, and knowledgeable in scriptures (Vedanta). They possess executive power and artistic sensitivity.",
            "context": "Represents a high-level incarnation of divine qualities - mixing enjoyment (Venus) with wisdom (Jupiter) and authority (Saturn)."
        },
        {
            "name": "Harihara Brahma Yoga",
            "rule": "Benefics in 2/8/12 from 2nd Lord (Hari) OR Benefics in 4/8/9 from 7th Lord (Hara) OR Benefics in 4/10/11 from Lagna Lord (Brahma).",
            "description": "Harihara Brahma Yoga is a composite 'super-yoga' from BPHS (Chapter 36) comprising three subsidiary yogas: Hari (Preserver), Hara (Destroyer), and Brahma (Creator). It forms when benefic planets occupy specific positions relative to the lords of the 2nd, 7th, or 1st houses. **Formation Logic**: A native can have one, two, or all three components. (1) **Hari**: Benefics in 2, 8, 12 from 2nd Lord. (2) **Hara**: Benefics in 4, 8, 9 from 7th Lord. (3) **Brahma**: Benefics in 4, 10, 11 from Lagna Lord. **Effects**: If all three exist, the native is a supreme knower of truth, conquering the three worlds (Creation, Preservation, Destruction), immensely wealthy, learned, and blessed with children. Even one component gives strong results related to its deity (Wealth/Sustenance for Hari; Power/Transformation for Hara; Wisdom/Creation for Brahma).",
            "context": "Combines the powers of the Hindu Trinity."
        },
        {
            "name": "Kusuma Yoga",
            "rule": "Venus in Kendra AND Moon in Trikona with a Benefic AND Saturn in 10th House AND Fixed Lagna.",
            "description": "Kusuma Yoga ('Flower') is a specific Nabhasa-related combination from BPHS (Chapter 36). **Formation Logic**: Requires four specific conditions: (1) Fixed Lagna (Taurus, Leo, Scorpio, Aquarius). (2) Venus in a Kendra (1, 4, 7, 10). (3) Moon in a Trikona (5, 9) conjunct a Benefic. (4) Saturn in the 10th House. **Effects**: The native is like a king, distinct within their family/clan, charitable, enjoying pleasures, spotless in reputation, and a leader of the town or headman. The 10th house Saturn gives authority, while Venus and Moon provide grace and public appeal.",
            "context": "Produces a personality that 'blossoms' like a flower - attractive yet authoritative."
        },
        {
            "name": "Matsya Yoga",
            "rule": "Benefics in Lagna and 9th House AND Malefics in 4th and 8th Houses AND Mixed planets in 5th House.",
            "description": "Matsya Yoga ('Fish') is an Akriti Nabhasa Yoga strictly defined in BPHS (Chapter 35). **Formation Logic**: The planetary pattern resembles a fish. (1) Benefics (Jupiter/Venus) must occupy the 1st (Head) and 9th (Tail/Fins) houses. (2) Malefics occupy the 4th and 8th houses (the belly/sides). (3) The 5th house contains mixed influences. **Effects**: The native is an astrologer or knower of signs, synonymous with a deep ocean of knowledge; virtuous, strong, follows good conduct, and famous. They can navigate the 'ocean of life' skillfully.",
            "context": "One of the 20 Akriti Yogas dealing with geometric shapes of planetary distribution."
        },
        {
            "name": "Kurma Yoga",
            "rule": "Benefics in 5th, 6th, and 7th Houses occuping Own/Exaltation/Friendly Signs. (Alternate: Malefics in 1/3/11 in Own/Exaltation).",
            "description": "Kurma Yoga ('Tortoise') is an Akriti Nabhasa Yoga from BPHS (Chapter 35). **Formation Logic**: Benefic planets occupy the 5th, 6th, and 7th houses (houses of intelligence, service, and partnership) and must be in strong dignity (Own, Exalted, or Friendly signs). **Effects**: The native is like a king, famous, happy, helpful to others, righteous, stable in mind, and fond of their own country/home. Like a tortoise, they are stable, withdrawn/introspective when needed, and carry heavy responsibilities with grace.",
            "context": "Represents stability, longevity, and foundational support."
        }
    ]

    count = 0
    for new_obj in updates:
        found_idx = -1
        target = new_obj['name']
        
        # Find exact or close match
        for i, y in enumerate(data['yogas']):
             if y['name'] == target or target.replace(' Yoga','') == y['name']:
                 found_idx = i
                 break
        
        if found_idx != -1:
            # Update fields
            y = data['yogas'][found_idx]
            y['name'] = target # Ensure standard name
            y['rule'] = new_obj['rule']
            # Reconstruct detailed description with headers if not manually provided
            if '**Formation Logic**' not in new_obj['description']:
               # (Shouldn't happen for this script as I wrote them above)
               pass
            y['description'] = new_obj['description']
            count += 1
            print(f"Updated: {target}")
        else:
            print(f"Warning: {target} not found in JSON.")

    if count > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Successfully enriched {count} yogas.")

if __name__ == "__main__":
    enrich_batch13()
