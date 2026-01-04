import json
import os

def load_yogas(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_yogas(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def clean_source_files(yogas):
    for yoga in yogas:
        if 'source_files' in yoga:
            del yoga['source_files']
    return yogas

def identify_weak_points(yogas):
    weak = []
    for i, yoga in enumerate(yogas):
        desc = yoga.get('description', '')
        rule = yoga.get('rule', '')
        name = yoga.get('name', '')
        
        is_weak = False
        reason = []
        
        if len(desc) < 100 or "specific results not detailed" in desc.lower() or "archetypal" in desc.lower():
            is_weak = True
            reason.append("Weak Description")
            
        if len(rule) < 50 or "archetypal" in rule.lower() or "not easily accessible" in rule.lower():
            is_weak = True
            reason.append("Weak Rule")
            
        if is_weak:
            weak.append({
                "index": i,
                "name": name,
                "category": yoga.get('category', 'Unknown'),
                "reasons": reason
            })
            
    return weak

def main():
    root = "e:\\project\\astrology\\vedic_astrology"
    json_path = os.path.join(root, "all_yogas_consolidated.json")
    
    yogas = load_yogas(json_path)
    print(f"Loaded {len(yogas)} yogas.")
    
    # 1. Clean sources
    yogas = clean_source_files(yogas)
    print("Removed source_files field.")
    
    # 2. Identify weak points
    weak_entries = identify_weak_points(yogas)
    print(f"Identified {len(weak_entries)} entries needing enrichment.")
    
    # Save cleaned version
    save_yogas(json_path, yogas)
    print("Saved cleaned JSON.")
    
    # Export weak list for review
    weak_path = os.path.join(root, "weak_yogas_report.json")
    with open(weak_path, 'w', encoding='utf-8') as f:
        json.dump(weak_entries, f, indent=2)
    print(f"Weak entries report saved to {weak_path}")

if __name__ == "__main__":
    main()
