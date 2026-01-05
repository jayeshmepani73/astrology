import json
import re

INPUT_FILE = '/home/shreesoftech/projects/astrology/yogas_parashara_jaimini_nadi_deduped.json'
OUTPUT_FILE = '/home/shreesoftech/projects/astrology/all_yogas_remediated.json'

def normalize_name(name):
    """Normalize yoga name for comparison."""
    # Remove "Yoga", parenthetical parts, special chars, lower case
    s = name.lower()
    s = re.sub(r'\(.*?\)', '', s)
    s = s.replace('yoga', '')
    s = re.sub(r'[^a-z0-9]', '', s)
    return s.strip()

def process_yogas():
    with open(INPUT_FILE, 'r') as f:
        yogas = json.load(f)

    cleaned_yogas = []
    
    # Track names to ensure uniqueness just in case
    seen_normalized = {}

    for yoga in yogas:
        system = yoga.get('system', '').strip()
        name = yoga.get('name', '').strip()
        
        # 1. Filter out Panchang / Vimshottari
        # Keep mixed systems if they contain Parashara/Jaimini/Nadi, but pure Panchang should go.
        # However, user file is supposedly "Parashara/Jaimini/Nadi-ish".
        # Let's be strict: if it is explicitly JUST "Panchang" or "Vimshottari", skip.
        if system.lower() in ['panchang', 'vimshottari']:
            continue
            
        # 2. Schema Enhancements
        # Ensure aliases
        if 'aliases' not in yoga:
            yoga['aliases'] = [name]
        
        # Ensure sources
        if 'sources' not in yoga:
            # Create a default source object based on system
            yoga['sources'] = [{
                "system": system,
                "text": "Unspecified",
                "chapter": None
            }]
            
        # Ensure nadi_attribution
        if system.lower() == 'nadi':
            # Check description for Sage mentions
            desc = yoga.get('description', '')
            sage = "Unspecified"
            tradition = "Nadi"
            
            if "Bhrigu" in desc or "Bhrigu" in name:
                sage = "Bhrigu"
            elif "Agastya" in desc:
                sage = "Agastya"
            elif "Vashishta" in desc:
                sage = "Vashishta"
                
            yoga['nadi_attribution'] = {
                "sage": sage,
                "tradition": tradition
            }
        else:
            yoga['nadi_attribution'] = None

        # Ensure other new fields
        if 'cancellation_rules' not in yoga:
            yoga['cancellation_rules'] = []
        if 'strength_conditions' not in yoga:
            yoga['strength_conditions'] = []

        # 3. Fix Specific Data Errors
        
        # A) Adhana (Poverty Dosha) -> Maha Dhana Yoga
        if "Adhana (Poverty Dosha)" in name:
            # Double check if it looks like the wealth one
            if "Maha Dhana Yoga" in yoga.get('description', ''):
                yoga['name'] = "Dhana Yoga (Nadi - Adhana)"
                if "Adhana (Poverty Dosha)" in yoga['aliases']:
                    yoga['aliases'].remove("Adhana (Poverty Dosha)")
                yoga['aliases'].append("Maha Dhana Yoga Nadi")
                yoga['category'] = "Dhana" # Fix category from Dosha to Dhana if needed
                yoga['description'] = yoga['description'].replace("Poverty Dosha", "Wealth Yoga") 
        
        # B) Veena Yoga -> Fix Vallaki conflict
        if "Veena" in name and "Lute" in name:
            # Remove the incorrect note
            if "description" in yoga:
                yoga['description'] = yoga['description'].replace("**Note**: Distinct from Vallaki.", "").strip()
            # Add Vallaki alias
            if "Vallaki" not in yoga['aliases']:
                yoga['aliases'].append("Vallaki")
            if "Vallaki Yoga" not in yoga['aliases']:
                yoga['aliases'].append("Vallaki Yoga")

        # C) Missing Daama/Dama
        if "Damini" in name:
             if "Daama" not in yoga['aliases']:
                 yoga['aliases'].append("Daama")
             if "Dama" not in yoga['aliases']:
                 yoga['aliases'].append("Dama")

        # Deduplication Check
        norm = normalize_name(yoga['name'])
        if norm in seen_normalized:
            # Determine which one to keep or merge?
            # For now, since input is supposedly deduped, we might not hit this much.
            # But if we do, we should just consolidate aliases.
            existing_idx = seen_normalized[norm]
            existing = cleaned_yogas[existing_idx]
            
            # Merge aliases
            existing['aliases'] = list(set(existing['aliases'] + yoga['aliases']))
            # Logic could be more complex, but let's assume first entry is fine for now
            continue
        
        seen_normalized[norm] = len(cleaned_yogas)
        cleaned_yogas.append(yoga)

    # Write output
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(cleaned_yogas, f, indent=2)

    print(f"Processed {len(yogas)} entries.")
    print(f"Wrote {len(cleaned_yogas)} entries to {OUTPUT_FILE}.")

if __name__ == "__main__":
    process_yogas()
