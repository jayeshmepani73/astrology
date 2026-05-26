import json


def enrich_batch13_part2():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    # 1. ADD AMSAVATARA (New Entry)
    amsavatara = {
        "name": "Amsavatara Yoga",
        "category": "Named",
        "rule": "Venus and Jupiter in Kendra (1/4/7/10) AND Saturn Exalted in Kendra (Libra) AND Movable Lagna (Aries/Cancer/Libra/Capricorn).",
        "description": "Amsavatara Yoga ('Incarnation of a Portion of God') is a rare and powerful yoga described in BPHS (Chapter 35/36). It forms when Venus and Jupiter are in Kendra houses, while Saturn is exalted in a Kendra house, and the Ascendant is a Movable sign. **Formation Logic**: Combines the wisdom of Jupiter, the luxury/arts of Venus, and the disciplined power of Exalted Saturn (Shasha Yoga component) in a dynamic Movable Lagna. **Effects**: The native is said to be an unsullied scholar, an equal to a ruler, fond of pleasures but with controlled passions, highly intelligent, and knowledgeable in scriptures (Vedanta). They possess executive power and artistic sensitivity. **Context**: Represents a high-level incarnation of divine qualities - mixing enjoyment (Venus) with wisdom (Jupiter) and authority (Saturn).",
        "aliases": ["Amshavatara", "Amsavatara"],
        "system": "Parashara",
        "sources": [{"text": "BPHS", "chapter": "35/36"}],
    }

    # Check if exists
    if not any(y["name"] == "Amsavatara Yoga" for y in data["yogas"]):
        data["yogas"].append(amsavatara)
        print("ADDED: Amsavatara Yoga")

    # 2. ENRICH DEVENDRA
    devendra_desc = (
        "Devendra Yoga is a superior Raja Yoga described in BPHS/various classics, named after the King of Gods (Indra). "
        "**Formation Logic**: It requires specific Parivartana (Exchange) combinations in a Fixed Lagna (Taurus/Leo/Scorpio/Aquarius): "
        "(1) Exchange between Lagna Lord and 11th Lord. (2) Exchange between 2nd Lord and 10th Lord. "
        "**Effects**: The native becomes a ruler of men, comparable to Indra; possesses immense wealth (2nd/11th connection); enjoys a high reputation; "
        "commands vast resources; is beautiful or attractive; and has a regal demeanor. It creates a powerful link between Self (1st), Gains (11th), Wealth (2nd), and Career (10th). "
        "**Context**: Indra is the deity of thunder, rain, and the heavens, symbolizing supreme sovereignty."
    )
    devendra_rule = "Fixed Lagna (Fixed Signs) AND Exchange between Lagna/11th Lords AND Exchange between 2nd/10th Lords."

    # 3. ENRICH MAKUTA
    makuta_desc = (
        "Makuta Yoga ('Crown') is a powerful leadership yoga mentioned in classics like '300 Important Combinations' and grounded in BPHS principles. "
        "**Formation Logic**: A complex chain: (1) Jupiter is in the 9th house from the 9th Lord. (2) A Benefic planet is in the 9th house from Jupiter. (3) Saturn is in the 10th House. "
        "**Effects**: The native becomes a king or a powerful head of a region/group (traditionally 'lord of forest tribes' or hunters, implying unconventional or self-made authority); "
        "possesses a strong, sometimes ruthless will; commands obedience; is victorious over enemies; and achieves high status. "
        "**Context**: The 'Crown' symbolism indicates sovereign authority, often achieved through personal might (Saturn in 10th) and fortune (Jupiter/9th house linkage)."
    )
    makuta_rule = "Jupiter in 9th from 9th Lord AND Benefic in 9th from Jupiter AND Saturn in 10th House."

    # 4. ENRICH CHANDIKA (Specific Raman/Classic Definition)
    chandika_desc = (
        "Chandika Yoga is a fierce and powerful yoga named after the Goddess Chandika (a form of Durga). "
        "**Formation Logic**: (1) Fixed Lagna. (2) 6th Lord aspects the Lagna. (3) Sun is conjunct the lords of the Navamshas occupied by the 6th Lord and 9th Lord. "
        "**Effects**: The native is aggressive, charitable, wealthy, famous, and long-lived; attains power through overcoming enemies and obstacles; "
        "possesses a commanding, clear, and sometimes fierce intellect. Often linked to military or political leadership involving conflict. "
        "**Context**: Chandika represents the power to destroy negativity and enemies, granting victory through struggle."
    )
    chandika_rule = "Fixed Lagna AND 6th Lord aspects Lagna AND Sun conjunct Lords of Navamshas occupied by 6th and 9th Lords."

    updates = [
        {"name": "Devendra Yoga", "rule": devendra_rule, "desc": devendra_desc},
        {"name": "Makuta Yoga", "rule": makuta_rule, "desc": makuta_desc},
        {"name": "Chandika Yoga", "rule": chandika_rule, "desc": chandika_desc},
    ]

    for item in updates:
        target = item["name"]
        found = False
        for y in data["yogas"]:
            if y["name"] == target:
                y["rule"] = item["rule"]
                y["description"] = item["desc"]
                print(f"ENRICHED: {target}")
                found = True
                break
        if not found:
            print(
                f"WARNING: {target} not found (will not add automatically, verify spelling)."
            )

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    enrich_batch13_part2()
