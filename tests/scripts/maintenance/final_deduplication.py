import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

yogas = data["yogas"]

# 1. RESTORE HARA (Distinct from Srikantha)
hara_yoga = {
    "name": "Hara Yoga",
    "category": "Named",
    "system": "Parashara",
    "description": "Hara Yoga is one of the Hari-Hara-Brahma yogas, related to Lord Shiva (Hara). **Formation Logic**: Benefic planets occupying the 4th, 8th, and 9th houses from the 7th Lord. **Effects**: The person is happy, learned, wealthy, and blessed with good children. **Context**: 7th house relates to Shiva (Hara). Benefics in 4/8/9 from it strengthen its auspiciousness.",
    "rule": "Benefic planets in 4th, 8th, and 9th houses from the 7th Lord.",
}

# Check if exists
exists = False
for y in yogas:
    if y["name"] == "Hara Yoga":
        exists = True
        # Ensure definition is correct
        y["rule"] = hara_yoga["rule"]
        y["description"] = hara_yoga["description"]
        print("Updated Hara Yoga definition.")

if not exists:
    yogas.append(hara_yoga)
    print("Restore: Hara Yoga")

# 2. KHADGA vs KHADAGA (Typo fix)
# Find Khadga
khadga_main = None
khadaga_typo = None

for y in yogas:
    if y["name"] == "Khadga Yoga":
        khadga_main = y
    if y["name"] == "Khadaga Yoga":
        khadaga_typo = y

if khadaga_typo:
    print("Found Khadaga Yoga (Typo).")
    if khadga_main:
        print("Merging into Khadga Yoga.")
        # Merge aliases if any
        if "aliases" in khadaga_typo:
            khadga_main["aliases"] = list(
                set(khadga_main.get("aliases", []) + khadaga_typo["aliases"])
            )
        yogas.remove(khadaga_typo)
    else:
        print("Renaming to Khadga Yoga.")
        khadaga_typo["name"] = "Khadga Yoga"

# 3. VERIFY KAHALA vs KHALA
# Kahala: 4th/9th lords mutual kendra.
# Khala: 3rd lord exchange.
found_kahala = False
found_khala = False
for y in yogas:
    if y["name"] == "Kahala Yoga":
        found_kahala = True
        # Verify rule
        if "4th" in y["rule"] and "9th" in y["rule"]:
            print("Verified: Kahala Yoga (4th/9th Lords).")
        else:
            print(f"Warning: Kahala Yoga rule mismatch? {y['rule']}")
            y["rule"] = (
                "Lords of 4th and 9th houses in Mutual Kendras; Lord of Lagna strong."
            )

    if y["name"] == "Khala Yoga":
        found_khala = True
        if "3rd" in y["rule"]:
            print("Verified: Khala Yoga (3rd Lord Exchange).")
        else:
            print(f"Warning: Khala Yoga rule mismatch? {y['rule']}")
            y["rule"] = (
                "Lord of 3rd House sets in Mutual Exchange with Lords of 1st, 2nd, 4th, 5th, 7th, 9th, 10th, or 11th."
            )

# 4. REVIEW AMALA / KAMALA (Distinct)
# Just strict check rules
for y in yogas:
    if y["name"] == "Amala Yoga":
        y["rule"] = (
            "Benefic planet (Jupiter/Venus/Mercury) in 10th House from Lagna or Moon."
        )
    if y["name"] == "Kamala Yoga":
        y["rule"] = (
            "All 7 planets distributed in the 4 Kendra houses (1, 4, 7, 10). (Nabhasa)."
        )

# Save
data["yogas"] = yogas
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\nFinal Deduplication Complete. Total Yogas: {len(yogas)}")
