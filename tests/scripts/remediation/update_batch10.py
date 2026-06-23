import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

# Enriched descriptions - Batch 10 (Nadi, Rare Jaimini, Misc)
updates = {
    # NADI YOGAS
    "Agni Marutha Yoga": {
        "description": "Agni Marutha Yoga ('Fire-Wind Combination') is a Nadi yoga formed by the interaction of Mars (Agni/Fire) and Saturn (Marutha/Wind/Air). **Formation Logic**: Mars and Saturn in conjunction, mutual aspect, or exchange of signs. **Effects per Nadi Texts**: Complex energy mixing drive (Mars) with delay/discipline (Saturn); can be destructive 'fanning the flames' or constructive 'controlled power'; potential for accidents or technical prowess; 'Marshal Yoga' potential in Upachayas giving military/industrial success; relationship challenges due to cold/hot conflict. **Context**: Fire (Mars) requires Air (Saturn) to burn, but too much Air blows it out - requires careful balancing.",
        "rule": "Mars and Saturn in conjunction, mutual aspect, or exchange. Interaction of Fire (Agni) and Air (Marutha).",
    },
    "Tejo Agni Yoga": {
        "description": "Tejo Agni Yoga ('Radiant Fire') is a Nadi yoga formed by the combination of Sun (Tejas/Radiance) and Mars (Agni/Fire). **Formation Logic**: Sun and Mars in conjunction or mutual aspect. **Effects per Nadi Texts**: Intense heat and energy; high ambition and drive; leadership qualities; 'burning' capability; success in competitive fields; potential for aggression or temper; technical/mechanical skills; Pitta constitution dominance. **Context**: Combines the Soul's radiance (Sun) with Action's fire (Mars) - creates a powerhouse of energy.",
        "rule": "Sun and Mars in conjunction or mutual aspect. Combination of Tejas (Radiance) and Agni (Fire).",
    },
    "Bhrigu-Mangala": {
        "description": "Bhrigu-Mangala Yoga is a Nadi yoga formed by the combination of Venus (Bhrigu) and Mars (Mangala). **Formation Logic**: Venus and Mars in conjunction or mutual aspect. **Effects per Nadi Texts**: Passionate and relation-oriented nature; wealthy; artistic talent combined with energy; success in creative fields; strong appeal to opposite sex; potential for relationship turbulence; luxury-loving; combines beauty (Venus) with drive (Mars). **Context**: Bhrigu (Venus) attracts, Mangala (Mars) acts - creates a dynamic, passionate, and creative persona.",
        "rule": "Venus (Bhrigu) and Mars (Mangala) in conjunction or mutual aspect. Passion and creativity.",
    },
    # RARE / SPECIAL YOGAS
    "Manipravala": {
        "description": "Manipravala Yoga ('Gem-Coral') is a rare Jaimini Rajayoga formed by an alternating pattern of benefic and malefic planets. **Formation Logic**: Alternating placement of Benefics and Malefics in the 2nd, 3rd, 4th, 5th, 6th, 7th, 8th, and 9th houses from the Lagna, Atmakaraka, or 7th Lord. (e.g., Benefic in 2, Malefic in 3, Benefic in 4...). **Effects per Jaimini Sutras**: Royal status; immense wealth; fame; versatility; combines the 'Gem' (Benefic) virtue with 'Coral' (Malefic) strength/protection; creates a garland of planetary influence. **Context**: 'Manipravala' also refers to a literary style mixing Sanskrit and Tamil/Malayalam - fitting for this 'mixed' planetary chain.",
        "rule": "Alternating Benefic/Malefic planets in houses 2 through 9 (from Lagna/AK). 'Gem-Coral' chain.",
    },
    "Senadhipa Yoga": {
        "description": "Senadhipa Yoga ('Commander-in-Chief') is a specific Jaimini yoga for leadership. **Formation Logic**: Malefic planets occupying BOTH the 3rd and 6th houses from the Lagna Lord. **Effects per Jaimini Sutras**: The native becomes a commander, leader of armies, or holds a high executive position; courage; ability to defeat enemies; strategic mind; authority. **Context**: Malefics in 3rd (valor) and 6th (enemies) from the Self (Lagna Lord) creates the perfect 'General' archetype.",
        "rule": "Malefics in BOTH 3rd and 6th houses from Lagna Lord. Named 'Commander' - gives leadership and martial ability.",
    },
    "Sarada Yoga": {
        "description": "Sarada Yoga, named after Goddess Saraswati (Sharada), indicates supreme scholarship. **Formation Logic (Suka Nadi)**: Moon in the 1st Drekkana of a Movable Sign, or 2nd Drekkana of a Fixed Sign, or 3rd Drekkana of a Dual Sign, AND aspected by Jupiter/Mercury. **Effects**: High learning; academic excellence; wisdom; patronage of arts and sciences; famous author or scholar; blessed by Goddess of Wisdom. **Context**: Very specific alignment of Moon (mind) with Jupiter/Mercury (wisdom/intellect).",
        "rule": "Moon in specific Drekkanas (1st Chara / 2nd Sthira / 3rd Dvisvabhava) AND aspected by Jupiter or Mercury.",
    },
    "Soola": {
        "description": "Soola Yoga ('Thorn/Spike') in this context serves as an Arishta (Suffering) yoga, distinct from the Nabhasa Akriti 'Soola'. **Formation Logic**: Malefic planets occupying the 6th, 8th, and 12th houses (Dusthanas). **Effects**: Obstacles and sharp pains in life; health issues; struggles; social alienation; resilience developed through hardship; 'thorn' in the side of enemies; intense emotional experiences; potential for spiritual growth through suffering. **Context**: 'Soola' means spike or weapon of Shiva - represents necessary pain/restriction.",
        "rule": "Malefics in 6th, 8th, and 12th houses. 'Thorn' - indicates adversity and resilience.",
    },
    "Asubha Yoga": {
        "description": "Asubha Yoga ('Inauspicious') is a general category of malefic combinations. **Formation Logic**: Malefic planets occupying the Lagna (Ascendant) or concentrated in Dusthanas (6/8/12) without benefic influence. **Effects**: Obstacles in undertakings; health challenges; struggle for recognition; negativity in thought or environment; delays in results. **Context**: Opposite of Subha (Auspicious) yoga - indicates a chart needing remedial measures.",
        "rule": "Malefics in Lagna or concentrated in Dusthanas (6/8/12). 'Inauspicious' - general malefic prevalence.",
    },
    "Brihat Dhana Yoga": {
        "description": "Brihat Dhana Yoga ('Great Wealth') refers to powerful wealth combinations involving the major wealth houses. **Formation Logic**: Strong connections between lords of 2nd (Wealth), 5th (Speculation/Merit), 9th (Fortune), and 11th (Gains). E.g., Jupiter in 5th own sign and Mercury in 11th; or strong 2nd lord in 11th aspected by 9th lord. **Effects**: Massive wealth accumulation; financial abundance; multiple sources of income; prosperity lasting generations. **Context**: 'Brihat' means Big/Expansive - implies wealth beyond ordinary Dhana yogas.",
        "rule": "Strong connections between lords/houses of 2, 5, 9, 11 (especially Jupiter/Mercury/Venus involvement). 'Great Wealth'.",
    },
    # FIXING MISSED UPDATES due to Key Mistatch
    "Srinatha": {
        "description": "Srinatha Yoga ('Lord of Prosperity') is a powerful wealth and status yoga, specifically favored for Sagittarius Lagna. **Formation Logic**: (1) 7th Lord resides in 10th House; (2) 10th Lord is with 9th Lord. OR: Mercury, Venus, 9th Lord in Kendra/Trikona in good dignity. **Effects**: Wealth; lord of wealth (Kubera); religious; eloquent; successful leader; attainments in spirituality and materialism. **Context**: Specific connection of 7th, 9th, 10th lords creating Lakshmi-Narayana energy.",
        "rule": "7th Lord in 10th house AND 10th Lord conjunct 9th Lord. OR Mercury+Venus+9th Lord in Kendra/Trikona.",
    },
}

# Apply updates
updated_count = 0
for name, new_data in updates.items():
    found = False
    for y in data["yogas"]:
        # Strict matching first, then fuzzy
        if y["name"].lower() == name.lower():
            y["description"] = new_data["description"]
            y["rule"] = new_data["rule"]
            print(f"Updated: {y['name']}")
            updated_count += 1
            found = True
            break

    if not found:
        # Try finding without "Yoga" suffix or similar
        clean_name = name.replace(" Yoga", "").lower()
        for y in data["yogas"]:
            if y["name"].lower() == clean_name:
                y["description"] = new_data["description"]
                y["rule"] = new_data["rule"]
                print(f"Updated (fuzzy match): {y['name']}")
                updated_count += 1
                found = True
                break

# Save
with open("tests/data/yogas_merged_comprehensive.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n{updated_count} yogas updated and saved!")
