"""
Jaimini Longevity (Brahma, Rudra, Maheshwara)
"""

from astrology.utils import (
    get_sign,
    get_house_num_from_lagna,
    get_sign_lord,
    get_planet_dignity,
)
from astrology.jaimini.strength import find_stronger_sign, get_sign_occupants
from astrology.jaimini import chara_karakas
from astrology.constants import PLANETS_LIST


def calculate_brahma(planets, asc_lon, gender="Male", karakas=None):
    """
    Calculates Brahma Graha.
    1. Stronger of Lagna vs 7th.
    2. From that, lords of 6, 8, 12.
    3. Exclude Sat/Rahu/Ketu OR Replace them:
       - Sat -> Mars, Rahu -> Mercury, Ketu -> Jupiter (Some traditions).
       - BPHS Ch 76: "If Saturn is lord of 8th, ignore it and take others?"
       - Standard Jaimini: Exclude and move to next candidate or fallback to benefics.
       - Let's implement the Replacement/Exclusion logic cleanly.
    """
    if karakas is None:
        karakas = chara_karakas(planets)

    s_asc = int(asc_lon / 30)
    s_7th = (s_asc + 6) % 12

    # 1. Stronger of Lagna vs 7th
    stronger_base = find_stronger_sign(s_asc, s_7th, planets, karakas)

    # 2. Lords of 6, 8, 12 from Stronger Base
    s_indices = [
        (stronger_base + 5) % 12,
        (stronger_base + 7) % 12,
        (stronger_base + 11) % 12,
    ]

    candidates = []
    for s in s_indices:
        lord = get_sign_lord(s)

        # 3. Handle Exclusions (Saturn, Rahu, Ketu)
        # Standard Rule: Brahma cannot be Saturn, Rahu or Ketu.
        if lord in ["Saturn", "Rahu", "Ketu"]:
            # Replacement:
            if lord == "Saturn":
                lord = "Mars"
            elif lord == "Rahu":
                lord = "Mercury"
            elif lord == "Ketu":
                lord = "Jupiter"

        if lord not in planets:
            continue

        # 4. Odd/Even Preference (Jaimini Sutras)
        # Men: Planet in Odd Sign.
        # Women: Planet in Even Sign.
        p_sign = int(planets[lord] / 30)
        is_odd = (
            p_sign % 2 == 0
        )  # 0, 2, 4... (Aries is 0, which is Odd Footed but numerically even in index)
        # Wait, Signs 0, 2, 4, 6, 8, 10 are ODD (Aries, Gemini...).
        # So p_sign % 2 == 0 means ODD.

        match_gender = False
        if gender == "Male" and p_sign % 2 == 0:
            match_gender = True
        if gender == "Female" and p_sign % 2 != 0:
            match_gender = True

        # Rank by Gender Match first, then by Sign Strength
        candidates.append({"name": lord, "sign": p_sign, "gender_match": match_gender})

    if not candidates:
        return {
            "planet": "None",
            "reasoning": "No eligible Brahma candidates found after applying exclusions for Saturn, Rahu, and Ketu.",
        }

    # 5. Selection Priority
    # Priority A: Gender Match candidates.
    # Priority B: If multiple gender matches, use Sign Strength (find_stronger_sign).

    match_list = [c for c in candidates if c["gender_match"]]
    pool = (
        match_list if match_list else candidates
    )  # Fallback to non-gender matches if none match

    best_c = pool[0]
    for i in range(1, len(pool)):
        c1, c2 = best_c, pool[i]
        s1, s2 = c1["sign"], c2["sign"]

        winner_s = find_stronger_sign(s1, s2, planets, karakas)
        if winner_s == s2:
            best_c = c2
        elif winner_s == s1:
            pass
        else:
            # Tie break: Highest Degrees
            if (planets[c2["name"]] % 30) > (planets[c1["name"]] % 30):
                best_c = c2

    return {
        "planet": best_c["name"],
        "reasoning": f"{best_c['name']} won the Brahma calculation: The strongest eligible lord of the 6th/8th/12th house evaluated from the stronger of either the Ascendant or the 7th house.",
    }


def calculate_maheshwara(planets, karakas=None):
    """
    Calculates Maheshwara.
    1. Lord of 8th from AK.
    2. Exalt/Own > 6th/12th.
    3. Rahu/Ketu with AK -> 6th from Sun.
    """
    if karakas is None:
        karakas = chara_karakas(planets)

    ak = karakas["Atmakaraka"]
    ak_lon = planets[ak]
    s_ak = int(ak_lon / 30)

    # Check Rahu/Ketu with AK
    ak_occupants = get_sign_occupants(
        s_ak, planets
    )  # Excludes R/K in helper, check manually

    has_nodes = False
    for node in ["Rahu", "Ketu"]:
        if node in planets:
            if int(planets[node] / 30) == s_ak:
                has_nodes = True

    if has_nodes:
        # 6th from Sun
        s_sun = int(planets["Sun"] / 30)
        s_6_sun = (s_sun + 5) % 12
        lord = get_sign_lord(s_6_sun)
        return {
            "planet": lord,
            "reasoning": f"Atmakaraka ({ak}) is conjunct Rahu/Ketu. According to Jaimini Sutras, Maheshwara defaults to {lord}, the 6th lord from the Sun.",
        }

    # Normal: 8th from AK
    s_8_ak = (s_ak + 7) % 12
    maheshwara = get_sign_lord(s_8_ak)

    return {
        "planet": maheshwara,
        "reasoning": f"{maheshwara} is Maheshwara because it is the lord of the 8th house from the Atmakaraka ({ak}).",
    }


def calculate_rudra(planets, asc_lon, karakas=None):
    """
    Calculates Rudra (Prani Rudra).
    Stronger of Lord of 8th vs Lord of 2nd (from Lagna).
    """
    if karakas is None:
        karakas = chara_karakas(planets)

    s_asc = int(asc_lon / 30)
    s_2 = (s_asc + 1) % 12
    s_8 = (s_asc + 7) % 12

    l2 = get_sign_lord(s_2)
    l8 = get_sign_lord(s_8)

    if l2 not in planets or l8 not in planets:
        res = l8 if l8 in planets else l2
        return {
            "planet": res,
            "reasoning": f"Only {res} is a valid planetary entity out of the 2nd and 8th lords. It becomes the Rudra.",
        }

    # Compare strengths
    s_l2 = get_sign(planets[l2])
    s_l8 = get_sign(planets[l8])

    winner_s = find_stronger_sign(s_l2, s_l8, planets, karakas)

    if winner_s == s_l2:
        return {
            "planet": l2,
            "reasoning": f"{l2} is the lord of the 2nd house and is mathematically stronger than the 8th lord {l8} by structural sign strength rules. Thus it functions as Prani Rudra (Stronger Destroyer).",
        }
    return {
        "planet": l8,
        "reasoning": f"{l8} is the lord of the 8th house and is mathematically stronger than the 2nd lord {l2} by structural sign strength rules. Thus it functions as Prani Rudra (Stronger Destroyer).",
    }


def calculate_jaimini_3pair_longevity(planets, asc_lon, hl_lon):
    """
    Jaimini 3-Pairs Longevity Method.
    Returns: 'Short', 'Middle', or 'Long'.
    """
    from astrology.constants import MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS
    from astrology.utils import get_house_lord

    def _get_type(s_idx):
        if s_idx in MOVABLE_SIGNS:
            return "Movable"
        if s_idx in FIXED_SIGNS:
            return "Fixed"
        return "Dual"

    def _pair_indicator(s1, s2):
        t1, t2 = _get_type(s1), _get_type(s2)
        combo = sorted([t1, t2])
        # Combo logic:
        if combo == ["Movable", "Movable"]:
            return "Long"
        if combo == ["Fixed", "Movable"]:
            return "Middle"
        if combo == ["Dual", "Movable"]:
            return "Short"
        if combo == ["Fixed", "Fixed"]:
            return "Short"
        if combo == ["Dual", "Fixed"]:
            return "Long"
        if combo == ["Dual", "Dual"]:
            return "Middle"
        return "Middle"  # Fallback

    # Pair 1: Lagna Lord & 8th Lord
    asc_sign = int(asc_lon / 30)
    l1 = get_house_lord(1, asc_sign)
    l8 = get_house_lord(8, asc_sign)
    # Exception: If L1 and L8 are same, use 8th from 8th (3rd)
    if l1 == l8:
        l8 = get_house_lord(3, asc_sign)

    p1_res = "Unknown"
    if l1 in planets and l8 in planets:
        p1_res = _pair_indicator(int(planets[l1] / 30), int(planets[l8] / 30))

    # Pair 2: Moon & Saturn
    p2_res = "Unknown"
    if "Moon" in planets and "Saturn" in planets:
        p2_res = _pair_indicator(int(planets["Moon"] / 30), int(planets["Saturn"] / 30))

    # Pair 3: Lagna & Hora Lagna
    p3_res = _pair_indicator(asc_sign, int(hl_lon / 30))

    # Consolidation
    results = [p1_res, p2_res, p3_res]
    counts = {
        "Short": results.count("Short"),
        "Middle": results.count("Middle"),
        "Long": results.count("Long"),
    }

    # 2/3 Majority
    final = max(counts, key=counts.get)

    # Tie-breaking if all different
    if all(v == 1 for v in counts.values()):
        # Preference: Lagna/HL
        final = p3_res
        # Special: If Moon in 1 or 7, Moon/Saturn wins
        moon_h = ((int(planets["Moon"] / 30) - asc_sign) % 12) + 1
        if moon_h in [1, 7]:
            final = p2_res

    return {
        "indications": {"LL_8L": p1_res, "Moon_Saturn": p2_res, "Lagna_HL": p3_res},
        "final_longevity": final,
    }
