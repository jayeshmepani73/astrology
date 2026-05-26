import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

yogas = data["yogas"]

# Indices to remove (duplicates - keep the enriched versions)
# Keep: Kedara Yoga (30), Pasha Yoga (31), Yuga Yoga (28), Srinatha (80)
# Remove: Kedara (42), Pasha (64), Srinatha Yoga (81), Yuga (96)
remove_indices = set()

names_seen = {}
for i, y in enumerate(yogas):
    name_lower = y["name"].lower().replace(" yoga", "").replace("yoga", "").strip()
    if name_lower in names_seen:
        # Check which one has longer description (keep the enriched one)
        existing_idx = names_seen[name_lower][0]
        existing_desc_len = len(yogas[existing_idx].get("description", ""))
        current_desc_len = len(y.get("description", ""))

        if current_desc_len > existing_desc_len:
            # Current is better, remove existing
            remove_indices.add(existing_idx)
            names_seen[name_lower] = (i, y["name"])
            print(
                f"Keep '{y['name']}' (idx {i}, desc len {current_desc_len}), remove '{yogas[existing_idx]['name']}' (idx {existing_idx}, desc len {existing_desc_len})"
            )
        else:
            # Existing is better, remove current
            remove_indices.add(i)
            print(
                f"Keep '{yogas[existing_idx]['name']}' (idx {existing_idx}, desc len {existing_desc_len}), remove '{y['name']}' (idx {i}, desc len {current_desc_len})"
            )
    else:
        names_seen[name_lower] = (i, y["name"])

# Remove duplicates (reverse order to maintain indices)
print(f"\nRemoving indices: {sorted(remove_indices, reverse=True)}")
for idx in sorted(remove_indices, reverse=True):
    print(f"Removing: {yogas[idx]['name']}")
    del yogas[idx]

print(f"\nFinal count: {len(yogas)} yogas")

# Save
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("Saved!")
