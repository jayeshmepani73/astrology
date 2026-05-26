import json
import os


def audit_names():
    # Try different possible paths
    possible_paths = [
        "all_yogas_cleaned.json",  # Same directory
        "../all_yogas_cleaned.json",  # Parent directory (where it likely is)
        "../../all_yogas_cleaned.json",
        "E:/project/astrology/vedic_astrology/all_yogas_cleaned.json",  # Full path
        "../data/all_yogas_cleaned.json",
        "../json/all_yogas_cleaned.json",
    ]

    file_path = None
    for path in possible_paths:
        if os.path.exists(path):
            file_path = path
            break

    if not file_path:
        print("File not found in any expected location.")
        print("Please specify the full path or move the file.")

        # Let user input the path
        user_path = input("\nEnter the full path to 'all_yogas_cleaned.json': ")
        if os.path.exists(user_path):
            file_path = user_path
        else:
            print(f"File not found at: {user_path}")
            return

    print(f"Found file at: {file_path}")

    with open(file_path, encoding="utf-8") as f:
        yogas = json.load(f)

    # Keywords to search for in the "name" field
    english_keywords = [
        "wealth",
        "poverty",
        "intelligent",
        "intellect",
        "king",
        "royal",
        "conjunction",
        "planet",
        "lord",
        "house",
        "unnamed",
        "success",
        "conflict",
        "refined",
        "nasty",
        "mind",
        "family",
        "marriage",
        "education",
        "teacher",
        "business",
        "calculate",
        "agriculture",
        "landlord",
        "vehicle",
        "cow",
        "lion",
        "bird",
        "rope",
        "serpent",
        "mace",
        "cart",
        "mountain",
        "plough",
        "thunderbolt",
        "barley",
        "garland",
        "stepwell",
        "staff",
        "sphere",
        "pair",
        "trident",
        "field",
        "noose",
        "sword",
        "arrow",
        "lotus",
        # From your examples
        "master",
        "dictator",
        "wife",
        "good",
        "family",
        "background",
        "courageous",
        "health",
        "rupture",
        "husband",
        "educated",
        "career",
        "fortune",
        "naga",
        "dosha",
        "orthopaedic",
        "debility",
        "capricious",
        "travel",
        "accusations",
        "intuitive",
        "discord",
        "guide",
        "distant",
        "suicide",
        "divine",
        "stylish",
        "hasty",
        "perseverant",
        "admin",
        "desperation",
        "swallows",
        "anger",
        "quarrel",
        "affairs",
        "bluff",
        "savings",
        "pious",
        "attractive",
        "obedient",
        "awaiting",
        "opportunities",
        "righteous",
        "questionable",
        "greed",
        "renunciate",
        "elders",
        # Additional common English words
        "life",
        "power",
        "egoism",
        "control",
        "extraction",
        "moksha",
        "karma",
    ]

    suspicious_entries = []

    print(f"\nAnalyzing {len(yogas)} yoga entries...\n")

    for yoga in yogas:
        name = yoga.get("name", "").lower()
        original_name = yoga.get("name", "")

        # Check if any English keyword appears in the name
        found_keywords = []
        for keyword in english_keywords:
            if keyword.lower() in name:
                found_keywords.append(keyword)

        if found_keywords:
            suspicious_entries.append(
                {
                    "original_name": original_name,
                    "found_keywords": found_keywords,
                    "category": yoga.get("category", ""),
                    "system": yoga.get("system", ""),
                    "rule": yoga.get("rule", ""),
                }
            )

    print(
        f"Found {len(suspicious_entries)} entries with potentially English/non-authentic names:\n"
    )

    # Display results
    for entry in sorted(suspicious_entries, key=lambda x: x["original_name"]):
        print(f"Name: {entry['original_name']}")
        print(f"  Keywords found: {', '.join(entry['found_keywords'])}")
        print(f"  Category: {entry['category']}")
        print()

    # Summary
    print(f"\n{'=' * 60}")
    print("SUMMARY:")
    print(f"Total yogas analyzed: {len(yogas)}")
    print(f"Suspicious names found: {len(suspicious_entries)}")
    print(f"{'=' * 60}")

    # Save to file
    output_file = "suspicious_names_report.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("Yoga Name Audit Report\n")
        f.write(f"File analyzed: {file_path}\n")
        f.write(f"Total yogas: {len(yogas)}\n")
        f.write(f"Suspicious names: {len(suspicious_entries)}\n\n")

        for entry in sorted(suspicious_entries, key=lambda x: x["original_name"]):
            f.write(f"Name: {entry['original_name']}\n")
            f.write(f"Keywords: {', '.join(entry['found_keywords'])}\n")
            f.write(f"Category: {entry['category']}\n")
            f.write(f"System: {entry['system']}\n")
            f.write(f"Rule: {entry['rule']}\n")
            f.write("-" * 50 + "\n")

    print(f"\nDetailed report saved to: {output_file}")


if __name__ == "__main__":
    audit_names()
