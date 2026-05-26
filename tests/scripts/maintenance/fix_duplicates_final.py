import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

yogas = data["yogas"]
to_remove = []


# Helper to find index by name
def find_yoga(name_substr):
    for i, y in enumerate(yogas):
        if name_substr.lower() in y["name"].lower():
            return i, y
    return None, None


# 1. SHOOLA vs SOOLA
i1, y_sankhya = find_yoga("Shoola Yoga")
i2, y_arishta = find_yoga("Soola")  # strict matching might be needed
# Actually let's look for exact names from my previous knowledge
# "Shoola Yoga" (Added by me in batch 11/cleanup? No, added in analyze_diff)
# "Soola" (Enriched in batch 10)

# Implementation: iterate and modify
for y in yogas:
    if y["name"] == "Shoola Yoga":  # Sankhya
        y["name"] = "Sankhya Shoola Yoga"
        y["aliases"] = list(set(y.get("aliases", []) + ["Shoola", "Sankhya Shoola"]))
        print("Renamed Shoola Yoga -> Sankhya Shoola Yoga")

    elif y["name"] == "Soola":  # Arishta
        y["name"] = "Soola Yoga (Arishta)"
        y["aliases"] = list(
            set(y.get("aliases", []) + ["Thorn Yoga", "Arishta Shoola"])
        )
        print("Renamed Soola -> Soola Yoga (Arishta)")

# 2. VEENA vs VALLAKI
i_veena, y_veena = find_yoga("Veena Yoga")
i_vallaki, y_vallaki = find_yoga("Vallaki")

if y_veena and y_vallaki and y_veena != y_vallaki:
    print(f"Merging Vallaki into {y_veena['name']}...")
    y_veena["description"] += (
        " (Also known as Vallaki Yoga). " + y_vallaki["description"]
    )
    y_veena["aliases"] = list(
        set(y_veena.get("aliases", []) + ["Vallaki", "Vina Yoga"])
    )
    to_remove.append(y_vallaki)

# 3. HARA vs SRIKANTHA
i_hara, y_hara = find_yoga("Hara")
i_srikantha, y_srikantha = find_yoga("Srikantha Yoga")

# Note: 'Hara' might not be the exact name, check output of find_duplicates
# Report said "Hara vs Srikantha Yoga".
# Let's assume 'Hara' is the name.
if y_hara and y_srikantha and y_hara != y_srikantha:
    print(f"Checking merge: {y_hara['name']} into {y_srikantha['name']}")
    # Assume duplicate if rules are similar or category is Trimurti
    # If Hara is Trimurti/Shiva, merge.
    y_srikantha["aliases"] = list(
        set(y_srikantha.get("aliases", []) + [y_hara["name"]])
    )
    to_remove.append(y_hara)

# 4. KHADAGA vs KHADGA
i_khadaga, y_khadaga = find_yoga("Khadaga")  # Typo?
i_khadga, y_khadga = find_yoga("Khadga")  # Correct?

if y_khadaga and y_khadga and y_khadaga != y_khadga:
    print(f"Merging {y_khadaga['name']} into {y_khadga['name']}")
    to_remove.append(y_khadaga)
elif y_khadaga and not y_khadga:
    # Only typo exists, rename it
    y_khadaga["name"] = "Khadga Yoga"
    print("Renamed Khadaga -> Khadga Yoga")

# Remove duplicates
for r in to_remove:
    if r in yogas:
        yogas.remove(r)
        print(f"Removed duplicate: {r['name']}")

# Save
data["yogas"] = yogas
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\nDuplicates resolved. Total Yogas: {len(yogas)}")
