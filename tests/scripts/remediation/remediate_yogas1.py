import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

file_path = "tests/data/yogas_merged_comprehensive.json"


def remediate():
    with open(file_path) as f:
        data = json.load(f)

    yogas = data.get("yogas", [])

    # 1. Deduplicate / Cleanup
    # Map to keep track of names we've seen to handle duplicates
    processed_yogas = []
    seen_names = set()

    # Names to merge/normalize
    merge_map = {
        "Shrinath": "Srinatha",
        "Paasa": "Pasha",
        "Paasha": "Pasha",
        "Dhurdhua Yoga": "Durudhara",
        "Duradhura Yoga": "Durudhara",
        "Chamar Yoga": "Chamara",
        "Chamara Yoga": "Chamara",
        "Sarpa Dosha": "Sarpa Yoga (Nabhasa)",  # Rename to avoid confusion with Dosha
    }

    # We will rebuild the list, favoring the valid ones
    for yoga in yogas:
        name = yoga.get("name")

        # Normalize name
        if name in merge_map:
            name = merge_map[name]
            yoga["name"] = name

        # Specific definition fixes
        if name == "Dharma-Karmadhipati":
            yoga["rule"] = (
                "Conjunction, mutual aspect, or exchange between the Lord of the 9th (Dharma) and Lord of the 10th (Karma)."
            )
            yoga["description"] = (
                "A specific and powerful Raja Yoga formed by the relationship between the 9th Lord (Dharma/Luck) and 10th Lord (Karma/Action). It represents the perfect union of destiny and effort."
            )

        if name == "Asubha Yoga":
            yoga["rule"] = (
                "Malefic planet in the Lagna (Ascendant) OR Malefics in both 12th and 2nd houses."
            )
            yoga["description"] = (
                "Asubha Yoga is formed when a malefic planet occupies the Ascendant, or when both the 12th and 2nd houses are occupied by malefics. It indicates a person who may be lustful, sinful, or inclined towards unethical deeds."
            )

        if name == "Tripadargala":
            # Fix rule to limit duplicate with Padargala
            yoga["rule"] = (
                "Yogada aspected by benefic Argalas, specifically involving a Fixed Sign Yogada."
            )
            yoga["description"] = (
                "A specific Jaimini Raja Yoga where a Yogada in a Fixed sign receives benefic Argalas, giving firm and lasting success."
            )

        if name == "Durudhara Yoga":
            yoga["name"] = "Durudhara"  # Normalize

        # Deduplication check
        if yoga["name"] in seen_names:
            print(f"Skipping duplicate: {yoga['name']}")
            continue

        # Keep valid
        processed_yogas.append(yoga)
        seen_names.add(yoga["name"])

    print(f"Count after dedupe: {len(processed_yogas)}")

    # 2. Add New Nadi Yogas (Sage Bhrigu / BNN)
    new_nadi_yogas = [
        {
            "name": "Prasiddhi Yoga",
            "category": "Named",
            "system": "Nadi",
            "description": "Prasiddhi Yoga ('Fame/Popularity') is a significant Bhrigu Nadi combination formed by the conjunction of Jupiter and Sun. In Nadi astrology, Jupiter represents the 'Jiva' (soul/self) and Sun represents 'Atma', royalty, and fame. Their combination grants the native widespread recognition, social status, and a respectable reputation. It signifies a person who shines in their field, often favored by government or authority figures. Effects include public honor, leadership roles, and a charismatic presence that attracts others.",
            "rule": "Conjunction of Jupiter and Sun.",
            "nadi_attribution": {"sage": "Bhrigu", "tradition": "Bhrigu Nadi"},
            "aliases": ["Prasiddhi", "Popularity Yoga"],
        },
        {
            "name": "Sanjeevani Yoga",
            "category": "Named",
            "system": "Nadi",
            "description": "Sanjeevani Yoga is a highly auspicious Bhrigu Nadi combination involving Jupiter (Jiva) and Venus (Shukra/Sanjeevani Vidya). It bestows immense vitality, life force, and the ability to recover from severe illnesses or crises. Venus holds the secret of immortality (Mrita Sanjeevani) in mythology. This yoga indicates a native with a charming personality, long life, and latent healing powers or medical aptitude. They often enjoy luxury ('Golden Spoon') and spiritual protection.",
            "rule": "Conjunction of Jupiter and Venus.",
            "nadi_attribution": {"sage": "Bhrigu", "tradition": "Bhrigu Nadi/BNN"},
            "aliases": ["Sanjeevani"],
        },
        {
            "name": "Guru Gangadhara Yoga",
            "category": "Named",
            "system": "Nadi",
            "description": "Guru Gangadhara Yoga is a spiritual combination in Bhrigu Nandi Nadi formed by Saturn, Moon, and Jupiter. 'Gangadhara' refers to Lord Shiva holding the Ganges (Moon) on his head. Saturn (Karma) meets Moon (Mind/Water) and Jupiter (Guru/Wisdom). This creates a person of deep philosophical wisdom, often a psychologist, counselor, or spiritual guide. They may have 'healing hands' and a destiny linked to serving others through knowledge and emotional support.",
            "rule": "Connection (Conjunction/Trine) of Saturn, Moon, and Jupiter.",
            "nadi_attribution": {"sage": "Bhrigu", "tradition": "Bhrigu Nandi Nadi"},
            "aliases": ["Guru Gangadhara"],
        },
        {
            "name": "Sivaraja Yoga",
            "category": "Named",
            "system": "Nadi",
            "description": "Sivaraja Yoga in Nadi astrology is a royal combination often associated with the 9th and 10th lords connection or specifically Jupiter-Sun influences in certain dignities. It confers authority similar to a king ('Raja') with spiritual backing ('Siva'). The native attains high command, administrative power, and favors from the state, balanced by a sense of dharma/righteousness.",
            "rule": "Jupiter aspecting Sun in friendly/exalted signs OR 9th/10th lord strong connection.",
            "nadi_attribution": {"sage": "Bhrigu", "tradition": "Bhrigu Nadi"},
            "aliases": ["Sivaraja", "Shiv Raj Yog"],
        },
        {
            "name": "Saraswati Yoga (Nadi)",
            "category": "Named",
            "system": "Nadi",
            "description": "Distinct from the Parashari version, the Nadi Saraswati Yoga is formed by the combination of Mercury (Intellect), Jupiter (Wisdom), and Venus (Arts/Refinement). This trinity of benefic planets bestows exceptional intelligence, scholarship, and artistic talent. The native is brilliant, eloquent, and successful in education or creative fields. Unlike Parashara which focuses on Kendras/Trikonas, Nadi looks at the direct blending of these planetary karakas.",
            "rule": "Conjunction of Mercury, Jupiter, and Venus.",
            "nadi_attribution": {"sage": "Bhrigu", "tradition": "Bhrigu Nandi Nadi"},
            "aliases": ["Saraswati (Nadi)"],
        },
    ]

    # 3. Add Jaimini Yogas
    new_jaimini_yogas = [
        {
            "name": "Vahan Yoga",
            "category": "Raja/Dhana",
            "system": "Jaimini",
            "description": "Vahan Yoga ('Vehicle/Luxury') in Jaimini Sutras is formed when the Moon and Venus are in mutual aspect or conjunction. Moon signifies comfort and Venus signifies luxury/vehicles. This combination is a specific variation of Jaimini Raja Yoga that promises happiness from vehicles, conveyances, and material comforts. The native enjoys a luxurious lifestyle and often possesses multiple high-quality vehicles.",
            "rule": "Moon and Venus in mutual aspect or conjunction.",
            "sources": [
                {
                    "system": "Jaimini",
                    "text": "Jaimini Sutras",
                    "chapter": "Unspecified",
                }
            ],
            "aliases": ["Chandra-Shukra Yoga"],
        }
    ]

    # 4. Add Parashara Missing
    new_parashara_yogas = [
        {
            "name": "Padma Yoga",
            "category": "Nabhasa (Akriti)",
            "system": "Parashara",
            "description": "Padma Yoga ('Lotus') is an Akriti Nabhasa Yoga formed when all planets occupy the four Kendra houses (1, 4, 7, 10). It is technically a Chatussagara Yoga but visually resembles a lotus. The native is incredibly famous, virtuous, and powerful, like a king. Their reputation spreads in all directions like the fragrance of a lotus.",
            "rule": "All planets in Kendras (1, 4, 7, 10).",
            "aliases": ["Padma", "Lotus Yoga"],
        },
        {
            "name": "Khala Yoga",
            "category": "Parivartana",
            "system": "Parashara",
            "description": "Khala Yoga is one of the Dainya Parivartana Yogas, formed by the exchange of signs between the Lord of the 3rd house and the Lord of a Kendra or Trikona. The native is fickle-minded, occasionally harsh in speech, and experiences fluctuating fortunes—sometimes rising high and sometimes falling. They possess courage but may use it impulsively.",
            "rule": "Exchange of signs between 3rd Lord and a Lord of Kendra/Trikona.",
            "aliases": ["Khala"],
        },
        {
            "name": "Maha Yoga",
            "category": "Parivartana",
            "system": "Parashara",
            "description": "Maha Yoga ('Great Union') is a powerful group of Parivartana Yogas formed by the mutual exchange of lords between auspicious houses (1, 2, 4, 5, 7, 9, 10, 11). There are 28 possible variations. These exchanges strengthen both houses involved, bestowing wealth, status, power, and happiness. The native is blessed with the qualities of the houses involved (e.g., 9th and 10th exchange grants Dharma-Karma Raja Yoga effects).",
            "rule": "Exchange of signs between lords of 1, 2, 4, 5, 7, 9, 10, 11.",
            "aliases": ["Maha Parivartana"],
        },
        {
            "name": "Subha Yoga",
            "category": "Nabhasa/Other",
            "system": "Parashara",
            "description": "Subha Yoga ('Auspicious') is formed when the Lagna contains a benefic, or when both the 2nd and 12th houses are occupied by benefics. The native is beautiful, eloquent, virtuous, and enjoys good fortune. It is the opposite of Asubha Yoga.",
            "rule": "Benefic in Lagna OR Benefics in 2nd and 12th.",
            "aliases": ["Subha"],
        },
        {
            "name": "Kalpadruma Yoga",
            "category": "Raja",
            "system": "Parashara",
            "description": "Kalpadruma Yoga ('Wish Fulfilment Tree') is a complex but powerful Raja Yoga. It involves a chain of dispositors starting from the Lagna Lord, then its dispositor, then that planet's dispositor in Rashi and Navamsha. If all these dispositors are strongly placed in Kendras/Trikonas or exalted, the native becomes a King, wealthy, pious, and war-loving.",
            "rule": "Lagnesh's dispositor, its dispositor, and that planet's Navamsha lord all in Kendra/Trikona/Exaltation.",
            "aliases": ["Kalpadruma", "Parijata"],
        },
        {
            "name": "Kurma Yoga",
            "category": "Named",
            "system": "Parashara",
            "description": "Kurma Yoga ('Tortoise') is formed when benefics occupy the 5th, 6th, and 7th houses in their own/exaltation/friendly signs, while malefics occupy the 1st, 3rd, and 11th houses in own/exaltation signs. The native is kingly, wealthy, grateful, happy, and helpful to others.",
            "rule": "Benefics in 5, 6, 7 (strong); Malefics in 1, 3, 11 (strong).",
            "aliases": ["Kurma"],
        },
    ]

    all_additions = new_nadi_yogas + new_jaimini_yogas + new_parashara_yogas

    # Verify duplicates in additions vs existing
    for add in all_additions:
        if add["name"] not in seen_names:
            processed_yogas.append(add)
            seen_names.add(add["name"])
        else:
            print(f"Skipping addition {add['name']}, already exists.")

    print(f"Final Count: {len(processed_yogas)}")

    # Sort by Name
    processed_yogas.sort(key=lambda x: x["name"])

    data["yogas"] = processed_yogas

    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)


if __name__ == "__main__":
    remediate()
