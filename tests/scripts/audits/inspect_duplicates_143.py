import json


def inspect():
    with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
        data = json.load(f)

    targets = [
        "Amala",
        "Kamala",
        "Brahma",
        "Virinchi",
        "Shoola",
        "Soola",
        "Veena",
        "Vallaki",
        "Hala",
        "Khala",
        "Hara",
        "Srikantha",
        "Kahala",
        "Khadaga",
        "Khadga",
        "Sara",
        "Sarpa",
        "Padargala",
        "Tripadargala",
        "Jaimini Rajayoga",
    ]

    found = []
    for y in data["yogas"]:
        if any(t in y["name"] for t in targets):
            found.append(y)

    found.sort(key=lambda x: x["name"])

    with open("duplicates_inspection.txt", "w", encoding="utf-8") as outfile:
        outfile.write(f"Found {len(found)} entries matching targets.\n")
        for y in found:
            outfile.write(f"\nNAME: {y['name']}\n")
            outfile.write(f"RULE: {y['rule']}\n")
            outfile.write(f"DESC: {y['description'][:100]}...\n")


if __name__ == "__main__":
    inspect()
