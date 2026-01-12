
import json

def add_missing_batch13():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    new_yogas = [
        {
            "name": "Devendra Yoga",
            "category": "Named",
            "rule": "Fixed Lagna (Fixed Signs) AND Exchange between Lagna/11th Lords AND Exchange between 2nd/10th Lords.",
            "description": "Devendra Yoga is a superior Raja Yoga described in BPHS/various classics, named after the King of Gods (Indra). **Formation Logic**: It requires specific Parivartana (Exchange) combinations in a Fixed Lagna (Taurus/Leo/Scorpio/Aquarius): (1) Exchange between Lagna Lord and 11th Lord. (2) Exchange between 2nd Lord and 10th Lord. **Effects**: The native becomes a ruler of men, comparable to Indra; possesses immense wealth (2nd/11th connection); enjoys a high reputation; commands vast resources; is beautiful or attractive; and has a regal demeanor. It creates a powerful link between Self (1st), Gains (11th), Wealth (2nd), and Career (10th). **Context**: Indra is the deity of thunder, rain, and the heavens, symbolizing supreme sovereignty.",
            "aliases": ["Indra Yoga"],
            "system": "Parashara",
            "sources": [{"text": "BPHS", "chapter": "Raja Yogas"}]
        },
        {
            "name": "Makuta Yoga",
            "category": "Named",
            "rule": "Jupiter in 9th from 9th Lord AND Benefic in 9th from Jupiter AND Saturn in 10th House.",
            "description": "Makuta Yoga ('Crown') is a powerful leadership yoga mentioned in classics like '300 Important Combinations' and grounded in BPHS principles. **Formation Logic**: A complex chain: (1) Jupiter is in the 9th house from the 9th Lord. (2) A Benefic planet is in the 9th house from Jupiter. (3) Saturn is in the 10th House. **Effects**: The native becomes a king or a powerful head of a region/group (traditionally 'lord of forest tribes' or hunters, implying unconventional or self-made authority); possesses a strong, sometimes ruthless will; commands obedience; is victorious over enemies; and achieves high status. **Context**: The 'Crown' symbolism indicates sovereign authority, often achieved through personal might (Saturn in 10th) and fortune (Jupiter/9th house linkage).",
            "aliases": ["Makuṭa Yoga"],
            "system": "Parashara",
            "sources": [{"text": "Classic/BPHS", "chapter": "Raja Yogas"}]
        },
        {
            "name": "Chandika Yoga",
            "category": "Named",
            "rule": "Fixed Lagna AND 6th Lord aspects Lagna AND Sun conjunct Lords of Navamshas occupied by 6th and 9th Lords.",
            "description": "Chandika Yoga is a fierce and powerful yoga named after the Goddess Chandika (a form of Durga). **Formation Logic**: (1) Fixed Lagna. (2) 6th Lord aspects the Lagna. (3) Sun is conjunct the lords of the Navamshas occupied by the 6th Lord and 9th Lord. **Effects**: The native is aggressive, charitable, wealthy, famous, and long-lived; attains power through overcoming enemies and obstacles; possesses a commanding, clear, and sometimes fierce intellect. Often linked to military or political leadership involving conflict. **Context**: Chandika represents the power to destroy negativity and enemies, granting victory through struggle.",
            "aliases": ["Chandīka Yoga"],
            "system": "Parashara/Jaimini",
            "sources": [{"text": "300 Combinations/BPHS", "chapter": "Raja Yogas"}]
        }
    ]

    added_count = 0
    names = [y['name'] for y in data['yogas']]
    
    for ny in new_yogas:
        if ny['name'] not in names:
            data['yogas'].append(ny)
            added_count += 1
            print(f"ADDED: {ny['name']}")
        else:
            print(f"Skipped: {ny['name']} (Already Exists)")

    if added_count > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Successfully added {added_count} new yogas.")

if __name__ == "__main__":
    add_missing_batch13()
