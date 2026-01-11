
import json

def merge_context_into_desc():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    count = 0
    for y in data['yogas']:
        ctx = y.get('context')
        desc = y.get('description', '')
        
        if ctx and "**Context**" not in desc:
            # Merge it
            # Strip trailing context if it was merely appended without header
            
            y['description'] = f"{desc} **Context**: {ctx}"
            # Remove separate key to clean up
            del y['context']
            count += 1
            
    print(f"Merged 'context' key into 'description' for {count} yogas.")

    if count > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    merge_context_into_desc()
