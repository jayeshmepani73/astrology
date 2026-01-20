
from astronomy.ephemeris import normalize, to_dms
from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS

# ==============================================================================
# KARAKAS
# ==============================================================================

def chara_karakas(planets, scheme="7"):
    grahas = []
    for p, lon in planets.items():
        if p == "Ketu": continue
        if scheme == "7" and p == "Rahu": continue
        deg = lon % 30
        eff = (30.0 - deg) if p == "Rahu" else deg
        grahas.append((p, eff))
    ordered = sorted(grahas, key=lambda x: x[1], reverse=True)
    names = ["Atmakaraka", "Amatyakaraka", "Bhratrikaraka", "Matrikaraka", "Pitrikaraka", "Putrakaraka", "Gnatikaraka", "Darakaraka"] if scheme == "8" else \
            ["Atmakaraka", "Amatyakaraka", "Bhratrikaraka", "Matrikaraka", "Putrakaraka", "Gnatikaraka", "Darakaraka"]
    return {names[i]: ordered[i][0] for i in range(min(len(ordered), len(names)))}

# ==============================================================================
# ARUDHAS
# ==============================================================================

def calculate_arudha(house_num, asc_lon, planets):
    asc_sign = int(asc_lon / 30)
    h_sign = (asc_sign + (house_num - 1)) % 12
    lrd = SIGN_LORDS[h_sign]
    if lrd not in planets: return 0.0
    l_sign = int(planets[lrd] / 30)
    dist = (l_sign - h_sign) % 12
    ar_sign = (l_sign + dist) % 12
    # Exceptions
    ar_dist = (ar_sign - h_sign) % 12
    if ar_dist == 0: ar_sign = (ar_sign + 9) % 12
    elif ar_dist == 6: ar_sign = (h_sign + 3) % 12
    return normalize((ar_sign * 30) + (asc_lon % 30))

def all_arudhas(asc_lon, planets):
    res = {("AL" if i == 1 else f"A{i}"): calculate_arudha(i, asc_lon, planets) for i in range(1, 13)}
    res["UL"] = calculate_arudha(12, asc_lon, planets)
    return res

def get_formatted_arudhas(asc_lon, planets):
    return {k: to_dms(v) for k, v in all_arudhas(asc_lon, planets).items()}

def get_arudha_padas_report(asc_lon, planets):
    raw = all_arudhas(asc_lon, planets)
    return {k: {"sign": ZODIAC_SIGNS[int(v/30)], "sign_id": int(v/30)+1} for k, v in raw.items()}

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
        if pa: res["Argala"][a_h] = pa
        if pv: res["Virodhargala"][v_h] = pv
        if len(pa) > len(pv): res["Net_Argala"].extend(pa)
    return res
