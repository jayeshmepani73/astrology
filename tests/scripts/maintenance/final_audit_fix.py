import json


def final_audit_fix():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    # STRICT DELETE LIST (Phaladeepika/Later authors)
    # Removing Saraswati, Gauri, Bharathi, Kalanidhi if present.
    to_delete = [
        "Saraswati Yoga",
        "Saraswati Yoga (Nadi)",
        "Gauri Yoga",
        "Bharathi Yoga",
        "Kalanidhi Yoga",
        "Akhanda Samrajya",
    ]

    # UPDATE LIST (Ensure BPHS definition)
    # Srinatha: BPHS Ch 36/37? (Definition: 7L Exalted in 10, 10L+9L)
    # Amala: BPHS (Benefic in 10th)

    bphs_srinatha_rule = (
        "Lord of 7th exalted in 10th, and Lord of 10th with Lord of 9th."
    )
    bphs_srinatha_desc = "Srinatha Yoga is a Raja Yoga described in BPHS. **Formation Logic**: The partner/spouse lord (7th) attains highest dignity (Exaltation) in the house of Karma (10th), while the Karma lord joins the Dharma lord (9th). **Effects**: The native attains a position equal to Indra, is universally praised, and bears marks of Vishnu (Srinatha)."

    clean_yogas = []
    deleted_names = []

    for y in data["yogas"]:
        name = y["name"]

        # DELETE CHECK
        if name in to_delete:
            deleted_names.append(name)
            continue

        # SRINATHA UPDATE
        if "Srinatha" in name:
            y["rule"] = bphs_srinatha_rule
            y["description"] = bphs_srinatha_desc
            y["sources"] = [{"text": "BPHS", "chapter": "Raja Yogas"}]
            print(f"UPDATED: {name} -> BPHS Version")

        # AMALA UPDATE
        if "Amala" in name and "Kamala" not in name:  # Distinguish from Kamala
            y["sources"] = [{"text": "BPHS", "chapter": "Effects of 10th House"}]
            # Ensure description mentions BPHS
            if "BPHS" not in y["description"]:
                y["description"] += " Mentioned in BPHS (Amala)."

        clean_yogas.append(y)

    data["yogas"] = clean_yogas

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"DELETED: {len(deleted_names)} ({deleted_names})")
    print(f"TOTAL REMAINING: {len(data['yogas'])}")


if __name__ == "__main__":
    final_audit_fix()
