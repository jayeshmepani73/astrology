import json


def enrich_batch15():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    updates = [
        # PANCHA MAHAPURUSHA YOGAS (BPHS Ch "Characteristics of Panca Mahapurusa")
        {
            "name": "Bhadra Yoga",
            "rule": "Mercury in Own Sign (Gemini/Virgo) or Exalted (Virgo) AND in a Kendra (1/4/7/10) from Lagna.",
            "description": "Bhadra Yoga ('The Blessed One') is one of the Pancha Mahapurusha Yogas, specifically dealing with Mercury. **Formation Logic**: Mercury must be extremely strong (Swakshetra or Ucca) and angular (Kendra). This places the planet of intellect at the forefront of the chart's structure. **Effects**: The native is physically strong, lion-like, distinctively intelligent, scholarly, and a masterful communicator; gifted in mathematics, commerce, and logic; and lives a long, prosperous life respected by the learned. **Context**: Represents the perfection of 'Intellect' (Buddhi).",
            "aliases": ["Bhadra Mahapurusha Yoga"],
        },
        {
            "name": "Hamsa Yoga",
            "rule": "Jupiter in Own Sign (Sagittarius/Pisces) or Exalted (Cancer) AND in a Kendra (1/4/7/10) from Lagna.",
            "description": "Hamsa Yoga ('The Swan') is the Pancha Mahapurusha Yoga of Jupiter. **Formation Logic**: Jupiter must be in high dignity (Own/Exalted) and in an Angle. This empowers the chart with divine wisdom and grace. **Effects**: The native is virtuous, handsome, scholarly, and spiritually inclined; acts like a king or a sage; possesses distinct physical marks (like lotus/conch on feet); and is blessed with a pure mind and righteous conduct. **Context**: The Swan (Hamsa) symbolizes the ability to separate milk from water (truth from illusion).",
            "aliases": ["Hamsa Mahapurusha Yoga", "Hansa Yoga"],
        },
        {
            "name": "Malavya Yoga",
            "rule": "Venus in Own Sign (Taurus/Libra) or Exalted (Pisces) AND in a Kendra (1/4/7/10) from Lagna.",
            "description": "Malavya Yoga is the Pancha Mahapurusha Yoga of Venus. **Formation Logic**: Venus must be strong (Own/Exalted) and angular. This floods the life with beauty, luxury, and sensory acumen. **Effects**: The native is graceful, wealthy, happy with family/spouse, and enjoys all material comforts; possesses a magnetic personality; commands vehicles and luxuries; and is renowned for their aesthetic sense/artistic talent. **Context**: Represents the perfection of 'Desire/Pleasure' (Kama) manifesting in a higher form.",
            "aliases": ["Malavya Mahapurusha Yoga"],
        },
        {
            "name": "Ruchaka Yoga",
            "rule": "Mars in Own Sign (Aries/Scorpio) or Exalted (Capricorn) AND in a Kendra (1/4/7/10) from Lagna.",
            "description": "Ruchaka Yoga ('Radiant') is the Pancha Mahapurusha Yoga of Mars. **Formation Logic**: Mars must be strong (Own/Exalted) and angular. This grants immense drive, energy, and command. **Effects**: The native is physically powerful, courageous, victorious over enemies, and a natural leader or commander; possesses ruddy complexion and strong will; achieves fame through valor or enterprise. **Context**: Represents the perfection of 'Strength' (Bala) and Willpower.",
            "aliases": ["Ruchaka Mahapurusha Yoga"],
        },
        {
            "name": "Sasa Yoga",
            "rule": "Saturn in Own Sign (Capricorn/Aquarius) or Exalted (Libra) AND in a Kendra (1/4/7/10) from Lagna.",
            "description": "Sasa Yoga ('The Hare' or 'Rabbit') is the Pancha Mahapurusha Yoga of Saturn. **Formation Logic**: Saturn must be strong (Own/Exalted) and angular. This grants discipline, endurance, and authority over the masses. **Effects**: The native is wandering but authoritative; leads a group, village, or army; is somewhat cruel or strict but highly capable; wealthy through hard work or legacy; and has a strong survival instinct. **Context**: Represents the power of 'Endurance' and longevity.",
            "aliases": ["Sasa Mahapurusha Yoga", "Shasha Yoga"],
        },
        # OTHER YOGAS
        {
            "name": "Dharma-Karmadhipati Yoga",
            "rule": "Conjunction, Mutual Aspect, or Exchange between the 9th Lord (Dharma) and 10th Lord (Karma).",
            "description": "Dharma-Karmadhipati Yoga ('Lord of Duty and Action') is a supreme Rajayoga. **Formation Logic**: It unites the House of Destiny/Spirituality (9th) with the House of Action/Career (10th). This ensures that the native's actions are supported by divine grace, and their destiny is fulfilled through high achievement. **Effects**: The native attains high status, royal favor, immense wealth, and fame; acts righteously; and achieves the pinnacle of their profession. Strongest when involving a Kendra or Trikona. **Context**: The union of Lakshmi (9th/Trine) and Vishnu (10th/Angle) centers.",
            "aliases": ["Dharma Karma Adhipati Yoga", "Dharmakarmadhipati Yoga"],
        },
        {
            "name": "Chamara Yoga",
            "rule": "Lagna Lord Exalted in Kendra aspected by Jupiter OR Two Benefics in Lagna, 7th, 9th, or 10th houses.",
            "description": "Chamara Yoga ('Fly-whisk') is a royal combination described in BPHS (Chapter 36). **Formation Logic**: (1) The Self (Lagna Lord) is at maximum potential (Exalted) in a center of power (Kendra) and blessed by Wisdom (Jupiter). OR (2) The key houses of life (1/7/9/10) are fortified by pairs of Benefics. **Effects**: The native grows in prosperity like the waxing moon; is eloquent, wise, and honored by kings/leaders; lives for 70+ years; and is a scholar of Vedangas. **Context**: The Chamara (Fly-whisk) is a symbol of royalty and high office.",
            "aliases": [],
        },
        {
            "name": "Daridra Yoga",
            "rule": "Lagna Lord in Dusthana (6/8/12) with Maraka/Malefic influence OR 2nd/11th Lords Debilitated/Combust/In Dusthana.",
            "description": "Daridra Yoga ('Poverty') constitutes a set of planetary misfortunes described in BPHS (Chapter 42). **Formation Logic**: The planets responsible for Self (Lagna), Wealth (2nd), and Gains (11th) are destroyed by occupying evil houses (Dusthanas) or being besieged by death-inflicting planets (Marakas). **Effects**: The native faces constant financial struggles, debts, and potential penury; suffers from auditory or visual defects (if 2nd/11th afflicted); and may commit sinful or desperate acts. **Context**: Represents the destruction of the 'Artha' (Wealth) trine.",
            "aliases": ["Nirdhana Yoga"],
        },
    ]

    count = 0
    for item in updates:
        target = item["name"]
        found = False
        for i, y in enumerate(data["yogas"]):
            if y["name"] == target:
                data["yogas"][i]["rule"] = item["rule"]
                data["yogas"][i]["description"] = item["description"]
                if item.get("aliases"):
                    current = set(data["yogas"][i].get("aliases", []))
                    current.update(item["aliases"])
                    data["yogas"][i]["aliases"] = list(current)
                print(f"ENRICHED: {y['name']}")
                found = True
                count += 1
                break
        if not found:
            print(f"WARNING: {target} not found.")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Batch 15 Enriched: {count} yogas.")


if __name__ == "__main__":
    enrich_batch15()
