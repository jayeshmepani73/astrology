"""
Prashna (Horary Astrology) Engine
Source texts: Praśna Mārga (1649 CE), Praśna Tantra (Nīlakaṇṭha), Krishneeya
Listed in occult.md — Section A.2C (Sage-Attributed) & Section B.2B (Non-Sage)

Implements 6 calculative subsystems:
1. Arūḍha Rāśi — from question number
2. Chhatra Rāśi — umbrella sign for Prashna protection
3. Directional Significators — planet mapping per question direction
4. Mook Prashna — silent question from breath/Svara state
5. Prashna Lagna Strength — benefic/malefic analysis of question moment
6. Prashna Timing — favorable/unfavorable assessment
"""

from typing import Dict, Any, Optional, List


# =============================================================================
# Arūḍha Rāśi Table — Maps question number to zodiac sign
# Source: Praśna Mārga (Ch. 1-3), Krishneeya
# Formula: question_number mod 12 → Rashi (0 = 12th sign = Pisces)
# =============================================================================
RASHI_NAMES = [
    "Mesha (Aries)",
    "Vrishabha (Taurus)",
    "Mithuna (Gemini)",
    "Karka (Cancer)",
    "Simha (Leo)",
    "Kanya (Virgo)",
    "Tula (Libra)",
    "Vrischika (Scorpio)",
    "Dhanu (Sagittarius)",
    "Makara (Capricorn)",
    "Kumbha (Aquarius)",
    "Meena (Pisces)",
]

# Nature classification per Rashi for Prashna interpretation
RASHI_NATURE = {
    0: {"mobility": "Chara (Movable)", "element": "Fire", "gender": "Male"},
    1: {"mobility": "Sthira (Fixed)", "element": "Earth", "gender": "Female"},
    2: {"mobility": "Dvisvabhava (Dual)", "element": "Air", "gender": "Male"},
    3: {"mobility": "Chara (Movable)", "element": "Water", "gender": "Female"},
    4: {"mobility": "Sthira (Fixed)", "element": "Fire", "gender": "Male"},
    5: {"mobility": "Dvisvabhava (Dual)", "element": "Earth", "gender": "Female"},
    6: {"mobility": "Chara (Movable)", "element": "Air", "gender": "Male"},
    7: {"mobility": "Sthira (Fixed)", "element": "Water", "gender": "Female"},
    8: {"mobility": "Dvisvabhava (Dual)", "element": "Fire", "gender": "Male"},
    9: {"mobility": "Chara (Movable)", "element": "Earth", "gender": "Female"},
    10: {"mobility": "Sthira (Fixed)", "element": "Air", "gender": "Male"},
    11: {"mobility": "Dvisvabhava (Dual)", "element": "Water", "gender": "Female"},
}


# =============================================================================
# Directional Significators — Planets associated with question direction
# Source: Praśna Mārga (Ch. 4), Praśna Tantra
# =============================================================================
DIRECTIONAL_SIGNIFICATORS = {
    "E": {
        "planet": "Sun",
        "nature": "Royal authority, father, government",
        "element": "Fire",
    },
    "SE": {
        "planet": "Venus",
        "nature": "Romance, luxury, women, art",
        "element": "Fire",
    },
    "S": {
        "planet": "Mars",
        "nature": "Conflict, surgery, land, brothers",
        "element": "Fire",
    },
    "SW": {
        "planet": "Rahu",
        "nature": "Hidden forces, foreign, unconventional",
        "element": "Earth",
    },
    "W": {
        "planet": "Saturn",
        "nature": "Labor, servants, delays, longevity",
        "element": "Air",
    },
    "NW": {
        "planet": "Moon",
        "nature": "Mind, mother, travel, fluids",
        "element": "Air",
    },
    "N": {
        "planet": "Mercury",
        "nature": "Commerce, speech, intellect, youth",
        "element": "Water",
    },
    "NE": {
        "planet": "Jupiter",
        "nature": "Wisdom, dharma, children, guru",
        "element": "Water",
    },
}


# =============================================================================
# Mook Prashna (Silent Question) Rules
# Source: Praśna Mārga (Ch. 2), Shiva Svarodaya (cross-reference)
# When querent doesn't speak — use breath/Svara state
# =============================================================================
MOOK_PRASHNA_RULES = {
    "Left (Ida)": {
        "answer_tendency": "YES — favorable outcome",
        "querent_condition": "Querent is calm, question relates to gentle/creative matters",
        "success_probability": "High for constructive queries",
    },
    "Right (Pingala)": {
        "answer_tendency": "YES with effort — outcome requires action",
        "querent_condition": "Querent is agitated, question relates to conflict/competition",
        "success_probability": "High for aggressive/assertive queries",
    },
    "Sushumna (Both)": {
        "answer_tendency": "VOID — question dismissed",
        "querent_condition": "Question is invalid or the querent is not serious",
        "success_probability": "None — rephrase or re-time the question",
    },
}


# =============================================================================
# Prashna Dosha (Flaws in Question Timing)
# Source: Praśna Mārga (Ch. 5-6)
# =============================================================================
PRASHNA_TIMING_DOSHAS = {
    "rahu_kaal": "Question asked during Rahu Kaal — answer unreliable",
    "gulika_kaal": "Question asked during Gulika Kaal — inauspicious, deceived",
    "yamaganda": "Question asked during Yamaganda — delays & obstacles in result",
    "ashtama_chandra": "Moon in 8th from natal — mental confusion, wrong question",
    "naidhana_tara": "Transit in Naidhana Tara — destructive forces active",
}


# =============================================================================
# Prashna House Significations
# Source: Praśna Mārga (Ch. 8-20)
# =============================================================================
PRASHNA_HOUSE_MEANINGS = {
    1: "Self, body, health, appearance, character of querent",
    2: "Wealth, family, speech, food, possessions",
    3: "Siblings, courage, communication, short travel",
    4: "Mother, land, vehicles, home, happiness, education",
    5: "Children, intelligence, mantras, past merit (purva punya)",
    6: "Enemies, disease, debts, obstacles, servants, litigation",
    7: "Spouse, business partner, trade, missing person, war",
    8: "Death, longevity, hidden things, inheritance, occult",
    9: "Father, guru, dharma, fortune, long-distance travel, pilgrimage",
    10: "Career, karma, authority, government, public life",
    11: "Gains, fulfillment, elder siblings, income, desires",
    12: "Loss, expenditure, imprisonment, moksha, foreign lands",
}


def calculate_arudha_rashi(question_number: int) -> Dict[str, Any]:
    """
    Calculates the Arūḍha Rāśi from a question number.
    Source: Praśna Mārga (Ch. 1-3), Krishneeya

    Formula: question_number mod 12 → Rashi index
    If remainder = 0, it maps to the 12th sign (Pisces).
    """
    remainder = question_number % 12
    rashi_idx = (remainder - 1) % 12 if remainder != 0 else 11

    rashi_nature = RASHI_NATURE[rashi_idx]

    return {
        "question_number": question_number,
        "arudha_rashi_idx": rashi_idx,
        "arudha_rashi_name": RASHI_NAMES[rashi_idx],
        "rashi_mobility": rashi_nature["mobility"],
        "rashi_element": rashi_nature["element"],
        "rashi_gender": rashi_nature["gender"],
        "interpretation": (
            "Chara Rashi → question involves change/movement/travel"
            if "Chara" in rashi_nature["mobility"]
            else (
                "Sthira Rashi → question involves stability/fixed outcomes"
                if "Sthira" in rashi_nature["mobility"]
                else "Dvisvabhava Rashi → dual outcome, mixed results"
            )
        ),
    }


def calculate_chhatra_rashi(prashna_lagna_idx: int) -> Dict[str, Any]:
    """
    Calculates the Chhatra (Umbrella) Rāśi for protection analysis.
    Source: Praśna Mārga (Ch. 3)

    Formula: Count 7 signs from Prashna Lagna (7th house lord).
    The Chhatra Rashi provides protective cover for the query.
    """
    chhatra_idx = (prashna_lagna_idx + 6) % 12  # 7th from Lagna

    return {
        "prashna_lagna_idx": prashna_lagna_idx,
        "prashna_lagna_name": RASHI_NAMES[prashna_lagna_idx],
        "chhatra_rashi_idx": chhatra_idx,
        "chhatra_rashi_name": RASHI_NAMES[chhatra_idx],
        "meaning": "The 7th house from Prashna Lagna acts as protective umbrella",
        "strength_note": "If Chhatra lord is strong (exalted/own/friendly sign) → protection assured",
    }


def calculate_prashna_analysis(
    asc_sign_idx: int,
    moon_sign_idx: int,
    question_number: Optional[int] = None,
    question_direction: Optional[str] = None,
    active_nadi: Optional[str] = None,
    planets_in_kendra: Optional[List[str]] = None,
    planets_in_trikona: Optional[List[str]] = None,
    malefics_in_dusthana: Optional[List[str]] = None,
    lagna_lord_sign_idx: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Comprehensive Prashna (Horary) Analysis Engine.
    Source: Praśna Mārga (1649 CE), Praśna Tantra, Krishneeya

    Implements 6 subsystems:
    1. Arūḍha Rāśi from question number
    2. Chhatra Rāśi (protective umbrella sign)
    3. Directional Significator analysis
    4. Mook Prashna (if no question number → use Svara/Nadi)
    5. Prashna Lagna strength evaluation
    6. Overall Prashna verdict

    Args:
        asc_sign_idx: Ascendant sign at question moment (0-11)
        moon_sign_idx: Moon sign at question moment (0-11)
        question_number: Number spoken/thought by querent (1-108)
        question_direction: Direction querent is facing (E/SE/S/SW/W/NW/N/NE)
        active_nadi: Active Nadi for Mook Prashna (Left (Ida)/Right (Pingala)/Sushumna (Both))
        planets_in_kendra: Benefic planets in Kendra houses (1,4,7,10)
        planets_in_trikona: Benefic planets in Trikona houses (1,5,9)
        malefics_in_dusthana: Malefic planets in Dusthana houses (6,8,12)
        lagna_lord_sign_idx: Sign index of Prashna Lagna lord
    """
    result = {
        "source": "Praśna Mārga (1649 CE) / Praśna Tantra / Krishneeya",
    }

    # --- System 1: Arūḍha Rāśi ---
    if question_number is not None:
        result["system_1_arudha_rashi"] = calculate_arudha_rashi(question_number)
    else:
        result["system_1_arudha_rashi"] = {
            "note": "No question number provided — use Mook Prashna (System 4)",
        }

    # --- System 2: Chhatra Rāśi ---
    result["system_2_chhatra_rashi"] = calculate_chhatra_rashi(asc_sign_idx)

    # --- System 3: Directional Significator ---
    if question_direction:
        dir_info = DIRECTIONAL_SIGNIFICATORS.get(question_direction, {})
        result["system_3_directional_significator"] = {
            "direction": question_direction,
            "significator_planet": dir_info.get("planet", "Unknown"),
            "nature": dir_info.get("nature", ""),
            "element": dir_info.get("element", ""),
            "interpretation": f"Question relates to matters of {dir_info.get('planet', 'unknown')} — {dir_info.get('nature', '')}",
        }
    else:
        result["system_3_directional_significator"] = {
            "note": "No direction provided — significator not computed",
        }

    # --- System 4: Mook Prashna ---
    if active_nadi:
        mook_info = MOOK_PRASHNA_RULES.get(active_nadi, {})
        result["system_4_mook_prashna"] = {
            "active_nadi": active_nadi,
            "answer_tendency": mook_info.get("answer_tendency", "Unknown"),
            "querent_condition": mook_info.get("querent_condition", ""),
            "success_probability": mook_info.get("success_probability", ""),
        }
    else:
        result["system_4_mook_prashna"] = {
            "note": "No active Nadi provided — Mook Prashna not applicable",
        }

    # --- System 5: Prashna Lagna Strength ---
    kendra_count = len(planets_in_kendra or [])
    trikona_count = len(planets_in_trikona or [])
    dusthana_malefic_count = len(malefics_in_dusthana or [])

    lagna_strong = kendra_count >= 1 or trikona_count >= 1
    malefics_contained = dusthana_malefic_count >= 1

    # Lagna lord dignity
    lagna_lord_dignity = "Unknown"
    if lagna_lord_sign_idx is not None:
        if lagna_lord_sign_idx == asc_sign_idx:
            lagna_lord_dignity = "Own Sign (Svakshetra) — Strong"
        elif (lagna_lord_sign_idx - asc_sign_idx) % 12 in [3, 5, 8]:
            lagna_lord_dignity = "Trikona/Friendly — Moderate"
        elif (lagna_lord_sign_idx - asc_sign_idx) % 12 in [6, 11]:
            lagna_lord_dignity = "Dusthana from Lagna — Weak"
        else:
            lagna_lord_dignity = "Neutral position"

    result["system_5_prashna_lagna_strength"] = {
        "prashna_lagna": RASHI_NAMES[asc_sign_idx],
        "moon_sign": RASHI_NAMES[moon_sign_idx],
        "benefics_in_kendra": planets_in_kendra or [],
        "benefics_in_trikona": planets_in_trikona or [],
        "malefics_in_dusthana": malefics_in_dusthana or [],
        "lagna_lord_dignity": lagna_lord_dignity,
        "is_lagna_strong": lagna_strong,
        "are_malefics_contained": malefics_contained,
    }

    # --- System 6: Overall Prashna Verdict ---
    # Scoring: Strong lagna + contained malefics + good direction + good Nadi = YES
    score = 0
    reasons = []

    if lagna_strong:
        score += 2
        reasons.append("Benefics in Kendra/Trikona — supportive")
    else:
        reasons.append("No benefics in Kendra/Trikona — weak support")

    if malefics_contained:
        score += 1
        reasons.append("Malefics contained in Dusthana — obstacles controlled")

    if active_nadi and "Ida" in (active_nadi or ""):
        score += 1
        reasons.append("Ida Nadi active — favorable for gentle queries")
    elif active_nadi and "Pingala" in (active_nadi or ""):
        score += 1
        reasons.append("Pingala active — favorable for assertive queries")

    if question_number:
        arudha = calculate_arudha_rashi(question_number)
        if "Chara" in arudha.get("interpretation", ""):
            score += 1
            reasons.append("Chara Arudha — situation is dynamic, change possible")

    # Moon in Kendra from Lagna = strong Prashna
    moon_from_lagna = ((moon_sign_idx - asc_sign_idx) % 12) + 1
    if moon_from_lagna in [1, 4, 7, 10]:
        score += 1
        reasons.append(
            f"Moon in {moon_from_lagna}th from Lagna (Kendra) — strong Prashna chart"
        )

    if score >= 4:
        verdict = "STRONGLY FAVORABLE — desired outcome very likely"
    elif score >= 2:
        verdict = "MODERATELY FAVORABLE — outcome possible with effort"
    elif score >= 1:
        verdict = "WEAKLY FAVORABLE — significant obstacles expected"
    else:
        verdict = "UNFAVORABLE — desired outcome unlikely"

    result["system_6_prashna_verdict"] = {
        "score": score,
        "max_score": 6,
        "verdict": verdict,
        "factors": reasons,
    }

    # Reference: House meanings for interpretation
    result["reference_house_meanings"] = PRASHNA_HOUSE_MEANINGS

    return result
