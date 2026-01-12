import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total Yogas: {len(data['yogas'])}")
print("\n=== Remaining Candidates (Short Descriptions < 350 chars) ===")
count = 0
for i, y in enumerate(data['yogas']):
    desc = y.get('description','')
    if len(desc) < 350:
        print(f"{i}: {y['name']} ({len(desc)} chars)")
        count += 1
print(f"\nTotal Candidates: {count}")
