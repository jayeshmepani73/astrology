import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# Convert list indices to line-based estimates
targets = {
    "nauka": 59,
    "koota": 47,
    "hala": 34,
    "samudra": 68,
    "sara": 70,
    "shakti": 74,
    "yupa": 93,
}
for _name, idx in targets.items():
    y = data["yogas"][idx]
    print(f"=== {y['name']} (idx {idx}) ===")
    print(f"Desc: {y.get('description', '')[:100]}...")
    print(f"Rule: {y.get('rule', '')[:80]}...")
    print()
