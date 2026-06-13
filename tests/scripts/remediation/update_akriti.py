from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# Enriched descriptions based on BPHS research
updates = {
    "Nauka": {
        "description": "Nauka Yoga ('Boat') is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the Lagna (houses 1-2-3-4-5-6-7). The boat shape symbolizes journey, livelihood from water, and navigation through life. **Formation Logic**: All 7 planets must be in consecutive houses 1 through 7. Houses 8-12 remain empty. **Effects per BPHS and Saravali**: The native derives livelihood through water - shipping, fishing, naval careers, trade across waters, or water-related industries; accumulates considerable wealth through these means; achieves fame and recognition; however, may have wicked or morally questionable tendencies; can be wretched, dirty in habits, or miserly despite wealth; materialistic focus in life; travels frequently, especially by water. **Context**: A mixed yoga granting wealth but with moral challenges. The boat analogy suggests someone who navigates material world successfully but may lack ethical anchoring.",
        "rule": "All 7 classical planets occupy 7 consecutive houses starting from Lagna (1→2→3→4→5→6→7). Houses 8-12 remain empty. Livelihood connected to water or navigation.",
    },
    "Koota": {
        "description": "Koota Yoga ('Horn/Heap/Fort') is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 4th house (houses 4-5-6-7-8-9-10). The koota (fort/heap) shape symbolizes strongholds, fortifications, and concentration of power. **Formation Logic**: All 7 planets must be in consecutive houses 4 through 10. Houses 11-12-1-2-3 remain empty. **Effects per BPHS and Saravali**: The native tends toward dishonesty and lying; crafty, cunning, and manipulative in dealings; may be cruel or harsh in nature; often associated with fortresses, prisons, or institutional settings - either as resident, worker, or administrator; may live in fortified or isolated locations; potentially involved in incarceration systems. **Context**: This is a challenging yoga indicating moral weakness and association with restrictive environments. The 'fort' analogy suggests someone who builds walls around themselves or others.",
        "rule": "All 7 classical planets occupy 7 consecutive houses starting from 4th house (4→5→6→7→8→9→10). Houses 11-12-1-2-3 remain empty. Associated with forts, prisons, isolation.",
    },
    "Hala": {
        "description": "Hala Yoga ('Plough') is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets occupy houses in trine sets OTHER than the primary 1-5-9 trikona. Possible formations: houses 2-6-10; 3-7-11; or 4-8-12. The plough symbolizes agricultural labor, toil, and earthly work. **Formation Logic**: All 7 planets distributed in one of four possible trine sets (excluding 1-5-9): either 2/6/10, or 3/7/11, or 4/8/12. **Effects per BPHS and Saravali**: The native eats excessively or is gluttonous; experiences poverty or financial struggles; generally miserable or unhappy disposition; agitated, restless, or anxious mind; abandoned by or separated from friends and relatives; works in service of others rather than being independent; life involves hard labor and toil like ploughing a field. **Context**: This is a challenging yoga indicating a life of hard work with limited rewards. The plough analogy suggests someone whose effort benefits others more than themselves.",
        "rule": "All 7 classical planets occupy one of three trine sets (NOT 1-5-9): either houses 2/6/10, or 3/7/11, or 4/8/12. Creates plough-like triangular distribution.",
    },
    "Samudra": {
        "description": "Samudra Yoga ('Ocean') is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets occupy six ALTERNATE houses starting from the 2nd house (houses 2-4-6-8-10-12, the even houses). The ocean symbolizes vast resources, depth, and being dear to people. **Formation Logic**: All 7 planets must occupy houses 2, 4, 6, 8, 10, 12 (even houses). Since 6 positions exist, some houses have multiple planets. Houses 1-3-5-7-9-11 remain empty. **Effects per BPHS**: The native is wealthy with precious stones, gems, and valuable resources; universally liked and dear to many people; has the depth and vastness of character like an ocean; attracts wealth from various sources; generous and giving nature; may be involved in trade, especially valuable commodities; respected and admired in society. **Context**: This is a favorable Akriti yoga, counterpart to Chakra yoga but starting from 2nd house. Represents accumulated wealth (2nd) distributed through all even houses.",
        "rule": "All 7 classical planets occupy 6 alternating houses starting from 2nd house (2/4/6/8/10/12 - even houses). Creates ocean-like vast distribution. Some houses have 2+ planets.",
    },
    "Sara": {
        "description": "Sara Yoga ('Arrow', also called Shara Yoga) is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets occupy four consecutive houses starting from the 4th house (houses 4-5-6-7). The arrow shape symbolizes directness, hunting, and earning through creatures. **Formation Logic**: All 7 planets must be in consecutive houses 4 through 7 only. Houses 1-2-3 and 8-12 remain empty. This creates an intense concentration in the angular and succedent houses. **Effects per BPHS and Saravali**: The native earns livelihood through animals - hunting, herding, animal husbandry, veterinary work, or animal trade; may consume meat as primary diet; can be involved in torture, butchery, or harsh treatment of living beings; lives by exploiting or utilizing creatures. **Context**: This is a challenging yoga with specific karmic implications regarding relationship with animals and creatures. The arrow analogy suggests someone whose life involves pursuit and capture.",
        "rule": "All 7 classical planets occupy 4 consecutive houses starting from 4th house (4→5→6→7). Houses 1-2-3 and 8-12 remain empty. Associated with animals, hunting, and livelihood through creatures.",
    },
    "Shakti": {
        "description": "Shakti Yoga ('Power/Strength') is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets occupy four consecutive houses starting from the 7th house (houses 7-8-9-10). The shakti (power) name ironically indicates weakness and struggle. **Formation Logic**: All 7 planets must be in consecutive houses 7 through 10 only. Houses 1-6 and 11-12 remain empty. **Effects per BPHS and Saravali**: The native is unsuccessful in most endeavors; lazy, indolent, and lacking initiative; however, blessed with longevity and long life; skilled in warfare, combat, or competitive activities; may find success in military or strategic pursuits despite general lack of achievement elsewhere; experiences disconnect between capability and actual success. **Context**: A paradoxical yoga - the name 'Shakti' (power) contrasts with the lazy, unsuccessful indications. Suggests potential power that remains unrealized except in combat situations.",
        "rule": "All 7 classical planets occupy 4 consecutive houses starting from 7th house (7→8→9→10). Houses 1-6 and 11-12 remain empty. Paradoxically named 'Power' but indicates unsuccessful endeavors.",
    },
    "Yupa": {
        "description": "Yupa Yoga ('Sacrificial Post') is one of the 20 Akriti Nabhasa Yogas from BPHS Chapter 35, formed when ALL seven classical planets occupy four consecutive houses starting from the Lagna (houses 1-2-3-4). The yupa (sacrificial pillar) symbolizes Vedic rituals, spiritual dedication, and religious observance. **Formation Logic**: All 7 planets must be in consecutive houses 1 through 4 only. Houses 5-12 remain empty. **Effects per BPHS and Saravali**: The native possesses deep spiritual and dharmic knowledge; actively interested in performing yajnas (Vedic fire sacrifices) and religious ceremonies; courageous and valiant in nature; blessed with a good spouse and harmonious marriage; keeps regular fasts and religious vows; distinguished and honored, especially in religious or spiritual circles; devoted to ancestral and traditional practices. **Context**: This is one of the most spiritually auspicious Akriti yogas, indicating a life dedicated to dharma and Vedic practices. The sacrificial post analogy suggests someone who serves as a pillar of religious tradition.",
        "rule": "All 7 classical planets occupy 4 consecutive houses starting from Lagna (1→2→3→4). Houses 5-12 remain empty. Associated with Vedic rituals, sacrifices, spiritual knowledge.",
    },
}

# Apply updates
for name, new_data in updates.items():
    for y in data["yogas"]:
        if y["name"].lower() == name.lower():
            y["description"] = new_data["description"]
            y["rule"] = new_data["rule"]
            print(f"Updated: {y['name']}")
            break

# Save
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("\nAll updates saved!")
