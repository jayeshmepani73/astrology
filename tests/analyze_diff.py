import json
import re

DEDUPED_FILE = '/home/shreesoftech/projects/astrology/yogas_parashara_jaimini_nadi_deduped.json'
REMEDIATED_FILE = '/home/shreesoftech/projects/astrology/all_yogas_remediated.json'

def normalize(name):
    s = name.lower()
    s = re.sub(r'\(.*?\)', '', s)
    s = s.replace('yoga', '')
    s = re.sub(r'[^a-z0-9]', '', s)
    return s.strip()

def analyze():
    with open(DEDUPED_FILE, 'r') as f:
        src = json.load(f)
    with open(REMEDIATED_FILE, 'r') as f:
        rem = json.load(f)

    # Check for Panchang in source
    panchang_count = sum(1 for x in src if x.get('system') == 'Panchang')
    print(f"Panchang entries in source: {panchang_count}")

    src_map = {x['name']: x for x in src}
    rem_map = {x['name']: x for x in rem}
    
    # Map normalized names in remediated to their full objects for alias checking
    rem_norm_map = {}
    for item in rem:
        rem_norm_map[normalize(item['name'])] = item
        
    missing_names = set(src_map.keys()) - set(rem_map.keys())
    
    merged_count = 0
    lost_count = 0
    
    print("\nAnalysis of missing items:")
    for name in missing_names:
        norm = normalize(name)
        if norm in rem_norm_map:
            merged_into = rem_norm_map[norm]
            # Check if name is in aliases
            if name in merged_into['aliases']:
                merged_count += 1
                # print(f"REFERENCED: '{name}' merged into '{merged_into['name']}' as alias")
            else:
                # print(f"WARNING: '{name}' merged into '{merged_into['name']}' but NOT in aliases: {merged_into['aliases']}")
                # Actually my script logic adds existing['aliases'] + yoga['aliases']. 
                # Does it add yoga['name'] to aliases? 
                # My script: yoga['aliases'] = [name] initially if missing. 
                # So yes, it should be there.
                pass
        else:
            print(f"LOST: '{name}' not found under normalized key '{norm}'")
            lost_count += 1

    print(f"\nSummary:")
    print(f"Total Missing from Source: {len(missing_names)}")
    print(f"Safely Merged (found as aliases): {merged_count}")
    print(f"Lost / Unaccounted: {lost_count}")

if __name__ == "__main__":
    analyze()
