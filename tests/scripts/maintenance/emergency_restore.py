import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

yogas = data["yogas"]

# RESTORE DURUDHARA
durudhara = {
    "name": "Durudhara",
    "category": "Lunar",
    "description": "Durudhara Yoga is one of the three major Chandra Yogas (alongside Sunapha and Anapha). It forms when there are planets (excluding the Sun, Rahu, and Ketu) present in BOTH the 2nd and 12th houses from the Moon. **Formation Logic**: 2nd from Moon + 12th from Moon occupied. The Moon is 'flanked' or protected on both sides. **Effects**: The native enjoys many comforts, wealth, servants, and happiness; is charitable and virtuous; possesses a balanced personality (protection on both sides). **Context**: The flanking planets provide resources (2nd) and expenses/loss management (12th), creating stability.",
    "rule": "Planets (excluding Sun/Nodes) in BOTH 2nd and 12th houses from Moon.",
}

# Check if it already exists (to be safe)
exists = False
for y in yogas:
    if y["name"] == "Durudhara":
        exists = True
if not exists:
    yogas.append(durudhara)
    print("RESTORED: Durudhara")

# REMOVE 'Hara' ONLY IF EXACT MATCH
to_remove = []
for y in yogas:
    if y["name"] == "Hara":
        to_remove.append(y)
        print("FOUND EXACT 'Hara'. Removing as duplicate of Srikantha.")

# If Hara exists, allow Srikantha to have it as alias
if to_remove:
    for y in yogas:
        if y["name"] == "Srikantha Yoga":
            y["aliases"] = list(set(y.get("aliases", []) + ["Hara"]))
            print("Added 'Hara' alias to Srikantha Yoga")

for r in to_remove:
    yogas.remove(r)

# Verify Soola renames
for y in yogas:
    if y["name"] == "Sankhya Shoola Yoga":
        print("VERIFIED: Sankhya Shoola Yoga exists")
    if y["name"] == "Soola Yoga (Arishta)":
        print("VERIFIED: Soola Yoga (Arishta) exists")

data["yogas"] = yogas
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\nFinal count: {len(yogas)}")
