import json


def fix_strict_final():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    # List of names to DELETE (Not authentic to 4 sources)
    to_delete = [
        "Damini Yoga",
        "Rajalakshana",
        "Chatussagara",
        "Chatussagara (Kamal Yoga)",
    ]

    # Target updates
    updates = {
        "Sarada Yoga": {"sources": [{"text": "BPHS", "chapter": "Raja Yogas"}]},
        "Manipravala": {
            "sources": [{"text": "Jaimini Upadesa Sutras", "chapter": "Raja Yogas"}]
        },
        "Kamala": {
            "aliases": ["Chatussagara Yoga", "Kamal Yoga"]
        },  # Merge Chatussagara here
    }

    final_yogas = []

    deleted_count = 0
    updated_count = 0

    for y in data["yogas"]:
        name = y["name"]

        # Check deletion
        if name in to_delete or any(
            d in name for d in to_delete if len(d) > 5 and d == name
        ):
            # Strict equality for short names, substring for long?
            # Actually Chatussagara might have been renamed to "Chatussagara (Kamal Yoga)" in memory or prev file?
            # Let's check strict match or close match.
            deleted_count += 1
            print(f"DELETING: {name}")
            continue

        # Check updates through dictionary
        if name in updates:
            upd = updates[name]
            if "sources" in upd:
                y["sources"] = upd["sources"]
            if "aliases" in upd:
                curr = set(y.get("aliases", []))
                curr.update(upd["aliases"])
                y["aliases"] = list(curr)
            updated_count += 1
            print(f"UPDATING: {name}")

        # Specific check for Kamala to ensure it catches the merge
        if "Kamala" == name:
            curr = set(y.get("aliases", []))
            curr.add("Chatussagara Yoga")
            y["aliases"] = list(curr)
            print("MERGED: Chatussagara into Kamala")

        final_yogas.append(y)

    data["yogas"] = final_yogas

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Deleted: {deleted_count}, Updated: {updated_count}")
    print(f"Total Remaining: {len(data['yogas'])}")

    # Re-run Audit
    import strict_audit_v2

    strict_audit_v2.strict_audit_v2()


if __name__ == "__main__":
    fix_strict_final()
