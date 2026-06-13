from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]

OUTPUT_FILE = ROOT / "all_yogas_v2.json"


def verify_v2():
    with open(OUTPUT_FILE) as f:
        yogas = json.load(f)

    print(f"Total entries: {len(yogas)}")

    errors = []

    # Check Nabhasa Fixes
    kamala = next((y for y in yogas if y["name"] == "Kamala"), None)
    if not kamala or "4 Kendra houses" not in kamala.get("rule", ""):
        errors.append("Kamala fix failed: Rule should mention 4 Kendras.")

    sara = next((y for y in yogas if y["name"] == "Sara"), None)
    if not sara or "starting from 4th" not in sara.get("rule", ""):
        errors.append("Sara fix failed: Should exist and start from 4th.")

    shara = next((y for y in yogas if y["name"] == "Shara"), None)
    if shara:
        errors.append("Shara still exists (should be renamed to Sara).")

    # Check Vallaki
    has_vallaki = False
    for y in yogas:
        if y.get("name") == "Vallaki" or "Vallaki" in y.get("aliases", []):
            has_vallaki = True
            break

    if not has_vallaki:
        errors.append("Vallaki missing (neither as name nor alias).")

    # Check Split Groups
    yupa = next((y for y in yogas if y["name"] == "Yupa"), None)
    if not yupa:
        errors.append("Yupa (split group) missing.")

    # Check Nadi Constraints
    for y in yogas:
        if y.get("system") == "Nadi":
            sage = y.get("nadi_attribution", {}).get("sage")
            if not sage or sage == "Unspecified":
                errors.append(
                    f"Nadi entry '{y['name']}' exists without sage attribution."
                )

    # Check Sources
    para_nabhasa = next((y for y in yogas if y["name"] == "Gada"), None)
    if para_nabhasa:
        src = para_nabhasa.get("sources", [{}])[0]
        if src.get("chapter") != "Nabhasa Yogas":
            errors.append(f"Parashara Nabhasa source not updated correctly: {src}")

    if errors:
        print("Verification FAILED:")
        for e in errors:
            print(f"- {e}")
    else:
        print("Verification PASSED.")


if __name__ == "__main__":
    verify_v2()
