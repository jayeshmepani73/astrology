import json
import sys

OUTPUT_FILE = '/home/shreesoftech/projects/astrology/all_yogas_remediated.json'

def verify():
    with open(OUTPUT_FILE, 'r') as f:
        yogas = json.load(f)

    print(f"Total yogas: {len(yogas)}")
    
    errors = []
    
    has_adhana_fix = False
    has_vallaki_alias = False
    has_cancellation = True
    has_nadi_attr = True
    
    for yoga in yogas:
        name = yoga.get('name', '')
        aliases = yoga.get('aliases', [])
        
        # Check strict panchang
        if yoga.get('system') == 'Panchang':
            errors.append(f"Found strict Panchang entry: {name}")
            
        # Check Adhana fix
        if "Adhana (Poverty Dosha)" in name:
            errors.append(f"Adhana (Poverty Dosha) name still exists: {name}")
        if "Dhana Yoga (Nadi - Adhana)" in name:
            has_adhana_fix = True
            
        # Check Vallaki
        if "Veena" in name and "Lute" in name:
            if "Vallaki" not in aliases:
                errors.append(f"Veena Yoga missing Vallaki alias: {name}")
            else:
                has_vallaki_alias = True
                
        # Check Schema
        if 'cancellation_rules' not in yoga:
            has_cancellation = False
            errors.append(f"Missing cancellation_rules in {name}")
        
        if yoga.get('system') == 'Nadi' and 'nadi_attribution' not in yoga:
            has_nadi_attr = False
            errors.append(f"Missing nadi_attribution in Nadi yoga {name}")
            
    if not has_adhana_fix:
        errors.append("Did not find the expected Adhana fix (renamed to Dhana Yoga).")
    
    if not has_vallaki_alias:
        errors.append("Did not find Veena Yoga or failed to add Vallaki alias.")

    if errors:
        print("Verification FAILED with errors:")
        for e in errors:
            print(f"- {e}")
        sys.exit(1)
    else:
        print("Verification PASSED.")

if __name__ == "__main__":
    verify()
