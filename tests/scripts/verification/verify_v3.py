import json
import sys


def verify_v3(file_path):
    print(f"Verifying {file_path}...")
    try:
        with open(file_path, encoding="utf-8") as f:
            yogas = json.load(f)
    except FileNotFoundError:
        print("File not found.")
        sys.exit(1)

    print(f"Total records: {len(yogas)}")
    passed = True

    # 1. Check Missing Nitya Yogas
    required_nityas = [
        "Vajra (Nitya)",
        "Vyatipata",
        "Variyana",
        "Parigha",
        "Brahma (Nitya)",
        "Vaidhriti",
    ]
    names = {y["name"]: y for y in yogas}

    for n in required_nityas:
        if n not in names:
            print(f"FAIL: Missing required Nitya yoga: {n}")
            passed = False
        else:
            print(f"PASS: Found {n}")

    # 2. Check for Bad Duplicates (Pattern: Name Yupa/Sara... with Pasha desc)
    bad_names = ["Yupa", "Sara", "Shakti", "Danda"]
    for y in yogas:
        if y["name"] in bad_names and y["description"].startswith("Pasha Yoga"):
            print(f"FAIL: Found bad entry {y['name']} with Pasha description")
            passed = False

    # 3. Check Renaming
    if "Shakra" in names:
        print("FAIL: 'Shakra' incorrectly present (should be Sakata)")
        passed = False
    if "Sakata" in names:
        print("PASS: 'Sakata' present")

    if "Maal" in names:
        print("FAIL: 'Maal' incorrectly present (should be Mala)")
        passed = False
    if "Mala" in names:
        print("PASS: 'Mala' present")

    if "Moon-Venus" in names:
        print("FAIL: 'Moon-Venus' incorrectly present (should be Yukta)")
        passed = False
    if "Yukta" in names:
        print("PASS: 'Yukta' present")

    # 4. Check Sankhya Tagging
    sankhya_check = ["Veena Yoga (Lute)", "Kedara", "Sula", "Yuga", "Gola"]
    for n in sankhya_check:
        if n in names:
            cats = names[n].get("categories", [])
            if (
                "Sankhya" not in cats
                and "Nabhasa/Sankhya" not in cats
                and "Sankhya Nabhasa" not in cats
            ):  # Assuming strict string match or partial
                # The remediation script added "Sankhya" string specifically
                print(f"FAIL: {n} missing Sankhya tag. Categories: {cats}")
                passed = False
            else:
                print(f"PASS: {n} has Sankhya tag")
        else:
            print(f"WARNING: {n} not found in dataset")

    # 5. Check Chamara Nadi Tag
    if "Chamara" in names:
        if "Nadi" in names["Chamara"].get("systems", []):
            print("FAIL: Chamara still has Nadi tag")
            passed = False
        else:
            print("PASS: Chamara clean of Nadi tag")

    if passed:
        print("\nOVERALL: PASS")
    else:
        print("\nOVERALL: FAIL")


if __name__ == "__main__":
    verify_v3("all_yogas_v3.json")
