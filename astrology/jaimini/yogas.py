
"""
Jaimini Yogada & Yogas
"""

from astrology.yogas.utils import get_sign, get_house_num_from_lagna, get_sign_lord, check_aspect_by_planet
from astrology.jaimini.strength import get_sign_strength_details
from astrology.constants import JAIMINI_RASHI_ASPECTS

def get_rashi_aspects(sign_idx):
    return JAIMINI_RASHI_ASPECTS.get(sign_idx, [])

def check_rashi_aspect(aspecting_sign, aspected_sign):
    return aspected_sign in get_rashi_aspects(aspecting_sign)

def calculate_yogada(planets, asc_lon, charts=None):
    """
    Identifies Yogada planets.
    1. Aspects Lagna (D1) AND Moon (D1).
    2. Aspects Lagna (D1) AND Lagna (D9).
    Using Jaimini Rashi Drishti.
    """
    # 1. Get Signs
    s_asc = int(asc_lon / 30)
    s_moon = int(planets["Moon"] / 30)
    
    yogadas = []
    
    for p, lon in planets.items():
        s_p = int(lon / 30)
        
        # Check Aspect on Lagna
        # Planet is in s_p. Does s_p aspect s_asc?
        # OR is p in s_asc? (Conjunction counts as association/aspect in Jaimini often)
        # Jaimini: "Aspects". Usually includes conjunction.
        
        aspects_lagna = (s_p == s_asc) or check_rashi_aspect(s_p, s_asc)
        aspects_moon = (s_p == s_moon) or check_rashi_aspect(s_p, s_moon)
        
        if aspects_lagna and aspects_moon:
            yogadas.append({"planet": p, "type": "Lagna + Moon (D1)"})
            continue # Found one type
            
        # Check D9 Lagna
        if charts and "D9" in charts and "Ascendant" in charts["D9"]:
            s_asc_d9 = int(charts["D9"]["Ascendant"] / 30)
            # Planet p in D9 position
            lon_p_d9 = charts["D9"].get(p)
            if lon_p_d9 is not None:
                s_p_d9 = int(lon_p_d9 / 30)
                aspects_lagna_d1 = (s_p == s_asc) or check_rashi_aspect(s_p, s_asc)
                aspects_lagna_d9 = (s_p_d9 == s_asc_d9) or check_rashi_aspect(s_p_d9, s_asc_d9)
                if aspects_lagna_d1 and aspects_lagna_d9:
                    yogadas.append({"planet": p, "type": "Lagna(D1) + Lagna (D9)"})
                    continue

        # Check D3 Lagna
        if charts and "D3" in charts and "Ascendant" in charts["D3"]:
            s_asc_d3 = int(charts["D3"]["Ascendant"] / 30)
            lon_p_d3 = charts["D3"].get(p)
            if lon_p_d3 is not None:
                s_p_d3 = int(lon_p_d3 / 30)
                # aspects_lagna_d1 is already computed? No, need scope or re-calc
                aspects_lagna_d1 = (s_p == s_asc) or check_rashi_aspect(s_p, s_asc)
                aspects_lagna_d3 = (s_p_d3 == s_asc_d3) or check_rashi_aspect(s_p_d3, s_asc_d3)
                if aspects_lagna_d1 and aspects_lagna_d3:
                    yogadas.append({"planet": p, "type": "Lagna(D1) + Lagna (D3)"})
                    
    return yogadas
