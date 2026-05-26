"""
Jaimini Sources of Strength (BPHS/Jaimini Sutras)
Determines the stronger of two signs/planets.
"""

from astrology.constants import DUAL_SIGNS, FIXED_SIGNS, ODD_SIGNS
from astrology.jaimini import chara_karakas
from astrology.utils import get_planet_dignity, get_sign, get_sign_lord


def get_sign_occupants(sign_idx, planets):
    return [
        p
        for p, lon in planets.items()
        if get_sign(lon) == sign_idx and p not in ["Rahu", "Ketu"]
    ]


def get_jaimini_dignity_score(planet, lon):
    d = get_planet_dignity(planet, lon)
    scores = {
        "Exalted": 5,
        "Moolatrikona": 4,
        "Own": 3,
        "GreatFriend": 2,
        "Friend": 2,
        "Neutral": 1,
        "Enemy": 0,
        "GreatEnemy": 0,
        "Debilitated": -1,
    }
    return scores.get(d, 1)


def get_chara_karaka_rank(planet, karakas):
    # AK=1, AmK=2 ... DK=7/8. Higher rank (lower number) is stronger.
    order = [
        "Atmakaraka",
        "Amatyakaraka",
        "Bhratrikaraka",
        "Matrikaraka",
        "Pitrikaraka",
        "Putrakaraka",
        "Gnatikaraka",
        "Darakaraka",
    ]
    for i, k_name in enumerate(order):
        if karakas.get(k_name) == planet:
            return 8 - i  # 8=AK (Strongest), 1=DK
    return 0


def get_sign_strength_details(sign_idx, planets, karakas):
    """
    Calculates raw strength components for a sign.
    """
    occupants = get_sign_occupants(sign_idx, planets)
    num_occupants = len(occupants)

    # Dignity Sum
    dignity_sum = sum([get_jaimini_dignity_score(p, planets[p]) for p in occupants])

    # Natural Strength
    if sign_idx in DUAL_SIGNS:
        nat_strength = 3
    elif sign_idx in FIXED_SIGNS:
        nat_strength = 2
    else:
        nat_strength = 1

    # Lord Dignity
    lord = get_sign_lord(sign_idx)
    lord_score = 0
    if lord in planets:
        lord_score = get_jaimini_dignity_score(lord, planets[lord])

    # Chara Karaka Sum
    ck_score = sum([get_chara_karaka_rank(p, karakas) for p in occupants])

    return {
        "num_occupants": num_occupants,
        "dignity_sum": dignity_sum,
        "nat_strength": nat_strength,
        "lord_score": lord_score,
        "ck_score": ck_score,
    }


def find_stronger_sign(s1, s2, planets, karakas=None):
    """
    Determines the stronger of two signs based on Jaimini rules.
    Returns the index of the stronger sign.
    """
    if karakas is None:
        karakas = chara_karakas(planets)

    stats1 = get_sign_strength_details(s1, planets, karakas)
    stats2 = get_sign_strength_details(s2, planets, karakas)

    # 1. Number of Planets
    if stats1["num_occupants"] > stats2["num_occupants"]:
        return s1
    if stats2["num_occupants"] > stats1["num_occupants"]:
        return s2

    # 2. Planetary Dignity (Tungadi)
    if stats1["dignity_sum"] > stats2["dignity_sum"]:
        return s1
    if stats2["dignity_sum"] > stats1["dignity_sum"]:
        return s2

    # 3. Natural Strength (Dual > Fixed > Movable)
    if stats1["nat_strength"] > stats2["nat_strength"]:
        return s1
    if stats2["nat_strength"] > stats1["nat_strength"]:
        return s2

    # 4. Lord's Dignity
    if stats1["lord_score"] > stats2["lord_score"]:
        return s1
    if stats2["lord_score"] > stats1["lord_score"]:
        return s2

    # 5. Chara Karakattwa (AK associated is stronger)
    if stats1["ck_score"] > stats2["ck_score"]:
        return s1
    if stats2["ck_score"] > stats1["ck_score"]:
        return s2

    # 6. Odd/Even Lord (Prativeshika)
    # Odd Sign with Lord in Even > Odd with Lord in Odd
    # Even Sign with Lord in Odd > Even with Lord in Even
    # Simplified: Lord in Different Parity > Lord in Same Parity?
    # Logic: Contrast increases strength.

    def get_parity_score(s_idx):
        lord = get_sign_lord(s_idx)
        if lord not in planets:
            return 0
        l_sign = get_sign(planets[lord])
        s_odd = s_idx in ODD_SIGNS
        l_odd = l_sign in ODD_SIGNS
        return 1 if s_odd != l_odd else 0

    p1 = get_parity_score(s1)
    p2 = get_parity_score(s2)

    if p1 > p2:
        return s1
    if p2 > p1:
        return s2

    # Fallback: Zodiac Order (Higher index stronger? Or Lagna relative?)
    # Usually Anti-Zodiacal for even?
    # Let's default to s1 (First provided) or s1 if s1 > s2
    return s1
