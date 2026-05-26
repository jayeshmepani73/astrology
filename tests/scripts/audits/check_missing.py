import json

with open("tests/data/yogas_merged_comprehensive.json") as f:
    data = json.load(f)

# If dict validation
if isinstance(data, dict):
    # Try finding the list
    if "yogas" in data:
        data = data["yogas"]
    else:
        print("Unknown JSON structure (Dict)")
        exit(1)

all_names = []
for item in data:
    if isinstance(item, dict) and "name" in item:
        all_names.append(item["name"].lower())
    elif isinstance(item, str):
        # Skip or handle if just a string list
        pass

with open("implemented_keywords.txt") as f:
    keywords = [line.strip().lower() for line in f if line.strip()]

missing = []
for name in all_names:
    found = False
    for k in keywords:
        if k in name:
            found = True
            break
    if not found:
        missing.append(name)

print("Possibly Missing Yogas:")
for m in sorted(missing):
    print(m)
