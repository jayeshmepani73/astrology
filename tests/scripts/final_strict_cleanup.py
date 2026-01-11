
import json

def final_strict_cleanup():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # STRICT DELETE LIST (Exact or Substring match for safety)
    delete_patterns = [
        "Chatussagara", 
        "Damini", 
        "Rajalakshana", 
        "Vanchana Chora Bheethi", 
        "Manipravala"
    ]
    
    clean_yogas = []
    deleted_names = []
    
    for y in data['yogas']:
        name = y['name']
        aliases = y.get('aliases', [])
        
        # Check for deletion by Name
        should_delete = False
        for pattern in delete_patterns:
            if pattern in name: # "Chatussagara", "Chatussagara (Kamal Yoga)", "Vanchana..."
                should_delete = True
                deleted_names.append(name)
                break
        
        if should_delete:
            continue
            
        # Clean Aliases (Remove Chatussagara from Kamala etc)
        new_aliases = []
        for a in aliases:
            is_bad = False
            for pattern in delete_patterns:
                if pattern in a:
                    is_bad = True
                    break
            if not is_bad:
                new_aliases.append(a)
        y['aliases'] = new_aliases

        # UPDATE SARADA YOGA
        if "Sarada" in name:
            y['sources'] = [{"text": "Shuka Nadi", "chapter": "Classical Tradition"}]
            y['description'] += " Verified in Shuka (Shukadeva) Nadi tradition."
            print(f"UPDATED: {name} -> Source: Shuka Nadi")

        clean_yogas.append(y)

    data['yogas'] = clean_yogas
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"Total Deleted: {len(deleted_names)}")
    print(f"Deleted Items: {deleted_names}")
    print(f"Remaining Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    final_strict_cleanup()
