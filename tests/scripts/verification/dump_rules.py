
import json

path = "tests/data/yogas_merged_comprehensive.json"
with open(path, 'r') as f:
    data = json.load(f)["yogas"]

print(f"{'Name':<30} | {'Category':<20} | Rule")
print("-" * 100)
for y in data:
    name = y.get("name", "Unknown")
    cat = y.get("category", "Unknown")
    rule = y.get("rule", "No Rule")
    print(f"{name:<30} | {cat:<20} | {rule}")
