import json
import sys


def verify_v4(file_path):
    print(f"Verifying {file_path}...")
    try:
        with open(file_path, encoding="utf-8") as f:
            yogas = json.load(f)
    except FileNotFoundError:
        print("File not found.")
        sys.exit(1)

    print(f"Total records: {len(yogas)}")
    passed = True
    names = {y["name"]: y for y in yogas}

    # 1. Check Nitya Attribution (System should be Panchang)
    # Sampling a few
    nitya_samples = [
        "Vajra (Nitya)",
        "Vyatipata",
        "Variyana",
        "Brahma (Nitya)",
        "Vaidhriti",
        "Vishkumbha",
    ]
    for n in nitya_samples:
        if n in names:
            sys_val = names[n].get("system")
            systems_list = names[n].get("systems", [])
            sources = names[n].get("sources", [])

            if sys_val != "Panchang":
                print(f"FAIL: {n} system is {sys_val}, expected 'Panchang'")
                passed = False
            if "Panchang" not in systems_list:
                print(f"FAIL: {n} systems list missing 'Panchang'")
                passed = False
            # Check sources text
            if (
                len(sources) > 0
                and sources[0].get("text") == "Brihat Parashara Hora Shastra"
            ):
                print(f"FAIL: {n} source text still BPHS")
                passed = False
        else:
            print(f"WARNING: {n} not found in V4")

    # 2. Check Sakata Canonicalization
    if "Sakata Yoga" not in names:
        print("FAIL: 'Sakata Yoga' not found (canonical name missing)")
        passed = False

    # Ensure variants are gone
    variants = ["Sakat", "Sakata", "Sakata (Nabhasa)", "Shakra"]
    for v in variants:
        if v in names:
            print(f"FAIL: Variant '{v}' still present as top-level entry")
            passed = False

    # 3. Check Sarpa Dosha Removal
    if "Sarpa Dosha" in names:
        print("FAIL: 'Sarpa Dosha' still present")
        passed = False

    # 4. Check Content Fixes
    # Dharma-Karmadhipati
    dk_name = "Dharma-Karmadhipati Yoga"  # or alias?
    # In file it might be "Dharma-Karmadhipati Yoga" or similar.
    # We'll search by key.
    found_dk = False
    for name in names:
        if "Dharma-Karmadhipati" in name:
            found_dk = True
            rule = names[name]["rule"]
            if "9th Lord" not in rule or "10th Lord" not in rule:
                print(f"FAIL: Dharma-Karmadhipati rule not specific enough: '{rule}'")
                passed = False
            else:
                print("PASS: Dharma-Karmadhipati rule is specific.")

    if not found_dk:
        print("WARNING: Dharma-Karmadhipati Yoga not found by name match")

    # Amala typo
    found_amala = False
    for name in names:
        if "Amala" in name:
            found_amala = True
            rule = names[name]["rule"]
            if "Lager" in rule:
                print("FAIL: Amala still has 'Lager' typo")
                passed = False
            elif "Lagna" in rule:
                print("PASS: Amala typo fixed")

    if not found_amala:
        print("WARNING: Amala Yoga not found")

    if passed:
        print("\nOVERALL: PASS")
    else:
        print("\nOVERALL: FAIL")


if __name__ == "__main__":
    verify_v4("all_yogas_v4.json")
