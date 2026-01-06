import csv
import json
import re
import os

def normalize_text(text):
    if not text:
        return ""
    # Remove markdown bold/italic
    text = re.sub(r'\*\*', '', text)
    text = re.sub(r'\*', '', text)
    return text.strip()

def normalize_name(name):
    # Lowercase, remove special chars for comparison
    clean = normalize_text(name).lower()
    clean = re.sub(r'[^a-z0-9]', '', clean)
    return clean

def parse_csv(filepath):
    yogas = []
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Keys might vary slightly, so mapped by index or standard names if possible
            # Grok keys: Category,System,Yoga/dosha Name,Classical Description/Effects,Formation Basis rule (precise text)
            # We map to standard keys
            yoga = {
                "name": normalize_text(row.get("Yoga/dosha Name", "")),
                "category": normalize_text(row.get("Category", "")),
                "system": normalize_text(row.get("System", "")),
                "description": normalize_text(row.get("Classical Description/Effects", "")),
                "rule": normalize_text(row.get("Formation Basis rule (precise text)", "")),
                "source_file": "grok"
            }
            yogas.append(yoga)
    return yogas

def parse_markdown(filepath, source_name):
    yogas = []
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Simple markdown table parser
    # Assumes rows start with |
    headers = []
    for line in lines:
        if not line.strip().startswith('|'):
            continue
        if '---' in line:
            continue
            
        cells = [c.strip() for c in line.strip().split('|') if c.strip()]
        
        # Detect header row
        if not headers and ('Category' in cells[0] or 'System' in cells[1]):
             # Map headers to indices? No, just assume standard order if consistent
             # Gemini: Category | System | Yoga Name | Classical Description | Formation
             # ChatGPT: Category | System | Yoga / Dosha Name | Classical | Formation
             # DeepSeek: Category | System | Yoga/Dosha Name | Classical | Formation
             # Order seems consistent: Cat, Sys, Name, Desc, Rule
             headers = cells
             continue

        if len(cells) >= 5:
            yoga = {
                "category": normalize_text(cells[0]),
                "system": normalize_text(cells[1]),
                "name": normalize_text(cells[2]),
                "description": normalize_text(cells[3]),
                "rule": normalize_text(cells[4]),
                "source_file": source_name
            }
            yogas.append(yoga)
            
    return yogas

def merge_lists(all_yogas):
    merged = {}
    
    for y in all_yogas:
        if not y['name']:
            continue
            
        key = normalize_name(y['name'])
        
        # Handle "Unnamed" or generic yogas? 
        # e.g. "Unnamed Raja Yoga" -> Keep them, maybe append system to key
        if "jumname" in key or "unnamed" in key:
            key = key + "_" + normalize_name(y['rule'])[:20]
            
        if key in merged:
            # Merge logic: prefer longer/more detailed Text
            existing = merged[key]
            
            # Update description if new one is longer
            if len(y['description']) > len(existing['description']):
                existing['description'] = y['description']
                
            # Update rule if new one is longer
            if len(y['rule']) > len(existing['rule']):
                existing['rule'] = y['rule']
                
            # Append source
            if y['source_file'] not in existing['source_files']:
                existing['source_files'].append(y['source_file'])
                
        else:
            y['source_files'] = [y['source_file']]
            del y['source_file']
            merged[key] = y
            
    return list(merged.values())

def main():
    root = "e:\\project\\astrology\\vedic_astrology"
    files = {
        "grok": os.path.join(root, "list-by-grok.csv"),
        "gemini": os.path.join(root, "list-by-gemini.md"),
        "chatgpt": os.path.join(root, "list-by-chatgpt.md"),
        "deepseek": os.path.join(root, "list-by-deepseek.md")
    }
    
    all_entries = []
    
    # Grok
    try:
        all_entries.extend(parse_csv(files['grok']))
    except Exception as e:
        print(f"Error parsing grok: {e}")
        
    # MDs
    for name in ['gemini', 'chatgpt', 'deepseek']:
        try:
            all_entries.extend(parse_markdown(files[name], name))
        except Exception as e:
             print(f"Error parsing {name}: {e}")
             
    print(f"Total entries parsed: {len(all_entries)}")
    
    merged = merge_lists(all_entries)
    print(f"Total merged entries: {len(merged)}")
    
    out_path = os.path.join(root, "all_yogas_consolidated.json")
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(merged, f, indent=2, ensure_ascii=False)
        
if __name__ == "__main__":
    main()
