import json


def verify_batch14():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    targets = [
        "Adhi Yoga",
        "Gaja-Kesari",
        "Kemadruma Yoga",
        "Mahabhagya",
        "Neechabhanga",
        "Sanyasa Yoga",
        "Vanchana Chora Bheethi",
        "Harihara Brahma Yoga",
        "Kurma Yoga",
        "Matsya Yoga",
    ]

    found_count = 0
    for name in targets:
        y = next((item for item in data["yogas"] if item["name"] == name), None)
        if y:
            desc = y.get("description", "")
            has_context = "Context" in desc
            has_logic = "Formation Logic" in desc
            length = len(desc)
            print(
                f"{name}: Found=YES, Len={length}, Logic={has_logic}, Context={has_context}"
            )
            found_count += 1
        else:
            print(f"{name}: Found=NO")

    print(f"Total Verified: {found_count}/{len(targets)}")


if __name__ == "__main__":
    verify_batch14()
