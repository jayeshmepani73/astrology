import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=== Garga Hora Yogas ===")
for i, y in enumerate(data['yogas']):
    if 'garga' in y.get('system','').lower() or 'garga' in y['name'].lower():
        print(f"{i}: {y['name']}")

print("\n=== Short Descriptions (Potential Candidates) ===")
for i, y in enumerate(data['yogas']):
    desc = y.get('description','')
    # Filter out ones already enriched (checking length > 300 as a proxy)
    if len(desc) < 300:
        print(f"{i}: {y['name']} ({len(desc)} chars)")
