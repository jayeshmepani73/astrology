from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def remediate_yogas(input_file, output_file):
    print(f"Loading {input_file}...")
    with open(input_file, encoding="utf-8") as f:
        yogas = json.load(f)

    print(f"Initial count: {len(yogas)}")

    # 1. IDENTIFY AND REMOVE BAD DUPLICATE BLOCKS
    # The user identified indices 138-141 (Yupa/Sara/Shakti/Danda with Pasha desc)
    # and 143-145 (Koota/Chatra/Chapa with Nauka desc).
    # Since indices can shift, we'll detect by name + suspicious description start.

    cleaned_yogas = []
    dropped_count = 0

    for yoga in yogas:
        name = yoga.get("name", "").strip()
        desc = yoga.get("description", "").strip()

        # Bad Block 1: Yupa/Sara/Shakti/Danda having "Pasha Yoga" description
        if name in ["Yupa", "Sara", "Shakti", "Danda"] and desc.startswith(
            "Pasha Yoga"
        ):
            print(f"Dropping bad entry: {name} (Description starts with 'Pasha Yoga')")
            dropped_count += 1
            continue

        # Bad Block 2: Koota/Chatra/Chapa having "Nauka Yoga" description
        if name in ["Koota", "Chatra", "Chapa"] and desc.startswith("Nauka Yoga"):
            print(f"Dropping bad entry: {name} (Description starts with 'Nauka Yoga')")
            dropped_count += 1
            continue

        cleaned_yogas.append(yoga)

    # 2. RENAMING AND FIXING MISLABELS
    # Map: Shakra -> Sakata, Maal -> Mala, Yuva -> Yava, Daam -> Damini,
    # Dhurdhua -> Durudhara, Moon-Venus -> Yukta

    rename_map = {
        "Shakra": "Sakata",
        "Maal": "Mala",
        "Yuva": "Yava",
        "Daam": "Damini",
        "Dhurdhua": "Durudhara",
        "Moon-Venus": "Yukta",
    }

    for yoga in cleaned_yogas:
        curr_name = yoga.get("name", "")
        if curr_name in rename_map:
            new_name = rename_map[curr_name]
            print(f"Renaming {curr_name} -> {new_name}")
            yoga["name"] = new_name
            # Update aliases too if present
            if "aliases" in yoga:
                yoga["aliases"] = [
                    alias.replace(curr_name, new_name) for alias in yoga["aliases"]
                ]
                if new_name not in yoga["aliases"]:
                    yoga["aliases"].insert(0, new_name)

        # Fix Durudhara (Index 94) if desc is Hara
        if curr_name == "Durudhara" and yoga.get("description", "").startswith(
            "Hara Yoga"
        ):
            print("Fixing Durudhara description (was Hara Yoga copy)")
            # We rely on specific replacement or flagging.
            # Since 'Hara' is likely distinct, let's rename this entry to 'Hara' if it actually describes Hara Yoga
            # OR if it's meant to be Durudhara, we need the real def.
            # User said: "Durudhara (index 94) -> description begins Hara Yoga (looks like a bad copy/merge)"
            # Actually, if description says "Hara Yoga ...", it's probably Hara Yoga mislabeled as Durudhara.
            if "Hara Yoga" in yoga["description"]:
                print(
                    "Renaming Mislabeled 'Durudhara' -> 'Hara' based on description content"
                )
                yoga["name"] = "Hara"
                yoga["aliases"] = ["Hara", "Hara Yoga"]

    # 3. ENRICHMENT - MISSING NITYA YOGAS
    # Missing: Vajra, Vyatipata, Variyana, Parigha, Brahma, Vaidhriti

    new_nitya_yogas = [
        {
            "name": "Vajra (Nitya)",
            "category": "Nitya",
            "system": "Nitya",
            "description": "Vajra Yoga (Nitya) is the 15th Nitya Yoga. 'Vajra' means diamond or thunderbolt. It signifies strength, force, and invincibility, but is considered malefic, especially in its first portion. Natives may be wealthy, lustful, and strong, but potential troublemakers. Deity: Varuna.",
            "rule": "Sun and Moon longitudinal sum lands in the 15th yoga segment (186°40' to 200°00').",
            "aliases": ["Vajra", "Vajra Nitya Yoga"],
            "systems": ["Panchang"],
            "categories": ["Nitya"],
            "sources": [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Vyatipata",
            "category": "Nitya",
            "system": "Nitya",
            "description": "Vyatipata Yoga is the 17th Nitya Yoga. It implies 'calamity' or 'great falling'. It is highly inauspicious for benevolent works. It represents sudden mishaps and instability. Deity: Rudra.",
            "rule": "Sun and Moon longitudinal sum lands in the 17th yoga segment (213°20' to 226°40').",
            "aliases": ["Vyatipata"],
            "systems": ["Panchang"],
            "categories": ["Nitya"],
            "sources": [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Variyana",
            "category": "Nitya",
            "system": "Nitya",
            "description": "Variyana Yoga is the 18th Nitya Yoga. It means 'better one' or 'conferring comfort'. A benefic yoga granting wealth, enjoyments, and strength, though potentially leading to pride. Deity: Kubera.",
            "rule": "Sun and Moon longitudinal sum lands in the 18th yoga segment (226°40' to 240°00').",
            "aliases": ["Variyana"],
            "systems": ["Panchang"],
            "categories": ["Nitya"],
            "sources": [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Parigha",
            "category": "Nitya",
            "system": "Nitya",
            "description": "Parigha Yoga is the 19th Nitya Yoga. It means 'iron bar' or 'barrier'. Generally malefic, indicating obstacles and hindrances, but granting strength to overcome them. Deity: Vishwakarma.",
            "rule": "Sun and Moon longitudinal sum lands in the 19th yoga segment (240°00' to 253°20').",
            "aliases": ["Parigha"],
            "systems": ["Panchang"],
            "categories": ["Nitya"],
            "sources": [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Brahma (Nitya)",
            "category": "Nitya",
            "system": "Nitya",
            "description": "Brahma Yoga is the 25th Nitya Yoga. It is highly auspicious, representing divine wisdom, knowledge, and truth. Natives are pure, learned, and respected. Deity: Ashwini Kumaras.",
            "rule": "Sun and Moon longitudinal sum lands in the 25th yoga segment (320°00' to 333°20').",
            "aliases": ["Brahma", "Brahma Nitya Yoga"],
            "systems": ["Panchang"],
            "categories": ["Nitya"],
            "sources": [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
        {
            "name": "Vaidhriti",
            "category": "Nitya",
            "system": "Nitya",
            "description": "Vaidhriti Yoga is the 27th and final Nitya Yoga. It means 'held' or 'supportless'. Considered critical and inauspicious, often bringing discord and lack of support. Deity: Diti.",
            "rule": "Sun and Moon longitudinal sum lands in the 27th yoga segment (346°40' to 360°00').",
            "aliases": ["Vaidhriti"],
            "systems": ["Panchang"],
            "categories": ["Nitya"],
            "sources": [
                {
                    "system": "Panchang",
                    "text": "Traditional Panchanga",
                    "chapter": "Nitya Yogas",
                }
            ],
            "cancellation_rules": [],
            "strength_conditions": [],
        },
    ]

    # Check existence before adding
    {y["name"].lower() for y in cleaned_yogas}
    for ny in new_nitya_yogas:
        # Check against base name or aliases
        is_present = False
        for existing in cleaned_yogas:
            if ny["name"].lower() == existing.get("name", "").lower():
                is_present = True
                break
            # Also check if just the main word exists (like 'Vajra') but distinct from 'Vajra (Akriti)'
            # The user specifically said Vajra Nitya is missing, distinguishing from Vajra Nabhasa

        if not is_present:
            # For 'Vajra', we have Vajra (Akriti). The new one is Vajra (Nitya).
            # We should ensure uniqueness.
            cleaned_yogas.append(ny)
            print(f"Added missing Nitya Yoga: {ny['name']}")

    # 4. FIX SANKHYA/NABHASA CLASSIFICATION
    # Target: Vallaki, Kedara, Sula, Yuga, Gola -> Ensure 'Sankhya' is in category or categories
    sankhya_names = [
        "Vallaki",
        "Veena Yoga (Lute)",
        "Kedara",
        "Sula",
        "Yuga",
        "Gola",
        "Pasha",
        "Damini",
    ]
    # Note: Using Pasha/Damini mappings from earlier if they exist.

    for yoga in cleaned_yogas:
        name = yoga.get("name", "")
        # Direct match or alias match
        is_sankhya = name in sankhya_names
        # Handle renames: Mala might be confused? No Mala is Dala.
        # Pasha might have been fixed or exist.

        if is_sankhya:
            if "Sankhya" not in yoga.get("category", ""):
                # Update category generally or at least in categories list
                if "categories" not in yoga:
                    yoga["categories"] = []
                if "Sankhya" not in yoga["categories"]:
                    yoga["categories"].append("Sankhya")
                if "Nabhasa/Sankhya" not in yoga["categories"]:
                    yoga["categories"].append("Nabhasa/Sankhya")
                print(f"Enriched categories for Sankhya yoga: {name}")

    # 5. CLEAN NADI TAGS
    # Remove Nadi from Chamara if present
    for yoga in cleaned_yogas:
        if yoga.get("name") == "Chamara":
            if "Nadi" in yoga.get("systems", []):
                yoga["systems"] = [s for s in yoga["systems"] if s != "Nadi"]
                print("Removed incorrect 'Nadi' system tag from Chamara")

    # 6. FINAL DEDUPING
    # Group by name, keep most detailed or merge
    unique_yogas = {}
    for yoga in cleaned_yogas:
        name = yoga.get("name")
        if name not in unique_yogas:
            unique_yogas[name] = yoga
        else:
            # Simple merge strategy: keep existing unless new one is clearly better?
            # Or just warn.
            print(
                f"Duplicate name found during final pass: {name}. Keeping first occurrence."
            )

    final_list = list(unique_yogas.values())

    print(f"Final count: {len(final_list)}")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(final_list, f, indent=2, ensure_ascii=False)
    print(f"Saved to {output_file}")


if __name__ == "__main__":
    remediate_yogas("all_yogas_v2.json", "all_yogas_v3.json")
