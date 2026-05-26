"""
Transit Vedha and Related Functions
Based on Phaladeepika Chapters 26-29 by Mantreswara

Source: Phaladeepika (Phala Deepika) - Classical Vedic Astrology Text
Author: Mantreswara (13th-16th Century CE)
"""

from astrology.constants import (
    ASHTAKAVARGA_TRANSIT_THRESHOLDS,
    KAKSHYA_LORDS_SEQUENCE,
    KAKSHYA_SPAN_DEGREES,
    LAGNA_VEDHA,
    MOON_LAGNA_VEDHA,
    PARASHARA_RELATIONSHIPS,
    SATURN_DESTRUCTION_RULES,
    TRANSIT_MOORTHY,
    VIPREET_VEDHA_PAIRS,
)


def check_moon_lagna_vedha(transit_moon_house, planet_positions, moon_sign_idx):
    """
    Checks if Moon transit has Vedha (obstruction) based on Phaladeepika Ch. 26.

    Source: Phaladeepika Chapter 26, verses 1-20
    """
    result = {
        "has_vedha": False,
        "vedha_planets": [],
        "vedha_houses": [],
        "is_vipreet": False,
        "result": "No Vedha - Transit results will manifest fully",
    }

    vedha_houses = MOON_LAGNA_VEDHA.get(transit_moon_house, [])

    if not vedha_houses:
        return result

    for vedha_h in vedha_houses:
        vedha_sign_idx = (moon_sign_idx + vedha_h - 1) % 12

        for planet, lon in planet_positions.items():
            if planet in ["Rahu", "Ketu"]:
                continue

            planet_sign = int(lon / 30)
            if planet_sign == vedha_sign_idx:
                result["has_vedha"] = True
                result["vedha_planets"].append(planet)
                result["vedha_houses"].append(vedha_h)

    if result["has_vedha"]:
        # Check for Vipreet Vedha
        for vedha_planet in result["vedha_planets"]:
            if ("Moon", vedha_planet) in VIPREET_VEDHA_PAIRS:
                result["is_vipreet"] = True
                result["result"] = (
                    f"Vipreet Vedha - {VIPREET_VEDHA_PAIRS[('Moon', vedha_planet)]}"
                )
                break

        if not result["is_vipreet"]:
            result["result"] = (
                f"Vedha present from {', '.join(result['vedha_planets'])} in houses {result['vedha_houses']}. Transit results obstructed."
            )

    return result


def check_lagna_vedha(transit_house, transit_planet, planet_positions, asc_sign_idx):
    """
    Checks if planet transit from Lagna has Vedha based on Phaladeepika Ch. 26.

    Source: Phaladeepika Chapter 26, verses 21-40
    """
    result = {
        "has_vedha": False,
        "vedha_planets": [],
        "vedha_houses": [],
        "is_vipreet": False,
        "result": "No Vedha - Transit results will manifest fully",
    }

    vedha_houses = LAGNA_VEDHA.get(transit_house, [])

    if not vedha_houses:
        return result

    for vedha_h in vedha_houses:
        vedha_sign_idx = (asc_sign_idx + vedha_h - 1) % 12

        for planet, lon in planet_positions.items():
            if planet == transit_planet:
                continue

            planet_sign = int(lon / 30)
            if planet_sign == vedha_sign_idx:
                result["has_vedha"] = True
                result["vedha_planets"].append(planet)
                result["vedha_houses"].append(vedha_h)

    if result["has_vedha"]:
        # Check for Vipreet Vedha
        for vedha_planet in result["vedha_planets"]:
            pair = (transit_planet, vedha_planet)
            if pair in VIPREET_VEDHA_PAIRS:
                result["is_vipreet"] = True
                result["result"] = f"Vipreet Vedha - {VIPREET_VEDHA_PAIRS[pair]}"
                break

        if not result["is_vipreet"]:
            result["result"] = (
                f"Vedha present from {', '.join(result['vedha_planets'])} in houses {result['vedha_houses']}. Transit results obstructed."
            )

    return result


def check_dual_reference_transit(planet, lon, natal_moon_lon, natal_asc_lon):
    """
    Dual-Reference Transit (Sārāvalī).
    Analyzes transit relative to BOTH Moon and Lagna.
    Agreement = Strong Prediction.
    """
    m_sign = int(natal_moon_lon / 30)
    a_sign = int(natal_asc_lon / 30)
    t_sign = int(lon / 30)

    h_m = (t_sign - m_sign + 12) % 12 + 1
    h_a = (t_sign - a_sign + 12) % 12 + 1

    is_m_good = h_m in [3, 6, 10, 11]
    is_a_good = h_a in [1, 4, 5, 7, 9, 10]

    status = (
        "Strong"
        if (is_m_good and is_a_good)
        else "Weak"
        if (not is_m_good and not is_a_good)
        else "Moderate"
    )

    return {
        "planet": planet,
        "house_from_moon": h_m,
        "house_from_lagna": h_a,
        "is_moon_auspicious": is_m_good,
        "is_lagna_auspicious": is_a_good,
        "synthesis": status,
    }


def calculate_saptashalaka_chakra(natal_moon_lon, transit_planets):
    """
    Saptashalaka Chakra (7-Rod System).
    A 7x7 grid used for Nakshatra obstruction.
    Source: Classical Muhurta texts.
    """
    pairs = [
        (0, 26),
        (1, 25),
        (2, 24),
        (3, 23),
        (4, 22),
        (5, 21),
        (6, 20),
        (7, 19),
        (8, 18),
        (9, 17),
        (10, 16),
        (11, 15),
        (12, 14),
        (13, 13),
    ]

    m_nk = int(natal_moon_lon / 13.3333333333)

    res = {"natal_moon_nak": m_nk, "obstructions": {}}
    for p, lon in transit_planets.items():
        t_nk = int(lon / 13.3333333333)
        for p1, p2 in pairs:
            if (t_nk == p1 and m_nk == p2) or (t_nk == p2 and m_nk == p1):
                res["obstructions"][p] = f"Saptashalaka Vedha on Natal Moon from {p}."

    return res


def check_prasna_gochara(prasna_lagna_lon, transit_planets):
    """
    Prasna Gochara (Praśna Mārga).
    Applies transit rules directly to the moment's Lagna.
    """
    pl_sign = int(prasna_lagna_lon / 30)
    res = {}
    for p, lon in transit_planets.items():
        t_sign = int(lon / 30)
        h = (t_sign - pl_sign + 12) % 12 + 1
        res[p] = {"house_from_prasna_lagna": h, "is_benefic": h in [1, 4, 5, 7, 9, 10]}
    return res


def get_transit_moorthy(transit_nakshatra_name):
    """
    Determines the Moorthy (nature) of a transit based on Nakshatra.

    Source: Phaladeepika Ch. 26, verses 51-60
    """
    result = {
        "moorthy": "Nara",
        "nature": "Moderate - Mixed results",
        "recommendation": "Normal activities permitted",
    }

    if transit_nakshatra_name in TRANSIT_MOORTHY["Divya"]:
        result["moorthy"] = "Divya"
        result["nature"] = "Divine - Highly auspicious transit"
        result["recommendation"] = (
            "Excellent for all auspicious activities, spiritual practices, new beginnings"
        )

    elif transit_nakshatra_name in TRANSIT_MOORTHY["Preta"]:
        result["moorthy"] = "Preta"
        result["nature"] = "Inauspicious - Challenging transit"
        result["recommendation"] = (
            "Avoid new ventures, focus on remedial measures, routine work only"
        )

    return result


def get_kakshya_lord(degree_in_sign):
    """
    Returns the Kakshya lord for a given degree within a sign.
    Each sign (30°) is divided into 8 Kakshyas of 3°45' each.

    Source: Phaladeepika Ch. 27, verses 1-10
    """
    kakshya_index = int(degree_in_sign / KAKSHYA_SPAN_DEGREES)
    kakshya_index = min(kakshya_index, 7)

    return KAKSHYA_LORDS_SEQUENCE[kakshya_index]


def check_kakshya_transit(transit_planet, transit_lon, natal_planets):
    """
    Checks if transiting planet is passing through the Kakshya of a natal planet.

    Source: Phaladeepika Ch. 27-28
    """
    transit_sign = int(transit_lon / 30)
    degree_in_sign = transit_lon % 30
    kakshya_lord = get_kakshya_lord(degree_in_sign)

    result = {
        "kakshya_lord": kakshya_lord,
        "natal_planet_in_kakshya": None,
        "is_favorable": False,
        "result": f"Transit in {kakshya_lord} Kakshya",
    }

    for natal_planet, natal_lon in natal_planets.items():
        natal_sign = int(natal_lon / 30)
        if natal_sign != transit_sign:
            continue

        natal_degree = natal_lon % 30
        natal_kakshya_lord = get_kakshya_lord(natal_degree)

        if natal_kakshya_lord == kakshya_lord:
            result["natal_planet_in_kakshya"] = natal_planet
            rel = PARASHARA_RELATIONSHIPS.get(transit_planet, {})

            if natal_planet in rel.get("friends", []):
                result["is_favorable"] = True
                result["result"] = (
                    f"Highly favorable: {transit_planet} transiting {natal_planet}'s Kakshya"
                )
            elif natal_planet in rel.get("neutrals", []):
                result["is_favorable"] = True
                result["result"] = (
                    f"Moderately favorable: {transit_planet} transiting {natal_planet}'s Kakshya"
                )
            else:
                result["result"] = (
                    f"Challenging: {transit_planet} transiting {natal_planet}'s Kakshya"
                )

            break

    return result


def check_ashtakavarga_transit_strength(bindu_count):
    """
    Evaluates transit strength based on Ashtakavarga bindu count.

    Source: Phaladeepika Ch. 28-29
    """
    if bindu_count >= ASHTAKAVARGA_TRANSIT_THRESHOLDS["excellent"]:
        return {
            "strength": "Excellent",
            "threshold": bindu_count,
            "result": "Maximum benefic results - highly auspicious transit",
        }
    elif bindu_count >= ASHTAKAVARGA_TRANSIT_THRESHOLDS["good"]:
        return {
            "strength": "Good",
            "threshold": bindu_count,
            "result": "Strong benefic results - favorable transit",
        }
    elif bindu_count >= ASHTAKAVARGA_TRANSIT_THRESHOLDS["average"]:
        return {
            "strength": "Average",
            "threshold": bindu_count,
            "result": "Mixed results - moderate transit",
        }
    elif bindu_count >= ASHTAKAVARGA_TRANSIT_THRESHOLDS["poor"]:
        return {
            "strength": "Poor",
            "threshold": bindu_count,
            "result": "Weak results - challenging transit",
        }
    else:
        return {
            "strength": "Bad",
            "threshold": bindu_count,
            "result": "Malefic results - highly inauspicious transit",
        }


def check_saturn_destruction_transit(saturn_lon, sixth_lord_lon, eighth_lord_lon):
    """
    Checks if Saturn is in a destructive transit position.

    Source: Phaladeepika Ch. 29
    """
    result = {
        "is_destructive": False,
        "destruction_type": None,
        "affected_houses": [],
        "result": "Saturn transit is not in destructive position",
    }

    saturn_sign = int(saturn_lon / 30)
    sixth_lord_sign = int(sixth_lord_lon / 30)
    eighth_lord_sign = int(eighth_lord_lon / 30)

    if saturn_sign == sixth_lord_sign:
        result["is_destructive"] = True
        result["destruction_type"] = "6th_lord_house"
        result["affected_houses"].append(6)
        result["result"] = SATURN_DESTRUCTION_RULES["6th_lord_house"]

    if saturn_sign == eighth_lord_sign:
        result["is_destructive"] = True
        result["destruction_type"] = "8th_lord_house"
        result["affected_houses"].append(8)
        result["result"] = SATURN_DESTRUCTION_RULES["8th_lord_house"]

    trine_6l_1 = (sixth_lord_sign + 4) % 12
    trine_6l_2 = (sixth_lord_sign + 8) % 12
    if saturn_sign == trine_6l_1 or saturn_sign == trine_6l_2:
        result["is_destructive"] = True
        result["destruction_type"] = "trine_from_6l"
        result["result"] = SATURN_DESTRUCTION_RULES["trine_from_6l"]

    trine_8l_1 = (eighth_lord_sign + 4) % 12
    trine_8l_2 = (eighth_lord_sign + 8) % 12
    if saturn_sign == trine_8l_1 or saturn_sign == trine_8l_2:
        result["is_destructive"] = True
        result["destruction_type"] = "trine_from_8l"
        result["result"] = SATURN_DESTRUCTION_RULES["trine_from_8l"]

    return result
