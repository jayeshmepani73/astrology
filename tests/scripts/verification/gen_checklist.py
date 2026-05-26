import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

yogas = data["yogas"]

# Group by category
categories = {}
for y in yogas:
    cat = y.get("category", "Uncategorized")
    if cat not in categories:
        categories[cat] = []
    categories[cat].append(y["name"])

# Output MD checklist
print("# Yoga Enrichment Checklist (143 Yogas)")
print()
print("## Progress Summary")
print("- Total: 143 yogas")
print("- Enriched: 7 (Batch 1: Sankhya)")
print("- Remaining: 136")
print()

# Enriched list
enriched = [
    "Damini Yoga",
    "Gola",
    "Yuga Yoga",
    "Shoola Yoga",
    "Kedara Yoga",
    "Pasha Yoga",
    "Veena Yoga",
]

for cat, names in sorted(categories.items()):
    print(f"## {cat} ({len(names)})")
    for n in sorted(names):
        status = "[x]" if n in enriched else "[ ]"
        print(f"- {status} {n}")
    print()
