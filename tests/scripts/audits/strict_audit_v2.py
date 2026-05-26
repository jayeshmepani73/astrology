import json


def strict_audit_v2():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    allowed_keywords = [
        "BPHS",
        "Brihat Parashara",
        "Parashara",
        "Jaimini",
        "Upadesa Sutras",
        "Upadesha Sutras",
        "Garga",
        "Nadi",
        "Agastya",
        "Angirasa",
        "Atri",
        "Bharadvaja",
        "Bhrigu",
        "Bhargava",
        "Gautama",
        "Jamadagni",
        "Kakabhushundi",
        "Kaushika",
        "Vishwamitra",
        "Kratu",
        "Pulastya",
        "Shuka",
        "Valmiki",
        "Vasistha",
        "Vyasa",
        "Kashyapa",
        "Saptarishi",
        "Narada",
        "Markandeya",
        "Kapila",
        "Saptaṛṣi",
    ]

    compliant = []
    non_compliant = []  # Has source, but not allowed
    unknown = []  # No source text found

    for y in data["yogas"]:
        sources = y.get("sources", [])
        desc = y.get("description", "")

        # Check explicit sources first
        found_allowed = False
        found_disallowed = False
        disallowed_names = []

        for s in sources:
            text = s.get("text", "")
            if any(k.lower() in text.lower() for k in allowed_keywords):
                found_allowed = True
            else:
                found_disallowed = True
                disallowed_names.append(text)

        # If no explicit source, check description for allowed sources ONLY
        if not sources and not found_allowed:
            if any(k.lower() in desc.lower() for k in allowed_keywords):
                found_allowed = True

        # Classification Logic
        if found_allowed:
            # Even if it has disallowed sources, if it cites an Allowed one, STRICTLY speaking it might be okay,
            # BUT user said "only these allowed list".
            # So if it cites "Phaladeepika", it's contaminated.
            if found_disallowed:
                non_compliant.append(
                    {
                        "name": y["name"],
                        "reason": f"Mixed Sources: {disallowed_names} (besides Allowed)",
                        "status": "Contaminated",
                    }
                )
            else:
                compliant.append(y["name"])
        elif found_disallowed:
            non_compliant.append(
                {
                    "name": y["name"],
                    "reason": f"Disallowed Source: {disallowed_names}",
                    "status": "Invalid Source",
                }
            )
        else:
            unknown.append(
                {
                    "name": y["name"],
                    "reason": "No Source Cited",
                    "status": "Missing Citation",
                }
            )

    print(f"Total Yogas: {len(data['yogas'])}")
    print(f"Compliant: {len(compliant)}")
    print(f"Non-Compliant/Contaminated: {len(non_compliant)}")
    print(f"Unknown/Missing Citation: {len(unknown)}")

    with open("tests/docs/strict_audit_v2_report.txt", "w", encoding="utf-8") as f:
        f.write("STRICT SOURCE AUDIT V2 (User Rule: Only BPHS, Jaimini, Garga, Nadi)\n")
        f.write("=================================================================\n\n")

        if non_compliant:
            f.write(f"### NON-COMPLIANT / CONTAMINATED ({len(non_compliant)})\n")
            for item in non_compliant:
                f.write(f"- {item['name']}: {item['reason']}\n")
            f.write("\n")

        if unknown:
            f.write(f"### MISSING CITATION ({len(unknown)})\n")
            for item in unknown:
                f.write(f"- {item['name']}\n")
            f.write("\n")

        f.write(f"### COMPLIANT ({len(compliant)})\n")
        f.write(", ".join(compliant))

    print("Report saved to tests/docs/strict_audit_v2_report.txt")


if __name__ == "__main__":
    strict_audit_v2()
