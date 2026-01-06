#!/usr/bin/env python3
"""
Yoga Dataset Remediation Script v2
Based on comprehensive audit and web research verification.

Changes:
1. Merge duplicate entries (Hara, Kalpadruma, Sarpa, Kurma/Koorma)
2. Update BPHS chapter references (Nabhasa=35, Lunar=37, Solar=38, Mahapurusha=75)
3. Correct Kurma yoga formation rule
4. Standardize categories
"""

import json
import re
from typing import Dict, List, Any

FILE_PATH = "tests/data/yogas_merged_comprehensive.json"

# BPHS Chapter mappings based on web research
CHAPTER_MAPPINGS = {
    # Nabhasa Yogas - Chapter 35
    "nabhasa": "35",
    # Misc Named Yogas - Chapter 36
    "trimurti": "36",
    # Lunar/Moon Yogas - Chapter 37
    "lunar": "37",
    "moon": "37",
    # Solar/Sun Yogas - Chapter 38
    "solar": "38",
    "sun": "38",
    # Pancha Mahapurusha - Chapter 75
    "mahapurusha": "75",
    "pancha mahapurusha": "75",
}

# Specific yoga to chapter mappings
YOGA_CHAPTER_MAP = {
    # Nabhasa Yogas (Chapter 35)
    "Rajju": "35",
    "Musala": "35",
    "Nala": "35",
    "Maala": "35",
    "Mala": "35",
    "Sarpa": "35",
    "Gada": "35",
    "Sakata": "35",
    "Sringataka": "35",
    "Vihaga": "35",
    "Hala": "35",
    "Vajra": "35",
    "Kamala": "35",
    "Vapi": "35",
    "Yupa": "35",
    "Sara": "35",
    "Shakti": "35",
    "Danda": "35",
    "Nauka": "35",
    "Koota": "35",
    "Chatra": "35",
    "Chapa": "35",
    "Ardhachandra": "35",
    "Chakra": "35",
    "Samudra": "35",
    "Yava": "35",
    "Vallaki (Veena)": "35",
    "Daama": "35",
    "Damini": "35",
    "Pasha": "35",
    "Kedara": "35",
    "Soola": "35",
    "Yuga": "35",
    "Gola": "35",
    "Padma Yoga": "35",
    
    # Lunar Yogas (Chapter 37)
    "Sunapha Yoga": "37",
    "Anapha Yoga": "37",
    "Durudhara": "37",
    "Kemadruma": "37",
    "Adhi Yoga": "37",
    "Pushkala": "37",
    
    # Solar Yogas (Chapter 38)
    "Vesi": "38",
    "Vasi": "38",
    "Ubhayachari": "38",
    "Budhaditya": "38",
    
    # Mahapurusha Yogas (Chapter 75)
    "Ruchaka": "75",
    "Bhadra": "75",
    "Hamsa": "75",
    "Malavya": "75",
    "Sasa": "75",
    
    # Trimurti Yogas (Chapter 36)
    "Brahma": "36",
    "Hari (Trimurti)": "36",
    "Hara": "36",
}

# Duplicates to remove (keep the first, merge into it)
DUPLICATES_TO_REMOVE = [
    "Hara (Trimurti)",      # Keep "Hara"
    "Kalpadruma Yoga",      # Keep "Kalpa-Druma Yoga"
    "Sarpa Yoga (Nabhasa)", # Keep "Sarpa"
    "Koorma",               # Keep "Kurma Yoga" with corrected rule
]

# Aliases to add when merging duplicates
MERGE_ALIASES = {
    "Hara": ["Hara (Trimurti)", "Shiva Yoga"],
    "Kalpa-Druma Yoga": ["Kalpadruma Yoga", "Kalpadruma", "Parijata Yoga"],
    "Sarpa": ["Sarpa Yoga (Nabhasa)", "Sarpa Dosha"],
    "Kurma Yoga": ["Koorma", "Koorma Yoga", "Tortoise Yoga"],
}


def get_chapter_for_yoga(yoga: Dict[str, Any]) -> str | None:
    """Determine the correct BPHS chapter for a yoga based on name and category."""
    name = yoga.get("name", "")
    category = yoga.get("category", "")
    categories = yoga.get("categories", [])
    
    # Check direct name mapping first
    if name in YOGA_CHAPTER_MAP:
        return YOGA_CHAPTER_MAP[name]
    
    # Check category-based mapping
    all_categories = [category] + categories if category else categories
    for cat in all_categories:
        cat_lower = cat.lower()
        for key, chapter in CHAPTER_MAPPINGS.items():
            if key in cat_lower:
                return chapter
    
    return None


def merge_duplicates(yogas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Remove duplicates and merge their data into the primary entry."""
    # First pass: identify primary entries and collect data from duplicates
    duplicate_data = {}
    for yoga in yogas:
        name = yoga.get("name", "")
        if name in DUPLICATES_TO_REMOVE:
            duplicate_data[name] = yoga
    
    # Second pass: filter and merge
    result = []
    seen_names = set()
    
    for yoga in yogas:
        name = yoga.get("name", "")
        
        # Skip duplicates
        if name in DUPLICATES_TO_REMOVE:
            print(f"  Removing duplicate: {name}")
            continue
        
        # Skip if we've already seen this name
        if name in seen_names:
            continue
        
        # Add merge aliases if this is a primary entry
        if name in MERGE_ALIASES:
            existing_aliases = yoga.get("aliases", [])
            for alias in MERGE_ALIASES[name]:
                if alias not in existing_aliases:
                    existing_aliases.append(alias)
            yoga["aliases"] = existing_aliases
            print(f"  Merged aliases into: {name}")
        
        result.append(yoga)
        seen_names.add(name)
    
    return result


def update_chapter_references(yogas: List[Dict[str, Any]]) -> int:
    """Update 'Unspecified' chapter references with verified BPHS chapters."""
    updated_count = 0
    
    for yoga in yogas:
        sources = yoga.get("sources", [])
        name = yoga.get("name", "")
        
        for source in sources:
            if source.get("system") == "Parashara" and source.get("chapter") == "Unspecified":
                chapter = get_chapter_for_yoga(yoga)
                if chapter:
                    source["chapter"] = chapter
                    updated_count += 1
                    print(f"  Updated chapter for '{name}': {chapter}")
    
    return updated_count


def correct_kurma_yoga(yogas: List[Dict[str, Any]]) -> bool:
    """Correct the Kurma Yoga formation rule based on web research."""
    for yoga in yogas:
        if yoga.get("name") == "Kurma Yoga":
            # Corrected rule per BPHS and web research
            yoga["rule"] = "Benefics in 5th, 6th, 7th houses in own/exaltation/friendly signs, AND malefics in 1st, 3rd, 11th houses in own/exaltation signs."
            yoga["description"] = (
                "Kurma Yoga ('Tortoise') is a powerful Akriti-type yoga from BPHS, named after Lord Vishnu's Kurma (tortoise) avatar. "
                "**Formation per BPHS**: Benefic planets (Jupiter, Venus, Mercury, waxing Moon) occupy the 5th, 6th, and 7th houses "
                "in their own sign, exaltation, or friendly sign; AND malefic planets (Sun, Mars, Saturn) occupy the 1st, 3rd, and 11th houses "
                "in their own sign or exaltation. **Effects**: The native is kingly, wealthy, grateful, happy, and helpful to others; "
                "possesses steady stability like a tortoise; rises slowly but permanently to prominence; long-lived with good health; "
                "patient and persistent in achieving goals; protected through times of difficulty. **Career**: Success in fields requiring "
                "patience, stability, and reliability—law, government, real estate, education. **Spiritual significance**: Represents "
                "the stability that allows spiritual progress; the ability to withdraw inward for self-reflection like a tortoise in its shell."
            )
            yoga["aliases"] = ["Kurma", "Koorma", "Koorma Yoga", "Tortoise Yoga"]
            print(f"  Corrected Kurma Yoga rule and description")
            return True
    return False


def standardize_categories(yogas: List[Dict[str, Any]]) -> int:
    """Standardize category naming conventions."""
    changes = 0
    
    category_replacements = {
        "Nabhasa/Akriti": "Nabhasa (Akriti)",
        "Nabhasa/Sankhya": "Nabhasa (Sankhya)",
        "Vipareeta": "Viparita Raja",
        "Sankhya Nabhasa": "Nabhasa (Sankhya)",
    }
    
    for yoga in yogas:
        # Update primary category
        category = yoga.get("category", "")
        if category in category_replacements:
            yoga["category"] = category_replacements[category]
            changes += 1
        
        # Update categories list
        categories = yoga.get("categories", [])
        updated_categories = []
        for cat in categories:
            if cat in category_replacements:
                updated_categories.append(category_replacements[cat])
                changes += 1
            else:
                updated_categories.append(cat)
        if categories:
            yoga["categories"] = updated_categories
    
    return changes


def remediate():
    """Main remediation function."""
    print("=" * 60)
    print("Yoga Dataset Remediation v2")
    print("=" * 60)
    
    # Load data
    with open(FILE_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    yogas = data.get("yogas", [])
    initial_count = len(yogas)
    print(f"\nInitial yoga count: {initial_count}")
    
    # Step 1: Merge duplicates
    print("\n--- Step 1: Merging Duplicates ---")
    yogas = merge_duplicates(yogas)
    print(f"Count after duplicate removal: {len(yogas)}")
    
    # Step 2: Update chapter references
    print("\n--- Step 2: Updating Chapter References ---")
    chapter_updates = update_chapter_references(yogas)
    print(f"Chapter references updated: {chapter_updates}")
    
    # Step 3: Correct Kurma Yoga
    print("\n--- Step 3: Correcting Kurma Yoga ---")
    correct_kurma_yoga(yogas)
    
    # Step 4: Standardize categories
    print("\n--- Step 4: Standardizing Categories ---")
    cat_changes = standardize_categories(yogas)
    print(f"Category standardizations: {cat_changes}")
    
    # Sort yogas alphabetically by name
    yogas.sort(key=lambda x: x.get("name", "").lower())
    
    # Save
    data["yogas"] = yogas
    with open(FILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("\n" + "=" * 60)
    print(f"Remediation complete!")
    print(f"  Initial count: {initial_count}")
    print(f"  Final count: {len(yogas)}")
    print(f"  Duplicates removed: {initial_count - len(yogas)}")
    print(f"  Chapter updates: {chapter_updates}")
    print("=" * 60)


if __name__ == "__main__":
    remediate()
