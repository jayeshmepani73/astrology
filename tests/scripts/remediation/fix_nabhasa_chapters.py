#!/usr/bin/env python3
"""
Yoga Dataset Chapter Fix Script
Updates remaining "Nabhasa Yogas" text chapters to "35" and adds sources where missing.
"""

import json

FILE_PATH = "tests/data/yogas_merged_comprehensive.json"

# Nabhasa yoga names that should have chapter 35
NABHASA_YOGAS = [
    "Rajju",
    "Musala",
    "Nala",  # Asraya
    "Maala",
    "Mala",
    "Sarpa",  # Dala
    "Gada",
    "Sakata",
    "Sringataka",
    "Vihaga",
    "Hala",
    "Vajra",
    "Kamala",
    "Vapi",  # Akriti
    "Yupa",
    "Sara",
    "Shakti",
    "Danda",
    "Nauka",
    "Koota",
    "Chatra",
    "Chapa",
    "Ardhachandra",
    "Chakra",
    "Samudra",
    "Yava",
    "Padma Yoga",
    "Vallaki (Veena)",
    "Daama",
    "Damini",
    "Pasha",
    "Kedara",
    "Soola",
    "Yuga",
    "Gola",  # Sankhya
]


def fix_chapters():
    with open(FILE_PATH, encoding="utf-8") as f:
        data = json.load(f)

    yogas = data.get("yogas", [])
    fixed_count = 0

    for yoga in yogas:
        name = yoga.get("name", "")
        category = yoga.get("category", "")

        # Check if this is a Nabhasa yoga
        is_nabhasa = (
            "nabhasa" in category.lower()
            or name in NABHASA_YOGAS
            or any("nabhasa" in cat.lower() for cat in yoga.get("categories", []))
        )

        if is_nabhasa:
            sources = yoga.get("sources", [])

            # If no sources, add one
            if not sources:
                yoga["sources"] = [
                    {
                        "system": "Parashara",
                        "text": "Brihat Parashara Hora Shastra",
                        "chapter": "35",
                    }
                ]
                print(f"  Added sources for: {name}")
                fixed_count += 1
            else:
                # Update existing source if chapter is "Nabhasa Yogas" or "Unspecified"
                for source in sources:
                    if source.get("system") == "Parashara":
                        ch = source.get("chapter", "")
                        if ch in ["Nabhasa Yogas", "Unspecified", ""]:
                            source["chapter"] = "35"
                            print(f"  Fixed chapter for: {name}")
                            fixed_count += 1

    # Save
    data["yogas"] = yogas
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"\nTotal fixes: {fixed_count}")


if __name__ == "__main__":
    fix_chapters()
