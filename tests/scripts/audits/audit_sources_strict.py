import json


def audit_sources_strict():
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
    ]

    non_compliant = []

    for y in data["yogas"]:
        has_allowed_source = False
        source_texts = []

        # Check 'sources' list
        if "sources" in y:
            for s in y["sources"]:
                text = s.get("text", "")
                source_texts.append(text)
                if any(k.lower() in text.lower() for k in allowed_keywords):
                    has_allowed_source = True

        # Also check 'description' for citations if sources list implies generic
        desc = y.get("description", "")
        if not has_allowed_source:
            if any(k.lower() in desc.lower() for k in allowed_keywords):
                has_allowed_source = True
                source_texts.append("(Found in Description)")

        if not has_allowed_source:
            non_compliant.append(
                {
                    "name": y["name"],
                    "cited_sources": source_texts,
                    "description_snippet": desc[:50],
                }
            )

    print(f"Total Yogas: {len(data['yogas'])}")
    print(f"Non-Compliant Yogas: {len(non_compliant)}")

    with open("tests/docs/source_audit_report.txt", "w", encoding="utf-8") as f:
        f.write("STRICT SOURCE AUDIT REPORT\n")
        f.write("Allowed: BPHS, Jaimini, Garga, Nadi\n")
        f.write(f"Non-Compliant Count: {len(non_compliant)}\n\n")

        for item in non_compliant:
            f.write(f"Name: {item['name']}\n")
            f.write(f"Sources: {item['cited_sources']}\n")
            f.write("-" * 40 + "\n")

    print("Report saved to tests/docs/source_audit_report.txt")


if __name__ == "__main__":
    audit_sources_strict()
