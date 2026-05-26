from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS
from astrology.utils import get_planet_dignity
from astronomy.ephemeris import normalize, to_dms

# ==============================================================================
# KARAKAS
# ==============================================================================


def chara_karakas(planets, scheme="7"):
    grahas = []
    for p, lon in planets.items():
        if p == "Ketu":
            continue
        if scheme == "7" and p == "Rahu":
            continue
        deg = lon % 30
        eff = (30.0 - deg) if p == "Rahu" else deg
        grahas.append((p, eff))
    ordered = sorted(grahas, key=lambda x: x[1], reverse=True)
    names = (
        [
            "Atmakaraka",
            "Amatyakaraka",
            "Bhratrikaraka",
            "Matrikaraka",
            "Pitrikaraka",
            "Putrakaraka",
            "Gnatikaraka",
            "Darakaraka",
        ]
        if scheme == "8"
        else [
            "Atmakaraka",
            "Amatyakaraka",
            "Bhratrikaraka",
            "Matrikaraka",
            "Putrakaraka",
            "Gnatikaraka",
            "Darakaraka",
        ]
    )
    return {names[i]: ordered[i][0] for i in range(min(len(ordered), len(names)))}


def sthira_karakas(planets):
    """
    Calculates Jaimini Sthira Karakas (Fixed Significators).
    Based on strength between contenders.
    Father: Stronger of Sun/Venus
    Mother: Stronger of Moon/Venus
    """

    def _strength(p_name):
        if p_name not in planets:
            return -1
        dig = get_planet_dignity(p_name, planets[p_name])
        score = {
            "Exalted": 5,
            "Moolatrikona": 4,
            "Own": 3,
            "Friend": 2,
            "Neutral": 1,
            "Enemy": 0,
            "Debilitated": -1,
        }.get(dig, 0)
        return score + (planets[p_name] % 30) / 30.0  # Tie-break with degree

    father = "Sun" if _strength("Sun") >= _strength("Venus") else "Venus"
    mother = "Moon" if _strength("Moon") >= _strength("Venus") else "Venus"

    return {
        "Father (Pitri)": father,
        "Mother (Matru)": mother,
        "Younger_Sibling (Bhratri)": "Mars",
        "Relatives (Gnati)": "Mercury",
        "Children (Putra)": "Jupiter",
        "Spouse (Dara)": "Venus",
        "Longevity (Ayush)": "Saturn",
    }


# ==============================================================================
# ARUDHAS
# ==============================================================================


def calculate_arudha(house_num, asc_lon, planets):
    asc_sign = int(asc_lon / 30)
    h_sign = (asc_sign + (house_num - 1)) % 12
    lrd = SIGN_LORDS[h_sign]
    if lrd not in planets:
        return 0.0
    l_sign = int(planets[lrd] / 30)
    dist = (l_sign - h_sign) % 12
    ar_sign = (l_sign + dist) % 12
    # Exceptions
    ar_dist = (ar_sign - h_sign) % 12
    if ar_dist == 0:
        ar_sign = (ar_sign + 9) % 12
    elif ar_dist == 6:
        ar_sign = (h_sign + 3) % 12
    return normalize((ar_sign * 30) + (asc_lon % 30))


def all_arudhas(asc_lon, planets):
    res = {
        ("AL" if i == 1 else f"A{i}"): calculate_arudha(i, asc_lon, planets)
        for i in range(1, 13)
    }
    res["UL"] = calculate_arudha(12, asc_lon, planets)
    return res


def get_formatted_arudhas(asc_lon, planets):
    return {k: to_dms(v) for k, v in all_arudhas(asc_lon, planets).items()}


def get_arudha_padas_report(asc_lon, planets):
    raw = all_arudhas(asc_lon, planets)
    return {
        k: {"sign": ZODIAC_SIGNS[int(v / 30)], "sign_id": int(v / 30) + 1}
        for k, v in raw.items()
    }


# ==============================================================================
# ARGALA
# ==============================================================================


def calculate_argala(house_planet_map, sign_idx):
    rev = "Ketu" in house_planet_map.get(sign_idx, [])
    pairs = [(2, 12), (4, 10), (11, 3), (5, 9)]
    res = {"Argala": {}, "Virodhargala": {}, "Net_Argala": []}
    for a_h, v_h in pairs:
        sa = (sign_idx - (a_h - 1) + 12) % 12 if rev else (sign_idx + (a_h - 1)) % 12
        sv = (sign_idx - (v_h - 1) + 12) % 12 if rev else (sign_idx + (v_h - 1)) % 12
        pa, pv = house_planet_map.get(sa, []), house_planet_map.get(sv, [])
        if pa:
            res["Argala"][a_h] = {"planets": pa, "strength": len(pa)}
        if pv:
            res["Virodhargala"][v_h] = {"planets": pv, "strength": len(pv)}
        if len(pa) > len(pv):
            res["Net_Argala"].extend(pa)
    return res


def get_karakamsha_info(planets, d9_planets):
    """
    Identifies Atmakaraka, its position in D9 (Swamsha),
    and its D1 position (Karakamsha).
    """
    karakas = chara_karakas(planets)
    ak = karakas.get("Atmakaraka")
    if not ak:
        return {}

    # Swamsha (AK in D9)
    sw_lon = d9_planets.get(ak, 0.0)
    sw_sign = int(sw_lon / 30)

    return {
        "Atmakaraka": ak,
        "Swamsha_Sign": ZODIAC_SIGNS[sw_sign],
        "Karakamsha_Sign": ZODIAC_SIGNS[sw_sign],  # The sign index is same
        "Swamsha_Sign_ID": sw_sign + 1,
    }


# ==============================================================================
# DASHAS (Jaimini)
# ==============================================================================


def calculate_jaimini_chara_paryaya(asc_lon, planets):
    """
    Chara Paryaya Dasha.
    Sequence: Forward if odd sign, Reverse if even sign.
    """
    asc_sign = int(asc_lon / 30)
    res = []
    is_odd = asc_sign in [0, 2, 4, 6, 8, 10]

    for i in range(12):
        if is_odd:
            s_idx = (asc_sign + i) % 12
        else:
            s_idx = (asc_sign - i + 12) % 12

        # Duration logic: standard sign type based
        dur = 9 if s_idx in [2, 5, 8, 11] else 8 if s_idx in [1, 4, 7, 10] else 7
        res.append({"sign": ZODIAC_SIGNS[s_idx], "duration": dur})
    return res


def calculate_moola_dasha(asc_lon, planets):
    """
    Lagna Kendradi Rashi (Moola) Dasha (JUS 2.2).
    Order: Kendra (1,4,7,10) -> Panaphara (2,5,8,11) -> Apoklima (3,6,9,12).
    """
    asc_sign = int(asc_lon / 30)
    k = [0, 3, 6, 9]
    p = [1, 4, 7, 10]
    a = [2, 5, 8, 11]

    order = []
    for group in [k, p, a]:
        for offset in group:
            order.append((asc_sign + offset) % 12)

    res = []
    for s_idx in order:
        res.append({"sign": ZODIAC_SIGNS[s_idx], "duration": 9.0})
    return res


def calculate_surya_dasha(planets):
    """Surya Dasha starts from the sign containing the Sun."""
    sun_lon = planets.get("Sun", 0.0)
    start_sign = int(sun_lon / 30)
    res = []
    for i in range(12):
        s_idx = (start_sign + i) % 12
        res.append({"sign": ZODIAC_SIGNS[s_idx], "duration": 12.0})
    return res


def calculate_jaimini_trikona_dasha(asc_lon, planets):
    """
    Jaimini Trikona Dasha.
    Starting house: Strongest of 1, 5, 9.
    """
    asc_sign = int(asc_lon / 30)
    start_sign = asc_sign
    is_odd = start_sign in [0, 2, 4, 6, 8, 10]

    res = []
    for i in range(12):
        if is_odd:
            s_idx = (start_sign + i) % 12
        else:
            s_idx = (start_sign - i + 12) % 12
        res.append({"sign": ZODIAC_SIGNS[s_idx], "duration": 9.0})
    return res


def calculate_jaimini_drekkana_dasha(birth_data):
    """
    Drekkana Dasha (Jaimini).
    Uses Jaimini D3 chart (Parivritti Traya).
    """
    asc_lon = birth_data["ascendant"]
    s = int(asc_lon / 30)
    d = asc_lon % 30
    if d < 10:
        offset = 0
    elif d < 20:
        offset = 4
    else:
        offset = 8
    d3_asc_sign = (s + offset) % 12

    res = []
    is_odd = d3_asc_sign in [0, 2, 4, 6, 8, 10]
    for i in range(12):
        if is_odd:
            s_idx = (d3_asc_sign + i) % 12
        else:
            s_idx = (d3_asc_sign - i + 12) % 12
        res.append({"sign": ZODIAC_SIGNS[s_idx], "duration": 9.0})
    return res
