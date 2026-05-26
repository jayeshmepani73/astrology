import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

targets = ["nauka", "koota", "hala", "samudra", "sara", "shakti", "yupa"]
for i, y in enumerate(data["yogas"]):
    if y["name"].lower() in targets:
        print(f"{i}: {y['name']}")
