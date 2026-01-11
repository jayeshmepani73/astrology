import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# FIX ALIASES for Srikantha Yoga
for y in data['yogas']:
    if y['name'] == 'Srikantha Yoga':
        # Remove incorrect aliases that are now separate yogas
        bad_aliases = ['Hara', 'Durudhara', 'Hara Yoga']
        current_aliases = y.get('aliases', [])
        
        # Keep only aliases that are NOT in the bad list
        new_aliases = [a for a in current_aliases if a not in bad_aliases]
        
        y['aliases'] = new_aliases
        print(f"cleaned Srikantha aliases: {y['aliases']}")

# Final Validity Check: Ensure no yoga has 'Durudhara' or 'Hara Yoga' as alias
for y in data['yogas']:
    aliases = y.get('aliases', [])
    if 'Durudhara' in aliases:
        print(f"WARNING: {y['name']} still has 'Durudhara' as alias!")
        y['aliases'].remove('Durudhara')
    if 'Hara Yoga' in aliases:
        print(f"WARNING: {y['name']} still has 'Hara Yoga' as alias!")
        y['aliases'].remove('Hara Yoga')

with open('tests/data/yogas_merged_comprehensive.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
