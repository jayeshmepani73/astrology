
import json

def sanity():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    yogas = data['yogas']
    names = [y['name'] for y in yogas]
    if len(names) != len(set(names)):
        print("DUPLICATE NAMES FOUND!")
        seen = set()
        dups = [x for x in names if x in seen or seen.add(x)]
        print(dups)
    else:
        print("No duplicate names.")
        
    for y in yogas:
        if not y.get('rule') or len(y['rule']) < 5:
            print(f"WEAK RULE: {y['name']}")
        if not y.get('description') or len(y['description']) < 20:
            print(f"WEAK DESC: {y['name']}")
            
    print(f"Checked {len(yogas)} yogas.")

if __name__ == "__main__":
    sanity()
