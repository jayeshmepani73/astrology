
import json

def remediate_deduplicate_phase16():
    filepath = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    
    with open(filepath, 'r') as f:
        data = json.load(f)
        
    # Logic: Group by Name. If multiple, keep one with longest description.
    # Also standardize name to avoid "Vesi" vs "Vesi Yoga" if possible.
    # But names are already mostly standardized.
    
    unique_map = {}
    
    for yoga in data['yogas']:
        name = yoga['name'].strip()
        desc = yoga.get('description', '')
        
        if name not in unique_map:
            unique_map[name] = yoga
        else:
            # Conflict. Compare description length.
            existing = unique_map[name]
            if len(desc) > len(existing.get('description', '')):
                # Replace with richer one
                print(f"Replacing shorter '{name}' with longer version ({len(desc)} chars).")
                unique_map[name] = yoga
            else:
                print(f"Skipping shorter duplicate for '{name}'.")
                
    data['yogas'] = list(unique_map.values())

    # Resort
    system_order = {
        "Parashara": 1,
        "Jaimini": 2,
        "Nadi": 3,
        "Garga Hora": 4
    }
    def sort_key(yoga):
        sys_name = yoga.get('system', 'Unknown')
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get('name', '')
        return (sys_rank, sys_name, name)

    data['yogas'].sort(key=sort_key)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\nPhase 16: Deduplication Complete.")
    print(f"Total Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    remediate_deduplicate_phase16()
