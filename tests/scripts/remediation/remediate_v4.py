from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def remediate_v4(input_file, output_file):
    print(f"Loading {input_file}...")
    with open(input_file, encoding="utf-8") as f:
        yogas = json.load(f)

    print(f"Initial count: {len(yogas)}")

    # Nitya Yoga List for Identification
    nitya_names = [
        "Vishkumbha",
        "Priti",
        "Ayushman",
        "Saubhagya",
        "Sobhana",
        "Atiganda",
        "Sukarma",
        "Dhriti",
        "Shula",
        "Ganda",
        "Vriddhi",
        "Dhruva",
        "Vyaghata",
        "Harshana",
        "Vajra",
        "Siddhi",
        "Vyatipata",
        "Variyana",
        "Parigha",
        "Shiva",
        "Siddha",
        "Sadhya",
        "Shubha",
        "Shukla",
        "Brahma",
        "Indra",
        "Vaidhriti",
    ]
    # Note: 'Vajra' and 'Brahma' might collide with other yogas.
    # v3 had 'Vajra (Nitya)' and 'Brahma (Nitya)', so we match those too.

    cleaned_yogas = []

    # 1. PROCESS RECORDS
    for yoga in yogas:
        name = yoga.get("name", "").strip()
        desc = yoga.get("description", "")

        # A. CONTENT FIXES (Typos)
        if "Amala" in name:
            if "Lager" in yoga.get("rule", ""):
                yoga["rule"] = yoga["rule"].replace("Lager", "Lagna")
                print("Fixed Amala typo 'Lager' -> 'Lagna'")

        # B. CONTENT FIXES (Dharma-Karmadhipati)
        if "Dharma-Karmadhipati" in name or "Dharma Karmadhipati" in name:
            print("Refining Dharma-Karmadhipati rule")
            yoga["rule"] = (
                "Conjunction, mutual aspect, or exchange between the 9th Lord (Dharma) and 10th Lord (Karma)."
            )
            # Update desc if it's too generic?
            # Keeping desc as is, checking it generally.

        # C. NITYA RE-CLASSIFICATION
        # Check if it's a Nitya yoga.
        # Criteria: Name in nitya_names OR category contains "Nitya" OR system "Nitya"
        is_nitya = False

        # Check precise names first
        if name in nitya_names:
            # Be careful with Vajra (could be Nabhasa).
            # If category is Nabhasa, it's NOT Nitya.
            if "Nabhasa" not in yoga.get("category", ""):
                is_nitya = True

        # Check explicit markers
        if (
            "Nitya" in name
            or "Nitya" in yoga.get("category", "")
            or "Nitya" in yoga.get("system", "")
        ):
            is_nitya = True

        if is_nitya:
            # Fix system/source
            yoga["system"] = "Panchang"
            yoga["systems"] = ["Panchang"]
            yoga["sources"] = [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ]
            # Ensure category mentions Nitya
            if "Nitya" not in yoga.get("category", ""):
                yoga["category"] = "Nitya"  # Set primary
            if "categories" not in yoga:
                yoga["categories"] = []
            if "Nitya" not in yoga["categories"]:
                yoga["categories"].append("Nitya")

            print(f"Re-classified {name} as Panchang/Nitya")

        # D. DUPLICATE/CONFLATION FILTERING
        # - Sarpa Dosha: If rule is "Malefics in Kendras", it duplicates Sarpa Nabhasa (or is wrong).
        # We also have "Sarpa" (Nabhasa) elsewhere.
        if "Sarpa Dosha" in name:
            # Check content.
            if "Kendras" in yoga.get("rule", "") or "Kendras" in desc:
                print(
                    "Removing 'Sarpa Dosha' as it duplicates/conflicts with Sarpa Nabhasa"
                )
                continue  # DROP IT

        # - Sakata Cluster: We will canonicalize Sakata later in Deduping step,
        # but here we can normalize names to "Sakata Yoga" so they merge.
        if name in [
            "Sakat",
            "Sakata",
            "Sakata (Nabhasa)",
            "Shakra",
        ]:  # Shakra was already renamed in v3 but double check
            print(f"Normalizing {name} -> Sakata Yoga")
            yoga["name"] = "Sakata Yoga"

        cleaned_yogas.append(yoga)

    # 2. DEDUPING & MERGING
    # Strategies:
    # - Group by Name
    # - If multiple entries for same name:
    #   - Pick the most detailed description?
    #   - Or just take the first one?
    #   - For Sakata, we specifically want to merge.

    unique_map = {}

    for yoga in cleaned_yogas:
        name = yoga.get("name")

        if name not in unique_map:
            unique_map[name] = yoga
        else:
            existing = unique_map[name]
            print(f"Duplicate found for '{name}'. Merging/Skipping.")

            # Specific merging logic for Sakata if needed
            if name == "Sakata Yoga":
                # Ensure we keep the best aliases
                aliases = set(existing.get("aliases", []) + yoga.get("aliases", []))
                existing["aliases"] = list(aliases)
                # Keep the longer description/rule
                if len(yoga.get("description", "")) > len(
                    existing.get("description", "")
                ):
                    existing["description"] = yoga.get("description")
                if len(yoga.get("rule", "")) > len(existing.get("rule", "")):
                    existing["rule"] = yoga.get("rule")

            # For others, default to skipping (keeping first)

    final_list = list(unique_map.values())

    # 3. VERIFY DAMINI / VEENA SEPARATION
    # Check if they are distinct and correct.
    # Damini (6 signs), Veena (7 signs).

    for yoga in final_list:
        if "Damini" in yoga["name"]:
            if "7" in yoga["rule"] or "seven" in yoga["rule"].lower():
                print("WARNING: Damini rule mentions 7 signs? Checking.")
                # If so, might be mixed up.
                # (Assuming v3 fix was good, but checking)
        if "Veena" in yoga["name"]:
            if "6" in yoga["rule"] or "six" in yoga["rule"].lower():
                print("WARNING: Veena rule mentions 6 signs? Checking.")

    print(f"Final V4 count: {len(final_list)}")

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(final_list, f, indent=2, ensure_ascii=False)
    print(f"Saved to {output_file}")


if __name__ == "__main__":
    remediate_v4("all_yogas_v3.json", "all_yogas_v4.json")
