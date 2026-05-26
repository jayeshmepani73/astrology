import json


def enrich_batch14_corrected():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    updates = [
        # ADHI ALREADY DONE
        {
            "name": "Gaja-Kesari",
            "rule": "Jupiter in a Kendra (1/4/7/10) from the Moon. (Ideally aspected by/associated with Benefics, not afflicted).",
            "description": "Gaja-Kesari Yoga ('Elephant-Lion') is one of the most famous auspicious yogas in BPHS. **Formation Logic**: Jupiter (Wisdom/Expansion) is angular to the Moon (Mind/Public). This places the planet of divine grace in a position of power relative to the native's consciousness. **Effects**: The native is overpowering like a lion and dignified like an elephant; destroys enemies; is wealthy, intelligent, prudent, and recognized by the state; communicates eloquently; and enjoys lasting fame. **Context**: Combines the magnitude of the Elephant (Gaja) with the prowess of the Lion (Kesari). A strong Gaja-Kesari ensures the person is never ignored.",
            "aliases": ["Gaja-Kesari Yoga", "Gajakesari Yoga"],
        },
        {
            "name": "Mahabhagya",
            "rule": "For Males: Day Birth + Sun/Moon/Lagna in Odd Signs. For Females: Night Birth + Sun/Moon/Lagna in Even Signs.",
            "description": "Mahabhagya Yoga ('Great Fortune') is a rare alignment of polarity. **Formation Logic**: It harmonizes the gender of the native with the celestial factors. (1) **Male**: Born during Day (Sun's time), with Sun (Male), Moon, and Lagna all in Odd (Male) signs. (2) **Female**: Born during Night (Moon's time), with Sun, Moon, and Lagna all in Even (Female) signs. **Effects**: The native is immensely fortunate, blessed with wealth, character, and happiness; gives pleasure to others; rises to high status; and has the favor of destiny. **Context**: Represents the perfect alignment of the individual's nature with cosmic rhythms.",
            "aliases": ["Mahabhagya Yoga"],
        },
        {
            "name": "Neechabhanga",
            "rule": "A debilitated planet's dispositor (or exaltation lord) is in Kendra from Lagna or Moon. (Standard cancellation).",
            "description": "Neechabhanga Raja Yoga ('Cancellation of Debilitation') converts a weakness into a massive strength. **Formation Logic**: A planet is debilitated, but its deficiency is corrected by a strong support system. Common Cancellation: The lord of the sign where the planet is debilitated (or the lord of its exaltation sign) is placed in a Kendra from Lagna or Moon. **Effects**: The native rises from a low position to a high status; achieves success after initial failures; becomes a ruler or equal to one; and possesses resilience. The initial debilitation teaches humility or struggle, which becomes the foundation for later power. **Context**: 'Bhanga' means breaking; the debilitation is broken and replaced with Rajayoga.",
            "aliases": ["Neechabhanga Raja Yoga"],
        },
        # SANYASA YOGA ALREADY DONE (had Yoga in name)
        {
            "name": "Vanchana Chora Bheethi",
            "rule": "Malefic in Lagna with Gulika in Trikona OR Lagna Lord with Rahu/Saturn/Ketu OR Gulika with Kendra/Trikona Lord.",
            "description": "Vanchana Chora Bheethi Yoga ('Fear of Deception and Theft') is a specific Arishta Yoga. **Formation Logic**: Signifies inherent vulnerability to loss. Forms if: (1) Ascendant has a Malefic and Gulika is in 5th/9th. (2) Ascendant Lord is with Rahu/Ketu/Saturn. (3) Gulika is with lords of angles/trines. **Effects**: The native constantly fears theft, deception, or fraud; may actually suffer material losses through swindling; tends to be suspicious and anxious regarding possessions. **Context**: Highlights the psychological state of insecurity as well as material vulnerability.",
            "aliases": ["Vanchana Chora Bheethi Yoga"],
        },
        # Harihara, Kurma, Matsya fixed in previous run (hopefully - verify if description updated)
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
    print(f"Batch 14 Correction Enriched: {count} yogas.")


if __name__ == "__main__":
    enrich_batch14_corrected()
