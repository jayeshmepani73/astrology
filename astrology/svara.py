import datetime
from typing import Dict, Any, Optional


# =============================================================================
# Shiva Svarodaya Constants (395 Verses)
# Source: Shiva Svarodaya / Svarodaya Tantra — Lord Shiva
# Listed in occult.md Section E: Phonetical / Breath Astrology (Svara Shastra)
# =============================================================================

# System 3: Breath Length per Tattva (measured in finger-widths from nose tip)
# Source: Shiva Svarodaya Verse 71-72
TATTVA_BREATH_LENGTH = {
    "Vayu (Air)": {
        "fingers": 8,
        "inches": 6,
        "quality": "Acidic/Sour taste, Blue/Grey, Circular shape on mirror",
    },
    "Tejas (Fire)": {
        "fingers": 4,
        "inches": 3,
        "quality": "Pungent/Hot taste, Red, Triangular shape on mirror",
    },
    "Prithvi (Earth)": {
        "fingers": 12,
        "inches": 9,
        "quality": "Sweet taste, Yellow, Square shape on mirror",
    },
    "Aap (Water)": {
        "fingers": 16,
        "inches": 12,
        "quality": "Salty taste, White, Half-moon shape on mirror",
    },
    "Akasha (Ether)": {
        "fingers": 0,
        "inches": 0,
        "quality": "Bitter taste, Black/Indistinct, Scattered dots on mirror",
    },
}

# System 4: Directional Travel Prediction
# Source: Shiva Svarodaya Verses 75-76, 113, 123
# Ida (Left/Lunar) = East, North directions
# Pingala (Right/Solar) = West, South directions
NADI_AUSPICIOUS_DIRECTIONS = {
    "Left (Ida)": {
        "auspicious": ["South", "West"],
        "inauspicious": ["North", "East"],
        "travel_note": "Long-distance travel is auspicious during Ida flow (Verse 113).",
    },
    "Right (Pingala)": {
        "auspicious": ["East", "North"],
        "inauspicious": ["South", "West"],
        "travel_note": "Short-distance travel and assertive journeys are auspicious during Pingala flow (Verse 123).",
    },
}

# System 5: Activity-Tattva Compatibility Matrix
# Source: Shiva Svarodaya Verses 152-153, and commentarial tradition
TATTVA_ACTIVITY_MATRIX = {
    "Vayu (Air)": {
        "nature": "Inauspicious for material work",
        "suitable_activities": [
            "Uchatan (driving away/separation)",
            "Physical exercise & training",
            "Movement & short travel",
            "Mantra for protection",
        ],
        "unsuitable_for": "Stable endeavors, new beginnings, financial transactions",
        "general_outcome": "More negative than positive results expected",
        "special_rule": "If Air flows in Ida Nadi, it becomes auspicious",
    },
    "Tejas (Fire)": {
        "nature": "Mixed — sharp/destructive work",
        "suitable_activities": [
            "Warfare & competition",
            "Difficult tasks requiring aggression",
            "Fire oblations (specific Homas)",
            "Metallurgy & forge work",
            "Debate & confrontation",
            "Administration of poison/medicine",
        ],
        "unsuitable_for": "Peaceful work, charity, marriage, new ventures",
        "general_outcome": "Loss or damage likely for peaceful activities; success for sharp work",
        "special_rule": "If Fire flows in Ida (Left) Nadi, it is auspicious; otherwise destructive",
    },
    "Prithvi (Earth)": {
        "nature": "Most Auspicious — stable & grounding",
        "suitable_activities": [
            "Long-distance travel",
            "Charity & donations",
            "Marriage & auspicious ceremonies",
            "Installing deities (Murti Pratishtha)",
            "Starting education & study",
            "Entering new homes/cities/villages",
            "Agriculture (sowing seeds, land purchase)",
            "Trade & business dealings",
            "Treaty agreements & friendships",
            "Wearing new clothes/ornaments",
            "Coronation & meeting officials",
            "Singing, dancing, music",
            "Collecting wealth & grains",
            "Starting construction (wells, tanks, buildings)",
        ],
        "unsuitable_for": "Nothing — all work undertaken is fruitful",
        "general_outcome": "All works expected to succeed",
        "special_rule": "Most positive and optimistic Tattva; favorable in both Nadis",
    },
    "Aap (Water)": {
        "nature": "Auspicious — growth & movement",
        "suitable_activities": [
            "Short-term activities yielding quick results",
            "Mental work & creative projects",
            "Healing & cleansing rituals",
            "Peaceful negotiations",
            "Water-related ceremonies",
            "Administering medicine & treatment",
            "Planting & nurturing growth",
        ],
        "unsuitable_for": "May yield mediocre results for long-term material ventures",
        "general_outcome": "Auspicious; traveler will return safely",
        "special_rule": "If Water flows in Ida Nadi → abundant rains & good crops predicted",
    },
    "Akasha (Ether)": {
        "nature": "Inauspicious for all material work",
        "suitable_activities": [
            "Meditation & spiritual practice",
            "Worship & devotion",
            "Yoga & Pranayama",
            "Contemplation of Brahman",
        ],
        "unsuitable_for": "ALL material ventures — will not bring any material gain",
        "general_outcome": "Ordinary or nil results for worldly activities",
        "special_rule": "In Prashna (questioning): if Akasha flows, 'there is NO question at all'",
    },
}

# System 5b: Nadi-Activity Compatibility
# Source: Shiva Svarodaya Verses 113, 123
NADI_ACTIVITY_MATRIX = {
    "Left (Ida)": {
        "nature": "Lunar/Chandra Swara — gentle, creative, nurturing",
        "suitable_activities": [
            "Meditation & spiritual pursuits",
            "Charity & acts of service",
            "Healing & administering medicine",
            "Learning, study & teaching",
            "Long-distance travel",
            "Wearing new ornaments/clothes",
            "Treaty signing & peace-making",
            "Marriage & auspicious rites",
            "Building temples & religious works",
            "Cultivating land & agriculture",
            "Singing, music & art",
            "Emotional conversations",
        ],
        "unsuitable_for": "Warfare, confrontation, harsh or cruel tasks",
        "verse_ref": "Verse 113: All works performed during lunar swara are successful",
    },
    "Right (Pingala)": {
        "nature": "Solar/Surya Swara — active, assertive, physical",
        "suitable_activities": [
            "Warfare & combat",
            "Physical exercise & sports",
            "Studying scriptures (intensive study)",
            "Hunting & controlling animals",
            "Debate & argumentation",
            "Short-distance travel",
            "Eating & drinking",
            "Harsh or difficult tasks",
            "Gambling & competitive ventures",
            "Administrative & governmental work",
        ],
        "unsuitable_for": "Gentle activities, healing, peace-making, spiritual rites",
        "verse_ref": "Verse 123: Cruel, harsh, and dynamic works succeed during solar swara",
    },
    "Sushumna (Both)": {
        "nature": "Transition/Void — highly spiritual, worldly-inactive",
        "suitable_activities": [
            "Worship & devotion only",
            "Meditation & Yoga",
        ],
        "unsuitable_for": "ALL worldly activities — will not succeed",
        "verse_ref": "Sushumna flow occurs briefly during Nadi transitions; avoid all mundane work",
    },
}

# System 6: Prashna (Question Answering) via Svara
# Source: Shiva Svarodaya — Divination section
PRASHNA_RULES = {
    "question_from_active_side": "YES — The desired object/outcome will be attained (Siddhi)",
    "question_from_inactive_side": "NO — The desired outcome will not be fulfilled",
    "question_during_sushumna": "VOID — There is no valid question; the query itself is empty",
    "question_direction_match": {
        "Left (Ida)": ["South", "West"],
        "Right (Pingala)": ["East", "North"],
    },
}

# System 7: Longevity Prediction via Continuous Nadi Flow (Reference Data)
# Source: Shiva Svarodaya — Signs of forthcoming death
# NOTE: These require real-time breath observation, not chart computation.
# Included here as reference constants per classical text.
LONGEVITY_RULES = {
    "continuous_pingala_16_prahars": "Life expectancy: approximately 2 more years",
    "continuous_pingala_3_days_nights": "Life expectancy: approximately 1 more year",
    "continuous_pingala_1_month": "Life expectancy: approximately 2 more days",
    "continuous_sushumna_5_ghatis": "Indicates immediate death / extremely critical condition",
    "ideal_pattern": "Left (Ida) flows during day, Right (Pingala) at night → long life",
    "daily_breath_count": "21,600 breaths per 24 hours (15 per minute) is the ideal rate",
    "note": "These rules require real-time breath observation and cannot be computed from a birth chart",
}

# System 9: Gender Prediction at Conception (Reference Data)
# Source: Shiva Svarodaya — Fertilization section
GENDER_PREDICTION = {
    "ida_dominant": "Female child predicted",
    "pingala_dominant": "Male child predicted",
    "sushumna_dominant": "Indeterminate / Napumsaka (neither) / miscarriage risk",
    "note": "Requires observation of active Nadi at the exact moment of conception",
}

# System 10: Death Sign Rules (Reference Data)
# Source: Shiva Svarodaya — Mrityu Lakshana (Signs of Death)
DEATH_SIGNS = {
    "cannot_see_eyebrow_shadow": "Death predicted in 9 days",
    "cannot_hear_sound_when_ears_closed": "Death predicted in 7 days",
    "tongue_appears_black": "Death predicted in 6 months",
    "note": "These are observational signs, not chart-computed",
}


def calculate_svara_shastra(
    sunrise_dt: datetime.datetime,
    current_dt: datetime.datetime,
    tithi_num: int,
    paksha: str,
    query_direction: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Comprehensive Shiva Svarodaya (Breath Occultism) Engine — 395 Verses.
    Source: Shiva Svarodaya / Svarodaya Tantra (occult.md Section E)

    Implements 8 calculative systems:
    1. Nadi Dominance (Swara) by Tithi/Paksha/Time
    2. Tattva Cycle (5 elements × 12 min = 60 min per hour)
    3. Breath Length per Tattva (finger-widths)
    4. Directional Travel Prediction (Verses 75-76)
    5. Activity-Tattva & Activity-Nadi Compatibility Matrix
    6. Prashna (Question Answering) via Svara state
    7. Longevity Rules (reference constants)
    8. Gender/Death Signs (reference constants)
    """
    diff_seconds = (current_dt - sunrise_dt).total_seconds()
    if diff_seconds < 0:
        return {"error": "Time is before sunrise"}

    # ================================================================
    # System 1: Nadi Dominance (Swara) — Tithi/Paksha based
    # ================================================================
    # Standard Shiva Svarodaya rules: 3-day Tithi blocks
    # Block 1: 1,2,3. Block 2: 7,8,9. Block 3: 13,14,15 → Primary Nadi
    # Block 4: 4,5,6. Block 5: 10,11,12 → Opposite Nadi
    start_nadi = "Left (Ida)" if paksha == "Shukla" else "Right (Pingala)"
    tithi_block = (tithi_num - 1) % 15 + 1
    if tithi_block in [4, 5, 6, 10, 11, 12]:
        start_nadi = "Right (Pingala)" if paksha == "Shukla" else "Left (Ida)"

    # Swara alternates every 60 minutes
    minutes_since_sunrise = round(diff_seconds / 60.0, 9)
    current_hour_idx = int(minutes_since_sunrise // 60)

    # Current Nadi determination
    is_alternate = current_hour_idx % 2 != 0
    if is_alternate:
        current_nadi = "Right (Pingala)" if start_nadi == "Left (Ida)" else "Left (Ida)"
    else:
        current_nadi = start_nadi

    # Detect Sushumna (transition period — approx last 2 min of each hour)
    min_in_hour = minutes_since_sunrise % 60
    is_sushumna = min_in_hour >= 58  # Last ~2 minutes = Sushumna transition
    display_nadi = "Sushumna (Both)" if is_sushumna else current_nadi

    # ================================================================
    # System 2: Tattva Cycle (within the 60-min Swara hour)
    # Tattva order per Shiva Svarodaya nasal flow sequence (Verses 6-7):
    # Vayu → Tejas → Prithvi → Aap → Akasha (12 min each)
    # ================================================================
    tattvas = [
        {"name": "Vayu (Air)", "dur": 12, "desc": "Inauspicious, Movement/Instability"},
        {"name": "Tejas (Fire)", "dur": 12, "desc": "Mixed, Conflict/Action/Digestion"},
        {"name": "Prithvi (Earth)", "dur": 12, "desc": "Auspicious, Stable/Grounding"},
        {"name": "Aap (Water)", "dur": 12, "desc": "Auspicious, Growth/Nourishment"},
        {"name": "Akasha (Ether)", "dur": 12, "desc": "Inauspicious, Spiritual/Void"},
    ]

    elapsed = 0
    selected_tattva = tattvas[-1]
    for t in tattvas:
        if min_in_hour < (elapsed + t["dur"]):
            selected_tattva = t
            break
        elapsed += t["dur"]

    tattva_name = selected_tattva["name"]
    minutes_in_tattva = round(min_in_hour - elapsed, 9)

    # ================================================================
    # System 3: Breath Length (Shvasa Pramana) per Tattva
    # Source: Shiva Svarodaya Verses 71-72
    # ================================================================
    breath_data = TATTVA_BREATH_LENGTH.get(tattva_name, {})

    # ================================================================
    # System 4: Directional Travel Prediction (Verses 75-76)
    # ================================================================
    direction_data = NADI_AUSPICIOUS_DIRECTIONS.get(
        current_nadi,
        {
            "auspicious": [],
            "inauspicious": [],
            "travel_note": "Sushumna active — avoid all travel.",
        },
    )

    # ================================================================
    # System 5: Activity-Tattva & Activity-Nadi Compatibility
    # ================================================================
    tattva_activities = TATTVA_ACTIVITY_MATRIX.get(tattva_name, {})
    nadi_activities = NADI_ACTIVITY_MATRIX.get(
        display_nadi,
        NADI_ACTIVITY_MATRIX.get("Sushumna (Both)", {}),
    )

    # ================================================================
    # System 6: Prashna (Question Answering) via Svara state
    # IF question comes from the direction matching active Nadi → YES
    # IF Sushumna → VOID / no valid question
    # ================================================================
    prashna_result = {}
    if is_sushumna:
        prashna_result = {
            "answer": "VOID",
            "explanation": PRASHNA_RULES["question_during_sushumna"],
        }
    elif query_direction:
        matching_dirs = PRASHNA_RULES["question_direction_match"].get(current_nadi, [])
        if query_direction in matching_dirs:
            prashna_result = {
                "query_direction": query_direction,
                "active_nadi": current_nadi,
                "answer": "YES — Siddhi (Success)",
                "explanation": PRASHNA_RULES["question_from_active_side"],
            }
        else:
            prashna_result = {
                "query_direction": query_direction,
                "active_nadi": current_nadi,
                "answer": "NO — Failure predicted",
                "explanation": PRASHNA_RULES["question_from_inactive_side"],
            }
    else:
        matching_dirs = PRASHNA_RULES["question_direction_match"].get(current_nadi, [])
        prashna_result = {
            "answer": "Ask from direction "
            + "/".join(matching_dirs)
            + " for YES; other directions = NO",
            "active_nadi": current_nadi,
        }

    # ================================================================
    # Combined Auspiciousness Assessment
    # ================================================================
    # Earth/Water Tattva in either Nadi = auspicious
    # Fire/Air in Ida = auspicious; in Pingala = inauspicious
    # Akasha = spiritual only
    # Sushumna = worldly inauspicious
    tattva_auspicious = tattva_name in ["Prithvi (Earth)", "Aap (Water)"]
    fire_air_in_ida = (
        tattva_name in ["Tejas (Fire)", "Vayu (Air)"] and "Left" in current_nadi
    )
    is_overall_auspicious = (tattva_auspicious or fire_air_in_ida) and not is_sushumna

    # ================================================================
    # Build Output
    # ================================================================
    return {
        "source": "Shiva Svarodaya (395 Verses) — Lord Shiva to Parvati",
        "timing": {
            "minutes_since_sunrise": minutes_since_sunrise,
            "current_hour_block": current_hour_idx + 1,
            "minutes_in_current_tattva": minutes_in_tattva,
        },
        "system_1_nadi_dominance": {
            "initial_at_sunrise": start_nadi,
            "current_dominance": display_nadi,
            "nadi_type": (
                "Transition/Void"
                if is_sushumna
                else ("Lunar/Chandra" if "Left" in current_nadi else "Solar/Surya")
            ),
        },
        "system_2_tattva_cycle": {
            "active_tattva": tattva_name,
            "description": selected_tattva["desc"],
            "cycle_order": "Vayu → Tejas → Prithvi → Aap → Akasha (12 min each)",
        },
        "system_3_breath_length": {
            "tattva": tattva_name,
            "exhalation_length_fingers": breath_data.get("fingers", "N/A"),
            "exhalation_length_inches": breath_data.get("inches", "N/A"),
            "identification_quality": breath_data.get("quality", "N/A"),
        },
        "system_4_directional_prediction": {
            "auspicious_travel_directions": direction_data.get("auspicious", []),
            "inauspicious_travel_directions": direction_data.get("inauspicious", []),
            "travel_guidance": direction_data.get("travel_note", ""),
        },
        "system_5_activity_compatibility": {
            "by_tattva": {
                "nature": tattva_activities.get("nature", ""),
                "suitable_activities": tattva_activities.get("suitable_activities", []),
                "unsuitable_for": tattva_activities.get("unsuitable_for", ""),
                "general_outcome": tattva_activities.get("general_outcome", ""),
                "special_rule": tattva_activities.get("special_rule", ""),
            },
            "by_nadi": {
                "nature": nadi_activities.get("nature", ""),
                "suitable_activities": nadi_activities.get("suitable_activities", []),
                "unsuitable_for": nadi_activities.get("unsuitable_for", ""),
                "verse_ref": nadi_activities.get("verse_ref", ""),
            },
        },
        "system_6_prashna_svara": prashna_result,
        "overall_auspiciousness": {
            "is_auspicious": is_overall_auspicious,
            "reason": (
                "Sushumna active — avoid all worldly activities"
                if is_sushumna
                else (
                    f"{tattva_name} is auspicious in {'Ida' if 'Left' in current_nadi else 'Pingala'} Nadi"
                    if is_overall_auspicious
                    else f"{tattva_name} is inauspicious in {'Pingala' if 'Right' in current_nadi else 'Ida'} Nadi for material work"
                )
            ),
        },
        "reference_constants": {
            "system_7_longevity_rules": LONGEVITY_RULES,
            "system_9_gender_prediction": GENDER_PREDICTION,
            "system_10_death_signs": DEATH_SIGNS,
        },
    }
