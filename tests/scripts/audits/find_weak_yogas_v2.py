
import json
import os

def find_weak():
    path = 'tests/data/yogas_merged_comprehensive.json'
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    weak_yogas = []
    print(f"Total Yogas: {len(data['yogas'])}")
    
    for y in data['yogas']:
        reasons = []
        desc = y.get('description', '')
        
        if "Formation Logic" not in desc:
            reasons.append("No 'Formation Logic'")
        if "**Context**" not in desc and "**Context**:" not in desc:
            reasons.append("No Context")
        if len(desc) < 300: # Slightly relaxed check
             reasons.append("Short Desc")
             
        if reasons:
            weak_yogas.append({"name": y['name'], "reasons": reasons})

    out_path = 'tests/docs/weak_yogas_list.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f"Total Weak: {len(weak_yogas)}\n\n")
        for w in weak_yogas:
             f.write(f"{w['name']} | {', '.join(w['reasons'])}\n")
             
    print(f"Found {len(weak_yogas)} weak yogas. Saved to {out_path}")

if __name__ == "__main__":
    find_weak()
