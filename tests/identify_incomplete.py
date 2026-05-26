import json
import os

FILE_PATH = "tests/data/yogas_merged_comprehensive.json"

# Required fields for a "complete" yoga entry
REQUIRED_FIELDS = [
    "name",
    "category",
    "system",
    "description",
    "rule",
    "aliases",
    "sources",
    "cancellation_rules",
    "strength_conditions",
]

# Optional but highly desirable fields
DESIRABLE_FIELDS = ["name_iast", "name_sanskrit", "classification", "nadi_attribution"]


def load_json_file(filepath):
    with open(filepath, encoding="utf-8") as f:
        return json.load(f)


def main():
    if not os.path.exists(FILE_PATH):
        print(f"File {FILE_PATH} not found.")
        return

    data = load_json_file(FILE_PATH)
    yogas = data.get("yogas", [])

    incomplete = []

    for y in yogas:
        name = y.get("name", "Unknown")
        missing_required = []
        missing_desirable = []

        for field in REQUIRED_FIELDS:
            if field not in y or not y[field]:
                missing_required.append(field)

        for field in DESIRABLE_FIELDS:
            if field not in y or not y[field]:
                missing_desirable.append(field)

        # Check description quality (length)
        desc = y.get("description", "")
        short_desc = len(desc) < 500  # Less than 500 chars is considered "short"

        if missing_required or short_desc:
            incomplete.append(
                {
                    "name": name,
                    "system": y.get("system", "Unknown"),
                    "missing_required": missing_required,
                    "missing_desirable": missing_desirable,
                    "desc_length": len(desc),
                    "short_desc": short_desc,
                }
            )

    # Sort by number of missing fields
    incomplete.sort(
        key=lambda x: len(x["missing_required"]) + (1 if x["short_desc"] else 0),
        reverse=True,
    )

    print(f"Found {len(incomplete)} yogas needing enhancement:\n")

    for i, y in enumerate(incomplete, 1):
        print(f"{i}. {y['name']} ({y['system']})")
        if y["missing_required"]:
            print(f"   Missing Required: {', '.join(y['missing_required'])}")
        if y["short_desc"]:
            print(f"   Description too short: {y['desc_length']} chars")
        print()

    print(f"\nTotal: {len(incomplete)} yogas need enhancement")
    print(f"Complete: {len(yogas) - len(incomplete)} yogas are already detailed")


if __name__ == "__main__":
    main()
