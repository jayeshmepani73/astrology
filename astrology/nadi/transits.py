from typing import Any

from astrology.constants import ZODIAC_SIGNS
from astrology.utils import get_sign_lord


def get_sign_index(lon: float) -> int:
    return int(lon / 30) % 12


def get_direction(sign_idx: int) -> str:
    """Returns the direction of the zodiac sign."""
    if sign_idx in [0, 4, 8]:  # Aries, Leo, Sagittarius
        return "East"
    elif sign_idx in [1, 5, 9]:  # Taurus, Virgo, Capricorn
        return "South"
    elif sign_idx in [2, 6, 10]:  # Gemini, Libra, Aquarius
        return "West"
    elif sign_idx in [3, 7, 11]:  # Cancer, Scorpio, Pisces
        return "North"
    return "Unknown"


def analyze_bnn_transits(
    natal_planets: dict[str, float], transit_planets: dict[str, float]
) -> dict[str, Any]:
    """
    Standard Bhrigu Nandi Nadi (BNN) transit analysis.
    Identifies Conjunctions, Trines, Oppositions, and relative movements.
    """
    res = {}
    slow_planets = ["Jupiter", "Saturn", "Rahu", "Ketu"]
    for t_p, t_lon in transit_planets.items():
        if t_p in ["Ascendant", "Uranus", "Neptune", "Pluto"]:
            continue
        ts = int(t_lon / 30)
        links = []
        t_type = "slow" if t_p in slow_planets else "fast"
        for n_p, n_lon in natal_planets.items():
            if n_p in ["Ascendant", "Uranus", "Neptune", "Pluto"]:
                continue
            ns = int(n_lon / 30)
            diff = (ns - ts) % 12

            if ts == ns:
                links.append(
                    {
                        "type": "Conjunction (1)",
                        "natal_planet": n_p,
                        "sign": ZODIAC_SIGNS[ts],
                        "desc": f"Transit {t_p} is with Natal {n_p}.",
                    }
                )
            elif diff in [4, 8]:
                links.append(
                    {
                        "type": "Trine (5/9)",
                        "natal_planet": n_p,
                        "sign": ZODIAC_SIGNS[ns],
                        "desc": f"Transit {t_p} connects to Natal {n_p}.",
                    }
                )
            elif diff == 6:
                links.append(
                    {
                        "type": "Opposition (7)",
                        "natal_planet": n_p,
                        "sign": ZODIAC_SIGNS[ns],
                        "desc": f"Transit {t_p} aspects Natal {n_p}.",
                    }
                )
            elif diff == 1:
                links.append(
                    {
                        "type": "2nd House (Next)",
                        "natal_planet": n_p,
                        "sign": ZODIAC_SIGNS[ns],
                        "desc": f"Transit {t_p} is moving towards Natal {n_p}.",
                    }
                )
            elif diff == 11:
                links.append(
                    {
                        "type": "12th House (Prev)",
                        "natal_planet": n_p,
                        "sign": ZODIAC_SIGNS[ns],
                        "desc": f"Transit {t_p} is supported by/leaving Natal {n_p}.",
                    }
                )

        if links:
            res[t_p] = {
                "transit_sign": ZODIAC_SIGNS[ts],
                "transit_type": t_type,
                "links": links,
            }
    return res


def check_directional_transit(
    transit_planets: dict[str, float], natal_planets: dict[str, float]
) -> dict[str, Any]:
    """
    Evaluates Bhrigu Nandi Nadi (BNN) Directional Transits.
    Checks for transiting planets in the same direction (1, 5, 9)
    or opposite direction (1, 7) of natal planets.
    """
    report = {"Transits": {}}

    # Map natal planets to their directions and signs
    natal_dir_map = {}
    for p, lon in natal_planets.items():
        s_idx = get_sign_index(lon)
        d = get_direction(s_idx)
        if d not in natal_dir_map:
            natal_dir_map[d] = []
        natal_dir_map[d].append({"planet": p, "sign_idx": s_idx, "degree": lon % 30})

    opposite_dirs = {"East": "West", "West": "East", "North": "South", "South": "North"}

    for t_planet, t_lon in transit_planets.items():
        if t_planet not in ["Jupiter", "Saturn", "Rahu", "Ketu"]:
            continue  # Focus on major slow-moving planets for BNN transits

        t_s_idx = get_sign_index(t_lon)
        t_dir = get_direction(t_s_idx)
        t_degree = t_lon % 30

        effects = []

        # Same Direction (Trine 1-5-9 Activation)
        same_dir_planets = natal_dir_map.get(t_dir, [])
        for np in same_dir_planets:
            is_approaching = (
                t_degree < np["degree"]
                if t_planet not in ["Rahu", "Ketu"]
                else t_degree > np["degree"]
            )
            strength = "Strong (Approaching)" if is_approaching else "Weak (Separating)"

            if t_planet == "Jupiter":
                effects.append(
                    f"Jupiter transit in same direction ({t_dir}) as natal {np['planet']}: Activation of life flow, expansion, or blessing. Strength: {strength}"
                )
            elif t_planet == "Saturn":
                effects.append(
                    f"Saturn transit in same direction ({t_dir}) as natal {np['planet']}: Activation of karma, career shifts, and past actions. Strength: {strength}"
                )
            elif t_planet in ["Rahu", "Ketu"]:
                effects.append(
                    f"{t_planet} transit in same direction ({t_dir}) as natal {np['planet']}: Sudden changes, destiny breaks, or significant disruption. Strength: {strength}"
                )

        # Opposite Direction Activation
        opp_dir = opposite_dirs.get(t_dir)
        opp_dir_planets = natal_dir_map.get(opp_dir, [])
        for np in opp_dir_planets:
            effects.append(
                f"{t_planet} transit in opposite direction ({t_dir} vs {opp_dir}) to natal {np['planet']}: Creates secondary directional aspect and challenges/opportunities related to {np['planet']}."
            )

        if effects:
            report["Transits"][t_planet] = {
                "Direction": t_dir,
                "Sign": ZODIAC_SIGNS[t_s_idx],
                "Effects": effects,
            }

    return report


def check_navamsa_tulya_rasi_transit(
    transit_planets: dict[str, float],
    natal_planets: dict[str, float],
    natal_d9_planets: dict[str, float],
    asc_lon: float,
) -> dict[str, Any]:
    """
    Evaluates Navamsa-Tulya Rasi Transits.
    Projecting Navamsa (D9) positions to Rasi (D1) and checking transits.
    """
    report = {"Transits": {}}

    asc_sign = get_sign_index(asc_lon)

    # Calculate 8th lord from Lagna
    lord_8th = get_sign_lord((asc_sign + 7) % 12)

    # Get D9 signs for key planets
    d9_signs = {}
    for p in [lord_8th, "Venus", "Mars"]:
        if p and p in natal_d9_planets:
            d9_signs[p] = get_sign_index(natal_d9_planets[p])

    for t_planet, t_lon in transit_planets.items():
        if t_planet not in ["Saturn", "Jupiter"]:
            continue

        t_s_idx = get_sign_index(t_lon)
        effects = []

        # 8th Lord Rule (Destruction of Bhava)
        if lord_8th in d9_signs:
            l8_d9_sign = d9_signs[lord_8th]
            # Check transit over the sign or its trines
            trines = [l8_d9_sign, (l8_d9_sign + 4) % 12, (l8_d9_sign + 8) % 12]
            if t_s_idx in trines and t_planet == "Saturn":
                effects.append(
                    f"Saturn transits Navamsa-Tulya Rasi (or trine) of 8th lord {lord_8th}: Critical period, potential destruction of specific bhava significations or health challenges."
                )

        # Timing Marriage/Relationships
        for karaka in ["Venus", "Mars"]:
            if karaka in d9_signs:
                k_d9_sign = d9_signs[karaka]
                trines = [k_d9_sign, (k_d9_sign + 4) % 12, (k_d9_sign + 8) % 12]
                if t_s_idx in trines and t_planet == "Jupiter":
                    effects.append(
                        f"Jupiter transits Navamsa-Tulya Rasi (or trine) of natal {karaka}: Strong indicator for marriage, major relationship, or relationship expansion."
                    )

        if effects:
            report["Transits"][t_planet] = {
                "Sign": ZODIAC_SIGNS[t_s_idx],
                "Effects": effects,
            }

    return report


def check_600_amsha_transit(
    transit_planets: dict[str, float], natal_planets: dict[str, float]
) -> dict[str, Any]:
    """
    Evaluates Nadi 600-Amsha transits (Micro-timing).
    A 600-amsha is 3 minutes of arc (0.05 degrees).
    """
    report = {"Transits": {}}

    for t_planet, t_lon in transit_planets.items():
        # Focus on major planets for triggering events
        if t_planet not in ["Jupiter", "Saturn", "Rahu", "Ketu"]:
            continue

        t_degree = t_lon % 30
        t_amsha_id = int(t_degree / 0.05)

        effects = []

        for n_planet, n_lon in natal_planets.items():
            # Check for Trine/Conjunction connectivity first
            t_s_idx = get_sign_index(t_lon)
            n_s_idx = get_sign_index(n_lon)

            is_trine = (t_s_idx % 4) == (n_s_idx % 4)

            if is_trine:
                n_degree = n_lon % 30
                n_amsha_id = int(n_degree / 0.05)

                # Check if they are in the exact same 600-amsha (3 arc minute window)
                if t_amsha_id == n_amsha_id:
                    effects.append(
                        f"Micro-Transit: {t_planet} is in the exact 600-amsha (3' arc) of natal {n_planet}. Powerful trigger for events related to {n_planet}."
                    )

        if effects:
            report["Transits"][t_planet] = {"Amsha_ID": t_amsha_id, "Effects": effects}

    return report


def check_bhrigu_progression(
    natal_planets: dict[str, float], age_years: float
) -> dict[str, Any]:
    """
    Evaluates Bhrigu Annual Progression (1 sign per year).
    A core Bhrigu Nadi technique where the Ascendant (or Jupiter/Saturn)
    progresses at the rate of one sign per year of life.
    """
    report = {"Progression_Age": age_years, "Progressed_Positions": {}}

    # Calculate progressed signs (1 sign per year = 30 degrees per year)
    # Age 0-1 = 1st sign, 1-2 = 2nd sign, etc.
    progression_signs_offset = int(age_years) % 12

    for p, lon in natal_planets.items():
        if p not in [
            "Jupiter",
            "Saturn",
            "Sun",
            "Moon",
            "Venus",
            "Mars",
            "Mercury",
            "Rahu",
            "Ketu",
        ]:
            continue

        n_s_idx = get_sign_index(lon)
        p_s_idx = (n_s_idx + progression_signs_offset) % 12

        effects = []

        # BNN Progression interpretations
        if p == "Jupiter":
            effects.append(
                f"Progressed Jupiter (Jiva) is in {ZODIAC_SIGNS[p_s_idx]}. This activates the themes of this sign for the current year."
            )
        elif p == "Saturn":
            effects.append(
                f"Progressed Saturn (Karma) is in {ZODIAC_SIGNS[p_s_idx]}. Work and responsibilities will focus on this sign's domain."
            )

        # Check if progressed planet conjuncts any natal planet
        for np, n_lon in natal_planets.items():
            if np == p:
                continue
            np_s_idx = get_sign_index(n_lon)
            if p_s_idx == np_s_idx:
                effects.append(
                    f"Progressed {p} conjuncts natal {np}: Triggers {p}-{np} combination results this year."
                )

        if effects:
            report["Progressed_Positions"][p] = {
                "Natal_Sign": ZODIAC_SIGNS[n_s_idx],
                "Progressed_Sign": ZODIAC_SIGNS[p_s_idx],
                "Effects": effects,
            }

    return report
