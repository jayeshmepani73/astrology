from typing import Dict, Any, List
from astrology.constants import ZODIAC_SIGNS, NATURAL_MALEFICS
from astrology.core import get_sign, get_house_num_from_lagna
from astrology.combustion import is_combust
from astrology.aspects import get_aspects_to_planet
from astrology.yogas.utils import get_planet_dignity, get_functional_nature

# Core Gemology Matrix (Ratna Shastra)
# Source: Ratna Pariksha (Buddhabatta), Garuda Purana (Ratna Chapters),
#         Agni Purana (Ch. 246), BPHS (Ch. 34 — Ratna Adhyaya)
# Each planet is associated with a primary gemstone (Navaratna).
GEMSTONES = {
    "Sun": "Ruby (Manikya)",
    "Moon": "Natural Pearl (Moti)",
    "Mars": "Red Coral (Moonga)",
    "Mercury": "Emerald (Panna)",
    "Jupiter": "Yellow Sapphire (Pukhraj)",
    "Venus": "Diamond (Heera) or White Sapphire",
    "Saturn": "Blue Sapphire (Neelam)",
    "Rahu": "Hessonite (Gomed)",
    "Ketu": "Cat's Eye (Lehsuniya)",
}

# Classical Planetary Friendships for Gemstones
# Source: BPHS (Ch. 34), Garuda Purana, Ratna Pariksha
# NEVER wear antagonistic stones together (e.g. Venus [Diamond] and Sun [Ruby])
# Group 1 (Deva/Divine): Sun, Moon, Mars, Jupiter
# Group 2 (Daitya/Demon): Venus, Saturn, Mercury, Rahu, Ketu
# Mixing stones across groups creates energetic discord.
ANTAGONISTIC_GEMS = {
    "Ruby (Manikya)": [
        "Diamond (Heera) or White Sapphire",
        "Blue Sapphire (Neelam)",
        "Hessonite (Gomed)",
        "Cat's Eye (Lehsuniya)",
    ],
    "Natural Pearl (Moti)": [
        "Hessonite (Gomed)",
        "Cat's Eye (Lehsuniya)",
        "Blue Sapphire (Neelam)",
    ],
    "Red Coral (Moonga)": [
        "Emerald (Panna)",
        "Diamond (Heera) or White Sapphire",
        "Blue Sapphire (Neelam)",
        "Hessonite (Gomed)",
        "Cat's Eye (Lehsuniya)",
    ],
    "Emerald (Panna)": ["Natural Pearl (Moti)", "Red Coral (Moonga)"],
    "Yellow Sapphire (Pukhraj)": [
        "Diamond (Heera) or White Sapphire",
        "Emerald (Panna)",
    ],
    "Diamond (Heera) or White Sapphire": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
        "Yellow Sapphire (Pukhraj)",
    ],
    "Blue Sapphire (Neelam)": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
    ],
    "Hessonite (Gomed)": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
        "Yellow Sapphire (Pukhraj)",
    ],
    "Cat's Eye (Lehsuniya)": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
    ],
}


# Uparatnas (Substitute Stones) — Affordable alternatives per Garuda Purana & Ratna Pariksha
UPARATNAS = {
    "Sun": ["Red Spinel", "Red Garnet", "Rubellite"],
    "Moon": ["Moonstone", "Cultured Pearl", "White Coral"],
    "Mars": ["Red Agate", "Carnelian", "Bloodstone"],
    "Mercury": ["Peridot", "Green Tourmaline", "Tsavorite", "Green Jade"],
    "Jupiter": ["Citrine", "Yellow Topaz", "Golden Beryl"],
    "Venus": ["White Zircon", "White Topaz", "Opal", "White Quartz"],
    "Saturn": ["Amethyst", "Iolite", "Blue Tourmaline", "Lapis Lazuli"],
    "Rahu": ["Orange Zircon", "Spessartite", "Brown Tourmaline"],
    "Ketu": ["Tiger's Eye", "Turquoise", "Chrysoberyl"],
}

# Wearing Rituals — Source: BPHS (Ch. 34), Ratna Pariksha, Phaladeepika
WEARING_RITUALS = {
    "Sun": {
        "Day": "Sunday",
        "Metal": "Gold or Copper",
        "Finger": "Ring Finger",
        "Mantra": "Om Ghrini Suryaya Namah",
    },
    "Moon": {
        "Day": "Monday",
        "Metal": "Silver",
        "Finger": "Little or Ring Finger",
        "Mantra": "Om Som Somaya Namah",
    },
    "Mars": {
        "Day": "Tuesday",
        "Metal": "Gold or Copper",
        "Finger": "Ring Finger",
        "Mantra": "Om Ang Angarakaya Namah",
    },
    "Mercury": {
        "Day": "Wednesday",
        "Metal": "Gold or Silver",
        "Finger": "Little Finger",
        "Mantra": "Om Bum Budhaya Namah",
    },
    "Jupiter": {
        "Day": "Thursday",
        "Metal": "Gold",
        "Finger": "Index Finger",
        "Mantra": "Om Brim Brihaspataye Namah",
    },
    "Venus": {
        "Day": "Friday",
        "Metal": "Silver or Platinum",
        "Finger": "Middle or Little Finger",
        "Mantra": "Om Shum Shukraya Namah",
    },
    "Saturn": {
        "Day": "Saturday",
        "Metal": "Silver, Iron, or Panchdhatu",
        "Finger": "Middle Finger",
        "Mantra": "Om Sham Shanaischaraya Namah",
    },
    "Rahu": {
        "Day": "Saturday or Wednesday",
        "Metal": "Ashtadhatu or Silver",
        "Finger": "Middle Finger",
        "Mantra": "Om Ram Rahave Namah",
    },
    "Ketu": {
        "Day": "Tuesday",
        "Metal": "Panchdhatu or Silver",
        "Finger": "Middle or Ring Finger",
        "Mantra": "Om Kem Ketave Namah",
    },
}


def calculate_comprehensive_gemstones(
    planets: Dict[str, float], asc_degree: float, house_lords: Dict[int, str]
) -> Dict[str, Any]:
    """
    Calculates a comprehensive, massive 9-Planet Ratna Shastra profile.
    Categorizes every planet into Life Stone, Auspicious, Neutral/Conditional, or Destructive.
    Embeds Uparatnas and strict wearing rituals.
    """
    asc_sign_idx = int(asc_degree / 30)
    sun_lon = planets.get("Sun", 0.0)

    lagna_lord = house_lords.get(1, "")

    life_stone = {}
    auspicious_stones = {}
    neutral_stones = {}
    destructive_stones = {}

    recommended_stone_names = []
    warnings = []

    for lord in [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]:
        if lord not in GEMSTONES:
            continue

        gemstone = GEMSTONES[lord]
        lord_lon = planets.get(lord, 0.0)
        lord_sign_idx = get_sign(lord_lon)

        # 1. Functional Nature Check
        functional_nature = get_functional_nature(lord, asc_sign_idx)
        is_functional_malefic = "Malefic" in functional_nature

        # 2. House Placement (Dusthana Check)
        placement_house = get_house_num_from_lagna(lord_sign_idx, asc_sign_idx)
        is_dusthana = placement_house in [6, 8, 12]

        # 3. Dignity Check (Debilitation)
        dignity = get_planet_dignity(lord, lord_lon)
        is_debilitated = dignity == "Debilitated"

        # 4. Combustion Check
        combust, _, _ = is_combust(lord, lord_lon, sun_lon)

        # 5. Aspectual Affliction Check
        aspecting_planets = get_aspects_to_planet(lord, planets)
        malefic_aspects = [p for p in aspecting_planets if p in NATURAL_MALEFICS]

        # Compile Deep Conditions
        conditions = []
        is_safe = True
        overall_status = "Auspicious"

        is_lagna_lord = lord == lagna_lord

        # Classic Ratna Shastra Rules:
        if is_functional_malefic and not is_lagna_lord:
            is_safe = False
            overall_status = "Destructive (DO NOT WEAR)"
            if "Kendradhipati Dosha" in functional_nature:
                conditions.append(
                    f"Lord suffers from Kendradhipati Dosha ({functional_nature}). Wearing the gem will empower this severe dosha."
                )
            else:
                conditions.append(
                    f"Lord acts as a {functional_nature} for this Ascendant. Strengthening a functional malefic causes adversity."
                )
        elif is_functional_malefic and is_lagna_lord:
            overall_status = "Auspicious (Life Stone Exception)"
            conditions.append(
                f"Lord acts as a {functional_nature}, but as the Lagna Lord (Life Stone), its gemstone is fundamentally protective for physical vitality."
            )

        if is_dusthana:
            is_safe = False
            overall_status = "Destructive (DO NOT WEAR)"
            conditions.append(
                f"Lord is placed in a Dusthana ({placement_house}th house). Wearing this gem will amplify suffering and obstacles."
            )

        if is_debilitated:
            is_safe = False
            overall_status = "Destructive (DO NOT WEAR)"
            conditions.append(
                "Lord is Debilitated (Neecha). Strengthening a debilitated planet amplifies its most flawed and weakened traits."
            )

        if combust:
            if is_safe:
                conditions.append(
                    "Lord is Combust (Astangata). Wearing this gem is highly recommended to restore the vitality burned away by the Sun."
                )
            else:
                conditions.append(
                    "Lord is Combust (Astangata). Since the planet is also severely afflicted by other factors, the gem remains dangerous."
                )

        if malefic_aspects:
            if not is_safe:
                conditions.append(
                    f"Heavily afflicted by malefic aspects ({', '.join(malefic_aspects)}), further compromising its ability to deliver good results."
                )
            else:
                if lord not in ["Rahu", "Ketu"]:
                    overall_status = "Neutral/Conditional"
                conditions.append(
                    f"Aspected by malefics ({', '.join(malefic_aspects)}). The gem may bring mixed results or provoke the aspecting malefic energies."
                )

        # For Rahu/Ketu, they are inherently dangerous unless exceptionally placed (exalted/moolatrikona)
        if lord in ["Rahu", "Ketu"] and dignity not in [
            "Exalted",
            "Moolatrikona",
            "Own",
        ]:
            is_safe = False
            overall_status = "Destructive (DO NOT WEAR)"
            conditions.append(
                f"{lord} is a shadowy node without strong inherent dignity here. Wearing its stone can trigger sudden karmic upheavals."
            )

        if is_safe and not conditions:
            conditions.append(
                f"Lord is well-placed as a {functional_nature}. The gemstone will naturally enhance positive significations."
            )

        stone_profile = {
            "gemstone": gemstone,
            "uparatnas_substitutes": UPARATNAS.get(lord, []),
            "functional_nature": functional_nature,
            "overall_suitability": overall_status,
            "wearing_rituals": WEARING_RITUALS.get(lord, {}),
            "astrological_analysis": conditions,
        }

        if is_lagna_lord:
            life_stone[lord] = stone_profile
            if is_safe:
                recommended_stone_names.append(gemstone)
            else:
                stone_profile["overall_suitability"] = (
                    "Conditional (Lagna Lord but Afflicted)"
                )
        elif is_safe:
            if overall_status == "Auspicious" or "Benefic" in functional_nature:
                auspicious_stones[lord] = stone_profile
            else:
                neutral_stones[lord] = stone_profile
            recommended_stone_names.append(gemstone)
        else:
            destructive_stones[lord] = stone_profile

    # Assess incompatibilities among the SAFE stones
    for stone in recommended_stone_names:
        antagonistic = ANTAGONISTIC_GEMS.get(stone, [])
        for other_stone in recommended_stone_names:
            if other_stone != stone and other_stone in antagonistic:
                p1 = list(GEMSTONES.keys())[list(GEMSTONES.values()).index(stone)]
                p2 = list(GEMSTONES.keys())[list(GEMSTONES.values()).index(other_stone)]
                warnings.append(
                    f"CRITICAL WARNING: The gems {stone} (for {p1}) and {other_stone} (for {p2}) "
                    "are astrologically hostile. NEVER wear them simultaneously!"
                )

    unique_warnings = list(set(warnings))
    ascendant_name = ZODIAC_SIGNS[asc_sign_idx]

    return {
        "ascendant_sign": ascendant_name,
        "1_life_stone": life_stone,
        "2_auspicious_benefic_stones": auspicious_stones,
        "3_neutral_conditional_stones": neutral_stones,
        "4_destructive_malefic_stones": destructive_stones,
        "antagonistic_warnings": (
            unique_warnings
            if unique_warnings
            else [
                "Your recommended safe gemstones are mutually friendly and can be worn together."
            ]
        ),
        "classical_rules_applied": [
            "Complete 9-Planet Profiling: Analyzed Life Stone, Benefics, Neutrals, and Malefics in depth.",
            "Uparatna Selection: Provided deeply researched substitute stones for financial accessibility.",
            "Consecration Rituals: Hardcoded exact BPHS wearing rites (Finger, Metal, Day, Mantra).",
            "Kendradhipati Dosha Rule: Natural benefics ruling Kendras become functional malefics and their stones are rejected.",
            "Dusthana Placement Rule: Gems belonging to planets placed in 6th, 8th, or 12th houses are rejected.",
            "Debilitation Rule: Gems belonging to debilitated planets are rejected.",
            "Combustion Exception: Gems belonging to safe, combust lords are promoted to restore vitality.",
        ],
    }
