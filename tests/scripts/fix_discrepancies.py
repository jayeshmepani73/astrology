
import json

def fix_discrepancies():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 1. HARIHARA BRAHMA YOGA (BPHS Ch 36)
    # Confirming the 3-part definition is authentic BPHS.
    harihara = {
        "name": "Harihara Brahma Yoga",
        "rule": "Benefics in 2/8/12 from 2nd Lord (Hari) OR Benefics in 4/8/9 from 7th Lord (Hara) OR Benefics in 4/10/11 from Lagna Lord (Brahma).",
        "description": "Harihara Brahma Yoga is a composite 'super-yoga' described in BPHS (Chapter 36, Verses 35-36). It comprises three subsidiary yogas representing the Trinity: **Hari Yoga** (Preserver), **Hara Yoga** (Destroyer), and **Brahma Yoga** (Creator). **Formation Logic**: (1) **Hari**: Benefics in 2nd, 8th, and 12th houses from the 2nd Lord. (2) **Hara**: Benefics in 4th, 8th, and 9th houses from the 7th Lord. (3) **Brahma**: Benefics in 4th, 10th, and 11th houses from the Lagna Lord. **Effects**: If all three form, the native is a supreme knower of truth, conquering the three worlds. Even a single component grants strong results: Hari gives wealth and family happiness; Hara gives power and victory; Brahma gives creativity and wisdom.",
        "context": "Explicitly defined in BPHS Ch 36 as the 'Trimurti' combination.",
        "sources": [{"text": "BPHS", "chapter": "36 (Verses 35-36)"}]
    }

    # 2. VIRINCHI YOGA (BPHS Ch 36)
    # Confirming Jup/Sat/5th Lord is authentic BPHS. 12th lord version is incorrect/apocryphal.
    virinchi = {
        "name": "Virinchi Yoga",
        "rule": "Jupiter, Saturn, and 5th Lord in Kendra (1/4/7/10) or Trikona (1/5/9) houses.",
        "description": "Virinchi Yoga is a supreme spiritual yoga defined in BPHS (Chapter 36), named after Lord Brahma (Virinchi). **Formation Logic**: It requires three specific factors to be in strong positions (Kendra or Trikona): (1) Jupiter (Wisdom), (2) Saturn (Discipline/Tradition), and (3) The 5th Lord (Creative Intelligence/Poorvapunya). **Effects**: The native becomes fully absorbed in the knowledge of the Ultimate (Brahma Gnyana); possesses exceptional intelligence; commands respect; has control over senses; lives a long life; and typically becomes a revered teacher or Guru. **Context**: Distinct from the 12th Lord variation found in some lesser texts; this is the authentic Parashari definition for the Creator aspect of the Trinity.",
        "sources": [{"text": "BPHS", "chapter": "36"}]
    }

    # 3. KUSUMA YOGA (BPHS Ch 36)
    # Confirming Fixed Lagna is a strict condition.
    kusuma = {
        "name": "Kusuma Yoga",
        "rule": "Fixed Lagna (Taurus/Leo/Scorpio/Aquarius) AND Venus in Kendra AND Moon in Trikona with Benefic AND Saturn in 10th.",
        "description": "Kusuma Yoga ('Flower') is a specific Nabhasa-related combination defined in BPHS (Chapter 36, Verses 29-30). **Formation Logic**: Requires four simultaneous conditions: (1) The Lagna must be a Fixed Sign (Sthira Rashi). (2) Venus must be in a Kendra. (3) Moon must be in a Trikona (5th/9th) conjunct a Benefic. (4) Saturn must be in the 10th House. **Effects**: The native acts like a king; is the chief of their clan/town; is charitable, wealthy, and enjoys pleasures; and has a spotless reputation (like a fragrant flower). **Context**: The Fixed Lagna condition is essential and often overlooked in simplified definitions.",
        "sources": [{"text": "BPHS", "chapter": "36 (Verses 29-30)"}]
    }

    updates = [harihara, virinchi, kusuma]
    
    for item in updates:
        target = item['name']
        found = False
        for y in data['yogas']:
            if y['name'] == target:
                y['rule'] = item['rule']
                y['description'] = item['description']
                y['sources'] = item['sources'] 
                # Preserve categories/system if they exist
                print(f"CORRECTED: {target} (Aligned with BPHS Ch 36)")
                found = True
                break
        if not found:
             print(f"Warning: {target} not found.")

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    fix_discrepancies()
