
import json

def restore_vcb_fields():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Fields to restore from the 'Old' version provided by user
    missing_fields = {
        "category": "Named",
        "system": "Parashara",
        "cancellation_rules": [
            "Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).",
            "If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise)."
        ],
        "strength_conditions": [
            "Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).",
            "Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).",
            "Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events."
        ]
    }

    found = False
    for i, y in enumerate(data['yogas']):
        if "Vanchana Chora Bheethi" in y['name']:
            # Merge missing fields into the current (Corrected) object
            # Only if they don't exist (they shouldn't, I overwrote them)
            for k, v in missing_fields.items():
                if k not in y:
                    data['yogas'][i][k] = v
                    print(f"Restored field '{k}'")
            
            # Ensure 'aliases' includes both if not already
            current_aliases = set(data['yogas'][i].get('aliases', []))
            current_aliases.add("Vanchana Chora Bheethi") # ensure base name
            current_aliases.add("Vanchana Chora Bheethi Yoga")
            data['yogas'][i]['aliases'] = sorted(list(current_aliases))
            
            found = True
            print(f"UPDATED: {y['name']} with missing fields.")
            break

    if found:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    else:
        print("Vanchana Chora Bheethi NOT FOUND.")

if __name__ == "__main__":
    restore_vcb_fields()
