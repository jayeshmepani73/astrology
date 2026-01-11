
import json

def finalize():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    yogas = data['yogas']
    changed = False
    
    # RENAME 'Hara' -> 'Hara Yoga'
    hara = next((y for y in yogas if y['name'] == 'Hara'), None)
    if hara:
        print("Renaming 'Hara' -> 'Hara Yoga'")
        hara['name'] = 'Hara Yoga'
        changed = True
        
    # Verify Shoola / Soola
    shoola_n = next((y for y in yogas if y['name'] == 'Shoola Yoga (Nabhasa)'), None)
    shoola_a = next((y for y in yogas if y['name'] == 'Shoola Yoga (Arishta)'), None)
    print(f"Shoola (Nabhasa) Present: {shoola_n is not None}")
    print(f"Shoola (Arishta) Present: {shoola_a is not None}")
    
    # Verify Virinchi
    virinchi = next((y for y in yogas if 'Virinchi' in y['name']), None)
    if virinchi:
        print(f"Virinchi Rule: {virinchi['rule']}")

    # Save if changed
    if changed:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            print("Saved changes.")
    
    print(f"Total Yogas: {len(yogas)}")

if __name__ == "__main__":
    finalize()
