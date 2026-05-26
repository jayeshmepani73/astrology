import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# RESTORE RICH CONTENT FOR DHENU AND CHAMARA
# Using the "Old" definitions provided by the user which are superior.

updates = [
    {
        "name": "Dhenu Yoga",
        "category": "Named",
        "system": "Parashara",
        "description": "Dhenu Yoga ('Cow' - symbol of prosperity) is a wealth-granting yoga from BPHS, formed when: (1) Natural benefic planets occupy or aspect the 2nd house (house of wealth/speech); AND (2) The lord of the 2nd house is strong, placed in a Kendra or Trikona, in its own sign/exaltation, unafflicted, and not combust. Named after the wish-fulfilling cow (Kamadhenu), it grants abundant material blessings. **Formation Logic**: 2nd house must have benefic influence AND 2nd lord must be strong and well-placed. Both conditions required. **Effects per BPHS**: The native is blessed with immense wealth; acquires gold, grains, precious stones, and material riches; may achieve royal status or significant influential position; leads a luxurious lifestyle; commands respect in community; family harmony and prosperity; endowed with eloquent, sweet speech. **Context**: A powerful Dhana (wealth) yoga combining 2nd house benefic influence with strong 2nd lord - the 'cow of plenty' that continuously provides.",
        "rule": "Benefics occupy/aspect 2nd house AND 2nd lord is strong (own sign/exaltation, in Kendra/Trikona, unafflicted, not combust). Both conditions required. Named after Kamadhenu - wish-fulfilling cow.",
        "aliases": ["Dhenu", "Dhenu Yoga"],
        "sources": [
            {
                "system": "Parashara",
                "text": "Brihat Parashara Hora Shastra",
                "chapter": "34",
            }
        ],
        "cancellation_rules": [
            "Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).",
            "If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).",
        ],
        "strength_conditions": [
            "Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).",
            "Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).",
            "Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.",
        ],
    },
    {
        "name": "Chamara Yoga",
        "category": "Named",  # Aligning category to match previous or "Named"
        "system": "Parashara",
        "description": "Chamara Yoga ('Royal Whisk/Fly-whisk') is a powerful Raja yoga from BPHS, indicating royal status and scholarly excellence. **Formation Options**: (1) Lagna Lord EXALTED in a Kendra (1/4/7/10) AND aspected by Jupiter; OR (2) Two benefic planets occupy the Lagna, 7th, 9th, or 10th house. The Chamara (royal whisk) was carried behind kings as a symbol of authority. **Effects per BPHS**: The native is like royalty or highly respected by rulers and authorities; long-lived with good health; scholarly and learned in various subjects; eloquent in speech and writing; skilled in multiple arts and disciplines; achieves name, fame, and riches; attains high social and official status; strong administrative abilities; intellectual brilliance; exhibits self-control, discipline, and helpful nature; makes wise decisions; courageous and determined; optimistic outlook; children bring pride. **Caution**: Effects diminish if Jupiter is weak or afflicted. **Context**: The Chamara was the ultimate symbol of royalty in ancient India - this yoga grants qualities worthy of such royal treatment.",
        "rule": "Forms if ANY condition met: (1) Lagna Lord EXALTED in Kendra AND Aspected by Jupiter; (2) Two Benefics occupy Lagna, 7th, 9th, or 10th House. Named after royal whisk - grants scholarly excellence and royal status.",
        "aliases": ["Chamara", "Chamar Yoga"],
        "sources": [
            {
                "system": "Parashara",
                "text": "Brihat Parashara Hora Shastra",
                "chapter": "34",
            }
        ],
        "cancellation_rules": [
            "Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).",
            "If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).",
        ],
        "strength_conditions": [
            "Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).",
            "Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).",
            "Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.",
        ],
    },
]

# Apply updates safely (Modify exist vs Append)
for new_obj in updates:
    target_name = new_obj["name"]
    found = False

    # 1. Exact Match Update
    for i, y in enumerate(data["yogas"]):
        if y["name"] == target_name:
            data["yogas"][i] = new_obj  # Full Replace with Rich content
            print(f"Restored Rich Content for: {target_name}")
            found = True
            break

    # 2. Name Variation Match (e.g. if file has 'Dhenu' instead of 'Dhenu Yoga')
    if not found:
        root_name = target_name.replace(" Yoga", "")
        for i, y in enumerate(data["yogas"]):
            if y["name"] == root_name:
                # Rename and Update
                print(f"Upgrading {y['name']} to {target_name} with Rich Content")
                data["yogas"][i] = new_obj
                found = True
                break

    if not found:
        print(f"Adding New (Should not happen if we cleaned up): {target_name}")
        data["yogas"].append(new_obj)

with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
