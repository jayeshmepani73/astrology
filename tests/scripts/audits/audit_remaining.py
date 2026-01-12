import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total Yogas: {len(data['yogas'])}")
print("\n=== Remaining Candidates (Description < 450 chars) ===")
count = 0
for i, y in enumerate(data['yogas']):
    desc = y.get('description','')
    # 450 chars is a good threshold; my enriched ones are usually 500-1000+
    if len(desc) < 450:
        print(f"{i}: {y['name']} ({len(desc)} chars)")
        count += 1
print(f"\nTotal Candidates: {count}")
