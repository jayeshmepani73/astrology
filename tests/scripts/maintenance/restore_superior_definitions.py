import json

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# HIGH RESOLUTION RESTORATION
# User provided exact "Old" (Superior) definitions. Re-applying them.

updates = [
    {
        "name": "Durudhara",
        "category": "Raja/Dhana",
        "system": "Parashara",
        "description": "Durudhara Yoga is a powerful Lunar yoga from BPHS, formed when planets (EXCEPT Sun, Rahu, Ketu) occupy BOTH the 2nd AND 12th houses from the Moon. This combines the effects of Sunapha (wealth/intellect from 2nd) and Anapha (spirituality/security from 12th), creating balanced support on both sides of the Moon. **Formation Logic**: At least one planet in 2nd from Moon AND at least one planet in 12th from Moon. Up to 180 different combinations possible depending on planets involved. **Effects per BPHS**: The native is charitable and generous; wealthy with material abundance; enjoys various pleasures of life; possesses conveyances and vehicles; commands servants and helpers; gains fame through eloquent speech, learning, and valor; experiences financial stability, mental strength, and emotional balance. **Benefic vs Malefic**: Benefic planets strengthen positive effects (financial security, emotional stability); malefic planets may introduce challenges (financial instability, mental disturbances). **Context**: The most complete of the three Lunar yogas - Moon is 'protected' on both sides, creating comprehensive life support.",
        "rule": "Planets in BOTH 2nd AND 12th houses from Moon. Combines Sunapha + Anapha effects. Sun, Rahu, Ketu excluded. Most complete Lunar yoga - balanced support.",
        "aliases": ["Dhurdhua Yoga"],
        "systems": ["Parashara"],
        "categories": ["Raja/Dhana"],
        "sources": [
            {
                "system": "Parashara",
                "text": "Brihat Parashara Hora Shastra",
                "chapter": "37",
            }
        ],
        "nadi_attribution": None,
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
        "category": "Lunar",
        "system": "Parashara",
        "name": "Hara Yoga",  # Ensure name matches current distinct entry 'Hara Yoga'
        "description": "Hara Yoga is another name for the Shiva component of Trimurti Yogas in BPHS. Named after Lord Shiva in his Hara (Destroyer of Ignorance) aspect, it forms when benefic planets occupy the 4th, 8th, and 9th houses from the 7th house lord. **Effects**: Energy and strength to achieve ambitious goals; exceptional courage and bravery; success in competitive endeavors, battles, and litigation; victory over adversaries; transformation through challenges; deep spiritual insight gained through difficulty; commanding presence and natural authority; high position in government, military, or competitive fields. This yoga emphasizes Shiva's role as the destroyer of illusion and ego, leading to spiritual awakening. When combined with Hari and Brahma yogas, it completes the Harihara Brahma Yoga for Trimurti-level blessings of creation, preservation, and transformation.",
        "rule": "Benefic planets in 4th, 8th, and 9th houses from the 7th Lord. Alternate name for Shiva component of Trimurti.",
        "aliases": ["Hara", "Hara (Trimurti)", "Shiva Yoga"],
        "systems": ["Parashara"],
        "categories": ["Lunar", "Raja/Dhana Yogas"],
        "sources": [
            {
                "system": "Parashara",
                "text": "Brihat Parashara Hora Shastra",
                "chapter": "36",
            }
        ],
        "nadi_attribution": None,
        "cancellation_rules": [
            "Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).",
            "If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).",
        ],
        "strength_conditions": [
            "Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).",
            "Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).",
            "Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.",
        ],
        "name_iast": "Hara",
        "name_sanskrit": "हर",
        "classification": {"group": "Trimurti-type (BPHS Ch 36)"},
    },
]

for new_obj in updates:
    target_name = new_obj["name"]
    found = False
    for i, y in enumerate(data["yogas"]):
        if y["name"] == target_name:
            # Overwrite completely with the superior object
            data["yogas"][i] = new_obj
            print(f"RESTORED FULL DEFINITION: {target_name}")
            found = True
            break

    if not found:
        # If logical name mismatch (Hara vs Hara Yoga), try fuzzy
        for i, y in enumerate(data["yogas"]):
            if (
                target_name.replace(" Yoga", "") in y["name"]
                or y["name"].replace(" Yoga", "") in target_name
            ):
                # Be careful not to match Srikantha
                if (
                    "Srikantha" not in y["name"] and "Durudhara" not in y["name"]
                    if target_name == "Hara Yoga"
                    else True
                ):
                    data["yogas"][i] = new_obj
                    print(
                        f"RESTORED FULL DEFINITION (Fuzzy): {target_name} -> Replaced {y['name']}"
                    )
                    found = True
                    break
        if not found:
            # Append if missing
            data["yogas"].append(new_obj)
            print(f"ADDED FULL DEFINITION: {target_name}")

with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
