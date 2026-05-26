import json


def deep_audit_v3():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    # Known BPHS Chapters (for quick validation)
    bphs_terms = [
        "Nabhasa",
        "Mahapurusha",
        "Chandra",
        "Raja",
        "Dhana",
        "Arishta",
        "Pravrajya",
        "Chapter 35",
        "Chapter 36",
        "Chapter 37",
        "Chapter 41",
        "Chapter 42",
    ]

    yogas = data["yogas"]
    yogas.sort(key=lambda x: x["name"])

    with open("tests/docs/deep_audit_v3_full_list.txt", "w", encoding="utf-8") as f:
        f.write(f"DEEP AUDIT V3: {len(yogas)} Yogas\n")
        f.write("===================================\n\n")

        for y in yogas:
            name = y["name"]
            sources = str(y.get("sources", []))
            desc = y.get("description", "")[:100].replace("\n", " ")

            f.write(f"NAME: {name}\n")
            f.write(f"SRC:  {sources}\n")
            f.write("-" * 40 + "\n")

    print("Full list saved to tests/docs/deep_audit_v3_full_list.txt")

    # Quick Check for "Phaladeepika" exclusive suspects (Heuristic)
    suspects = [
        "Vipareeta",
        "Harsha",
        "Sarala",
        "Vimala",
        "Kalanidhi",
        "Akhanda",
        "Gauri",
        "Lakshmi",
        "Saraswati",
        "Amala",
        "Srinatha",
    ]

    print("\nPotential Suspects Check:")
    for y in yogas:
        if any(s.lower() in y["name"].lower() for s in suspects):
            print(f"- {y['name']} (Check if BPHS/Jaimini/Nadi)")


if __name__ == "__main__":
    deep_audit_v3()
