import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# Find Akriti yogas
print("=== Akriti Yogas ===")
for i, y in enumerate(data["yogas"]):
    cat = y.get("category", "")
    if "akriti" in cat.lower():
        print(f"{i}: {y['name']} - {cat}")

print("\n=== Nabhasa (other) ===")
for i, y in enumerate(data["yogas"]):
    cat = y.get("category", "")
    if (
        "nabhasa" in cat.lower()
        and "akriti" not in cat.lower()
        and "sankhya" not in cat.lower()
    ):
        print(f"{i}: {y['name']} - {cat}")
