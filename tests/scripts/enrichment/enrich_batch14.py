import json


def enrich_batch14():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    updates = [
        {
            "name": "Adhi Yoga",
            "rule": "Benefics (Mercury, Jupiter, Venus) in 6th, 7th, and 8th houses from Lagna (Lagnadhi) or Moon (Chandradhi).",
            "description": "Adhi Yoga ('Added' or 'Surplus') is a powerful configuration described in BPHS and other classics. **Formation Logic**: It forms when benefic planets occupy the 6th, 7th, and 8th houses from a reference point (Lagna or Moon). (1) **Chandradhi**: From Moon - lends mental strength and prosperity. (2) **Lagnadhi**: From Ascendant - lends status and executive power. The strength depends on how many benefics are involved (3 is best, then 2, then 1). **Effects**: The native becomes a king, minister, or army chief; defeats enemies (6th house effect); enjoys happiness and relationships (7th house effect); and has longevity and freedom from accidents (8th house effect). They are fearless, wealthy, and healthy. **Context**: These houses (6/7/8) are critical for interacting with the world. Benefics here smooth out conflicts, partnerships, and sudden events.",
            "aliases": ["Chandradhi Yoga", "Lagnadhi Yoga"],
        },
        {
            "name": "Gaja-Kesari Yoga",
            "rule": "Jupiter in a Kendra (1/4/7/10) from the Moon. (Ideally aspected by/associated with Benefics, not afflicted).",
            "description": "Gaja-Kesari Yoga ('Elephant-Lion') is one of the most famous auspicious yogas in BPHS. **Formation Logic**: Jupiter (Wisdom/Expansion) is angular to the Moon (Mind/Public). This places the planet of divine grace in a position of power relative to the native's consciousness. **Effects**: The native is overpowering like a lion and dignified like an elephant; destroys enemies; is wealthy, intelligent, prudent, and recognized by the state; communicates eloquently; and enjoys lasting fame. **Context**: Combines the magnitude of the Elephant (Gaja) with the prowess of the Lion (Kesari). A strong Gaja-Kesari ensures the person is never ignored.",
            "aliases": ["Gajakesari Yoga"],
        },
        {
            "name": "Kemadruma Yoga",
            "rule": "No planets (except Sun/Rahu/Ketu) in 2nd and 12th houses from Moon AND No planets in Kendra from Moon (Bhanga condition absent).",
            "description": "Kemadruma Yoga ('Tree of Misfortune') is a dreaded lunar combination. **Formation Logic**: The Moon is isolated, having no support in the flanking houses (2nd and 12th) and no support in the angles (Kendras). This leaves the mind (Moon) unsupported and lonely. **Effects**: The native feels intense loneliness, lack of support, and mental anguish; may suffer poverty, reliance on others, and constant struggle regardless of other yogas. However, if cancelled (Kemadruma Bhanga), it can lead to great rise after struggle. **Context**: The Moon represents the psyche; without planetary interaction, the psyche collapses into itself.",
            "aliases": ["Kemadruma Dosha"],
        },
        {
            "name": "Mahabhagya Yoga",
            "rule": "For Males: Day Birth + Sun/Moon/Lagna in Odd Signs. For Females: Night Birth + Sun/Moon/Lagna in Even Signs.",
            "description": "Mahabhagya Yoga ('Great Fortune') is a rare alignment of polarity. **Formation Logic**: It harmonizes the gender of the native with the celestial factors. (1) **Male**: Born during Day (Sun's time), with Sun (Male), Moon, and Lagna all in Odd (Male) signs. (2) **Female**: Born during Night (Moon's time), with Sun, Moon, and Lagna all in Even (Female) signs. **Effects**: The native is immensely fortunate, blessed with wealth, character, and happiness; gives pleasure to others; rises to high status; and has the favor of destiny. **Context**: Represents the perfect alignment of the individual's nature with cosmic rhythms.",
            "aliases": [],
        },
        {
            "name": "Neechabhanga Raja Yoga",
            "rule": "A debilitated planet's dispositor (or exaltation lord) is in Kendra from Lagna or Moon. (Standard cancellation).",
            "description": "Neechabhanga Raja Yoga ('Cancellation of Debilitation') converts a weakness into a massive strength. **Formation Logic**: A planet is debilitated, but its deficiency is corrected by a strong support system. Common Cancellation: The lord of the sign where the planet is debilitated (or the lord of its exaltation sign) is placed in a Kendra from Lagna or Moon. **Effects**: The native rises from a low position to a high status; achieves success after initial failures; becomes a ruler or equal to one; and possesses resilience. The initial debilitation teaches humility or struggle, which becomes the foundation for later power. **Context**: 'Bhanga' means breaking; the debilitation is broken and replaced with Rajayoga.",
            "aliases": ["Neecha Bhanga Raja Yoga"],
        },
        {
            "name": "Sanyasa Yoga",
            "rule": "Four or more strong planets conjoined in a single house (excluding faint/combust planets).",
            "description": "Sanyasa Yoga (or Pravrajya Yoga) indicates renunciation of worldly life. **Formation Logic**: When 4 or more planets congregate in one house, the focus of life becomes intensely concentrated in one area, often leading to detachment from norm. The strongest of the conjoined planets determines the *type* of spiritual path or asceticism (e.g., Sun: high spiritual peaks; Saturn: strict austerity). **Effects**: The native may renounce the world, becoming a monk, ascetic, or highly spiritual person; attains liberation or deep philosophical understanding; is respected but detached from family/materials. **Context**: Occurs in the charts of saints and spiritual leaders (like Buddha).",
            "aliases": ["Pravrajya Yoga"],
        },
        {
            "name": "Vanchana Chora Bheethi Yoga",
            "rule": "Malefic in Lagna with Gulika in Trikona OR Lagna Lord with Rahu/Saturn/Ketu OR Gulika with Kendra/Trikona Lord.",
            "description": "Vanchana Chora Bheethi Yoga ('Fear of Deception and Theft') is a specific Arishta Yoga. **Formation Logic**: Signifies inherent vulnerability to loss. Forms if: (1) Ascendant has a Malefic and Gulika is in 5th/9th. (2) Ascendant Lord is with Rahu/Ketu/Saturn. (3) Gulika is with lords of angles/trines. **Effects**: The native constantly fears theft, deception, or fraud; may actually suffer material losses through swindling; tends to be suspicious and anxious regarding possessions. **Context**: Highlights the psychological state of insecurity as well as material vulnerability.",
            "aliases": [],
        },
        {
            "name": "Harihara Brahma Yoga",
            "description": "Harihara Brahma Yoga is a composite 'super-yoga' described in BPHS (Chapter 36). **Formation Logic**: Comprises three subsidiary yogas: (1) **Hari**: Benefics in 2/8/12 from 2nd Lord. (2) **Hara**: Benefics in 4/8/9 from 7th Lord. (3) **Brahma**: Benefics in 4/10/11 from Lagna Lord. **Effects**: Supreme knowledge and power over the three worlds. **Context**: Combines the powers of Vishnu (Sustenance), Shiva (Transformation), and Brahma (Creation).",
            "rule": "Benefics in 2/8/12 from 2nd Lord (Hari) OR Benefics in 4/8/9 from 7th Lord (Hara) OR Benefics in 4/10/11 from Lagna Lord (Brahma).",
        },
        {
            "name": "Kurma Yoga",
            "description": "Kurma Yoga ('Tortoise') is an Akriti Nabhasa Yoga from BPHS (Chapter 35). **Formation Logic**: Benefics occupy 5th, 6th, and 7th houses in strong dignity; OR Malefics in 1/3/11. **Effects**: Stable, famous, happy, helpful, and righteous resident of their homeland. **Context**: Represents the stability and withdrawal capabilities of the Tortoise (Kurma Avatar).",
            "rule": "Benefics in 5th, 6th, and 7th Houses occuping Own/Exaltation/Friendly Signs. (Alternate: Malefics in 1/3/11).",
        },
        {
            "name": "Matsya Yoga",
            "description": "Matsya Yoga ('Fish') is an Akriti Nabhasa Yoga strictly defined in BPHS (Chapter 35). **Formation Logic**: Benefics in Lagna/9th, Malefics in 4th/8th, Mixed in 5th. **Effects**: Deep knowledge (Astrologer), virtuous, famous, navigates life's ocean skillfully. **Context**: Planetary shape looks like a Fish; linked to Matsya Avatar (Savior of Knowledge).",
            "rule": "Benefics in Lagna and 9th House AND Malefics in 4th and 8th Houses AND Mixed planets in 5th House.",
        },
    ]

    count = 0
    names = [y["name"] for y in data["yogas"]]

    for item in updates:
        target = item["name"]
        found = False

        # Fuzzy match for existing
        for i, y in enumerate(data["yogas"]):
            if y["name"] == target or target in y["name"] or y["name"] in target:
                # Be careful with fuzzy matching (e.g. Adhi vs Lagnadhi)
                if target == "Adhi Yoga" and "Chandradhi" in y["name"]:
                    continue  # Skip specific variants if updating general
                if target == "Adhi Yoga" and "Lagnadhi" in y["name"]:
                    continue

                # Exact name match preferred or close match
                if y["name"] == target:
                    data["yogas"][i]["rule"] = item["rule"]
                    data["yogas"][i]["description"] = item["description"]
                    if item.get("aliases"):
                        data["yogas"][i]["aliases"] = list(
                            set(data["yogas"][i].get("aliases", []) + item["aliases"])
                        )
                    print(f"ENRICHED: {y['name']}")
                    found = True
                    count += 1
                    break

        if not found:
            print(f"WARNING: {target} not found for enrichment.")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Batch 14 Enriched: {count} yogas.")


if __name__ == "__main__":
    enrich_batch14()
