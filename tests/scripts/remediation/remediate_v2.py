from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]

INPUT_FILE = ROOT / "all_yogas_remediated.json"
OUTPUT_FILE = ROOT / "all_yogas_v2.json"


def remediate_v2():
    with open(INPUT_FILE) as f:
        yogas = json.load(f)

    final_yogas = []

    # 1. Split Merged Entries Mapping
    # Logic to split "Name1 / Name2" into separate entries if they are distinct rules.
    # Specifically for Nabhasa groups mentioned by user.
    split_map = {
        "Yupa / Shara / Shakti / Danda": [
            {
                "name": "Yupa",
                "rule": "All planets in 4 signs starting from Lagna (1,2,3,4).",
            },
            {
                "name": "Sara",
                "rule": "All planets in 4 signs starting from 4th house (4,5,6,7).",
            },  # Correction: Shara -> Sara
            {
                "name": "Shakti",
                "rule": "All planets in 4 signs starting from 7th house (7,8,9,10).",
            },
            {
                "name": "Danda",
                "rule": "All planets in 4 signs starting from 10th house (10,11,12,1).",
            },
        ],
        "Nauka / Koota / Chatra / Chapa": [
            {"name": "Nauka", "rule": "All planets in 7 signs starting from Lagna."},
            {
                "name": "Koota",
                "rule": "All planets in 7 signs starting from 4th house.",
            },
            {
                "name": "Chatra",
                "rule": "All planets in 7 signs starting from 7th house.",
            },
            {
                "name": "Chapa",
                "rule": "All planets in 7 signs starting from 10th house.",
            },
        ],
    }

    # 2. Specific Fix definitions
    def fix_entry(yoga):
        name = yoga.get("name", "")
        system = yoga.get("system", "Unspecified")

        # A. Kamala Fix
        if (
            "Kamala" in name
            and system == "Parashara"
            and "Benefics" in yoga.get("rule", "")
        ):
            yoga["rule"] = "All planets occupy the 4 Kendra houses (1, 4, 7, 10)."
            yoga["description"] = (
                "Kamala Yoga is formed when all planets occupy the four Kendras. It brings power and virtue."
            )

        # B. Shara -> Sara Fix
        if name == "Shara" and system == "Parashara":
            yoga["name"] = "Sara"
            if "Sara" not in yoga["aliases"]:
                yoga["aliases"].append("Sara")
            yoga["rule"] = "All planets in 4 signs starting from 4th house."
            yoga["description"] = (
                "Sara Yoga (Arrow) is an Akriti Nabhasa formed when all planets occupy 4 signs contiguously from the 4th house."
            )

        # C. Nadi Filter
        if system == "Nadi" or "Nadi" in system:
            nadi_attr = yoga.get("nadi_attribution") or {}
            sage = nadi_attr.get("sage", "Unspecified")
            # If sage is Unspecified, DROP IT (return None)
            if sage == "Unspecified":
                return None

        # D. Source Population
        if system == "Parashara":
            if yoga["category"] == "Nabhasa" or "Nabhasa" in yoga.get("categories", []):
                yoga["sources"] = [
                    {
                        "system": "Parashara",
                        "text": "Brihat Parashara Hora Shastra",
                        "chapter": "Nabhasa Yogas",
                    }
                ]
            else:
                yoga["sources"] = [
                    {
                        "system": "Parashara",
                        "text": "Brihat Parashara Hora Shastra",
                        "chapter": "Unspecified",
                    }
                ]
        elif system == "Jaimini":
            yoga["sources"] = [
                {
                    "system": "Jaimini",
                    "text": "Jaimini Sutras",
                    "chapter": "Unspecified",
                }
            ]

        # E. Remove Generics ("Results of...", "2nd from...")
        if name.lower().startswith("results of") or " from " in name.lower():
            return None

        # F. Add Vallaki if missing?
        # Actually better to just inject it at the end if not found.

        return yoga

    # Process Loop
    processed_names = set()

    for yoga in yogas:
        original_name = yoga.get("name", "")

        # Handle Splits
        if original_name in split_map:
            # Create new entries
            splits = split_map[original_name]
            for s in splits:
                new_yoga = yoga.copy()
                new_yoga["name"] = s["name"]
                new_yoga["rule"] = s["rule"]
                new_yoga["aliases"] = [s["name"]]
                # Fix sources/etc for new object
                fixed = fix_entry(new_yoga)
                if fixed:
                    final_yogas.append(fixed)
                    processed_names.add(fixed["name"])
            continue

        # Normal Fix
        fixed = fix_entry(yoga)
        if fixed:
            # Check for Vallaki fix inside Veena
            if "Veena" in fixed["name"] and "Vallaki" not in fixed["aliases"]:
                fixed["aliases"].append("Vallaki")

            final_yogas.append(fixed)
            processed_names.add(fixed["name"])

    # 3. Add Missing Vallaki if not present
    # Check if we have Vallaki (or Veena which covers it)
    has_vallaki = False
    for y in final_yogas:
        if "Vallaki" in y.get("name", "") or "Vallaki" in y.get("aliases", []):
            has_vallaki = True
            break
    if not has_vallaki:
        # Create Vallaki entry
        vallaki = {
            "name": "Vallaki",
            "system": "Parashara",
            "category": "Nabhasa",
            "description": "Vallaki Yoga (Lute) is a Sankhya Nabhasa Yoga formed when planets occupy any 7 signs. (Same as Veena).",
            "rule": "Planets occupy 7 signs.",
            "aliases": ["Vallaki", "Veena"],
            "sources": [
                {
                    "system": "Parashara",
                    "text": "Brihat Parashara Hora Shastra",
                    "chapter": "Nabhasa Yogas",
                }
            ],
            "nadi_attribution": None,
            "cancellation_rules": [],
            "strength_conditions": [],
            "systems": ["Parashara"],
            "categories": ["Nabhasa", "Sankhya Nabhasa"],
        }
        final_yogas.append(vallaki)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(final_yogas, f, indent=2)

    print(f"Processed V2. Total entries: {len(final_yogas)}")


if __name__ == "__main__":
    remediate_v2()
