import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

yogas = data["yogas"]

# Find potential duplicates
names = {}
for i, y in enumerate(yogas):
    name_lower = y["name"].lower().replace(" yoga", "").replace("yoga", "").strip()
    if name_lower in names:
        print(
            f"DUPLICATE: '{y['name']}' (idx {i}) matches '{names[name_lower][1]}' (idx {names[name_lower][0]})"
        )
    else:
        names[name_lower] = (i, y["name"])

print(f"\nTotal yogas: {len(yogas)}")
print(f"Unique base names: {len(names)}")
