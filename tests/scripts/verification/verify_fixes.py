import json
import sys


def verify():
    try:
        with open("all_yogas_cleaned.json") as f:
            yogas = json.load(f)
    except FileNotFoundError:
        print("Error: all_yogas_cleaned.json not found.")
        sys.exit(1)

    checks = {
        "Asubha": {"found": False, "criteria": lambda y: "Asubha" in y["name"]},
        "Bheri": {"found": False, "criteria": lambda y: "Bheri" in y["name"]},
        "Sarada": {"found": False, "criteria": lambda y: "Sarada" in y["name"]},
        "Kusuma": {"found": False, "criteria": lambda y: "Kusuma" in y["name"]},
        "Veena": {
            "found": False,
            "criteria": lambda y: "Veena" in y["name"] and "Lute" in y["description"],
        },
        "Kahala (Parashari)": {
            "found": False,
            "criteria": lambda y: (
                "Kahala" in y["name"]
                and "Parashari" in y["description"]
                and "4th" in y["rule"]
            ),
        },
        "Durudhara": {
            "found": False,
            "criteria": lambda y: (
                "Durudhara" in y["name"]
                and "2nd" in y["description"]
                and "12th" in y["description"]
            ),
        },
        "Sarala": {
            "found": False,
            "criteria": lambda y: (
                "Sarala" in y["name"]
                and "Viparita" in y["description"]
                and "8th" in y["description"]
            ),
        },
        "Lagnadhi": {
            "found": False,
            "criteria": lambda y: (
                "Lagnadhi" in y["name"] and "Lagna" in y["description"]
            ),
        },
        "Kalasarpa": {
            "found": False,
            "criteria": lambda y: (
                "Kala Sarpa" in y["name"] and "Serpent" in y["description"]
            ),
        },
    }

    print("Verifying yoga entries...")
    for yoga in yogas:
        name = yoga.get("name", "")
        desc = yoga.get("description", "")

        for check_name, check_data in checks.items():
            if check_data["criteria"](yoga):
                check_data["found"] = True
                # Optional: Print found entry details for visual confirmation
                # print(f"Found {check_name}: {name}")

    all_passed = True
    for name, data in checks.items():
        if data["found"]:
            print(f"[PASS] {name} found and correct.")
        else:
            print(f"[FAIL] {name} NOT found or incorrect.")
            all_passed = False

    if all_passed:
        print("\nAll checks passed successfully!")
    else:
        print("\nSome checks failed.")


if __name__ == "__main__":
    verify()
