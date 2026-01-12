import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# duplicates to remove (merged into 'X Yoga' version)
to_remove = ['Chamara', 'Dhenu']
yogas = data['yogas']

final_yogas = []
removed_count = 0

for y in yogas:
    if y['name'] in to_remove:
        print(f"Removing duplicate: {y['name']}")
        removed_count += 1
        continue
    final_yogas.append(y)

data['yogas'] = final_yogas

with open('tests/data/yogas_merged_comprehensive.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Cleaned {removed_count} duplicates. Final count: {len(final_yogas)}")
