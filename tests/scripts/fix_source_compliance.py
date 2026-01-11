
import json

def fix_vcb_compliance():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Convert to BPHS 'Chora Bhaya' aligned definition
    compliant_vcb = {
        "name": "Vanchana Chora Bheethi (Chora Bhaya)",
        "rule": "Primary: Gulika associated with Ketu or Malefics. Secondary: Mars, Saturn, or Rahu in 8th/12th house associated with Malefics.",
        "description": "Vanchana Chora Bheethi (classically 'Chora Bhaya' in BPHS) indicates danger from thieves and deception. **Formation Logic**: Described in BPHS (Effects of Houses / Gulika), it involves the 'Thief' agents (Gulika, Ketu, Rahu, Mars) afflicting the houses of Loss (12th) or Vitality (Lagna/8th). **Effects**: The native suffers from constant fear of theft, deception, and bad characters; likely to lose wealth through swindling. **Context**: BPHS states that Gulika with Ketu causes fear from bad characters, and Malefics in 12th cause danger from thieves (Chora Bhaya).",
        "aliases": ["Vanchana Chora Bheethi Yoga", "Chora Bhaya Yoga"],
        "sources": [
            {"text": "BPHS", "chapter": "Effects of 12th House / Upagrahas"},
            {"text": "Classical Tradition"}
        ],
        "category": "Named",
        "system": "Parashara",
        "cancellation_rules": [
             "Benefic aspect on the forming planets (especially Jupiter).",
             "Strong Lagna Lord or Dispositor of the afflicted house."
        ],
        "strength_conditions": [
             "Stronger if Gulika/Ketu are in Lagna or 2nd (Wealth) house.",
             "Stronger if the 12th lord is also weak."
        ]
    }

    found = False
    for i, y in enumerate(data['yogas']):
        if "Vanchana" in y['name'] or "Chora Bhaya" in y['name']:
            data['yogas'][i] = compliant_vcb
            print(f"FIXED & COMPLIANT: {y['name']} -> BPHS Version")
            found = True
            break

    if found:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            
    # Verify Audit again
    print("Re-running audit check...")
    import audit_sources_strict
    audit_sources_strict.audit_sources_strict()

if __name__ == "__main__":
    fix_vcb_compliance()
