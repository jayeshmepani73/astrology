import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Fix Name Mismatches
updates = {
    'Chakra': {
        'rule': "All 7 distinct planets occupy 6 alternating houses starting from Lagna (1, 3, 5, 7, 9, 11). (Sankhya Yoga by Odds)."
    },
    'Samudra': {
        'rule': "All 7 distinct planets occupy 6 alternating houses starting from 2nd (2, 4, 6, 8, 10, 12). (Sankhya Yoga by Evens)."
    }
}

count = 0
for name, new_data in updates.items():
    for y in data['yogas']:
        if y['name'] == name:
            y['rule'] = new_data['rule']
            print(f"FIXED: {y['name']}")
            count += 1
            break

with open('tests/data/yogas_merged_comprehensive.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Verification Phase
print("\n=== FINAL VERIFICATION ===")
for y in data['yogas']:
    # Check Garga Dhana Yoga
    if "Saturn/Mars/Moon/Sun" in y['name']:
        print(f"VERIFIED GARGA: {y['name']}")
        print(f"RULE: {y['rule']}")
    
    # Check Chakra
    if y['name'] == 'Chakra':
        print(f"VERIFIED CHAKRA RULE: {y['rule']}")
