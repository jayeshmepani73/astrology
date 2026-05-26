import datetime
from typing import Any

from astrology.constants import (
    DEATH_SIGNS,
    GENDER_PREDICTION,
    LONGEVITY_RULES,
    NADI_ACTIVITY_MATRIX,
    NADI_AUSPICIOUS_DIRECTIONS,
    PRASHNA_RULES,
    TATTVA_ACTIVITY_MATRIX,
    TATTVA_BREATH_LENGTH,
)

# =============================================================================
# Shiva Svarodaya Constants (395 Verses)
# Source: Shiva Svarodaya / Svarodaya Tantra — Lord Shiva
# Listed in occult.md Section E: Phonetical / Breath Astrology (Svara Shastra)
# =============================================================================


def calculate_svara_shastra(
    sunrise_dt: datetime.datetime,
    current_dt: datetime.datetime,
    tithi_num: int,
    paksha: str,
    query_direction: str | None = None,
) -> dict[str, Any]:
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
        {
            "name": "Prithvi (Earth)",
            "dur": 20,
            "desc": "Auspicious, Stable/Grounding (20 mins)",
        },
        {
            "name": "Aap (Water)",
            "dur": 16,
            "desc": "Auspicious, Growth/Nourishment (16 mins)",
        },
        {
            "name": "Tejas (Fire)",
            "dur": 12,
            "desc": "Mixed, Conflict/Action/Digestion (12 mins)",
        },
        {
            "name": "Vayu (Air)",
            "dur": 8,
            "desc": "Inauspicious, Movement/Instability (8 mins)",
        },
        {
            "name": "Akasha (Ether)",
            "dur": 4,
            "desc": "Inauspicious, Spiritual/Void (4 mins)",
        },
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
            "cycle_order": "Prithvi(20m) → Aap(16m) → Tejas(12m) → Vayu(8m) → Akasha(4m)",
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
