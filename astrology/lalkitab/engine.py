
from astrology.yogas.utils import get_house_num_from_lagna, get_sign
from astrology.lalkitab.constants import ARTIFICIAL_PLANETS, HOUSE_SIGNIFICATORS_LK

def calculate_lk_chart(planets, asc_sign):
    """
    Lal Kitab Chart: Houses aligned with Signs (Aries=1).
    Returns mapping of Planet -> House Number (1-12).
    """
    lk_positions = {}
    for p, lon in planets.items():
        sign = get_sign(lon)
        h_num = get_house_num_from_lagna(sign, asc_sign)
        lk_positions[p] = h_num
    return lk_positions

def detect_artificial_planets(lk_positions):
    """
    Detects Masnui Grah (Artificial Planets) formed by conjunction in same house.
    """
    house_occupants = {}
    for p, h in lk_positions.items():
        if h not in house_occupants: house_occupants[h] = []
        house_occupants[h].append(p)
        
    artificial_list = []
    
    for h, occupants in house_occupants.items():
        occ_set = set(occupants)
        # Check all defined pairs
        for (p1, p2), result in ARTIFICIAL_PLANETS.items():
            if p1 in occ_set and p2 in occ_set:
                artificial_list.append({
                    "components": (p1, p2),
                    "result_planet": result,
                    "house": h,
                    "description": f"Creation of Artificial {result} due to {p1}-{p2} conjunction in House {h}."
                })
                
    return artificial_list

def check_blind_horoscope(lk_positions):
    """
    Checks for:
    1. Blind Horoscope (Andha Teva): 10th Occ, 4th Empty.
    2. Half-Blind (Ratandha/Adhi Andha): Sun in 4, Saturn in 7.
    """
    planets_in_10 = [p for p, h in lk_positions.items() if h == 10]
    planets_in_4 = [p for p, h in lk_positions.items() if h == 4]
    planets_in_7 = [p for p, h in lk_positions.items() if h == 7]
    
    blind_status = {
        "is_blind": False, 
        "is_half_blind": False,
        "description": []
    }
    
    # 1. Full Blind
    if planets_in_10 and not planets_in_4:
        blind_status["is_blind"] = True
        blind_status["description"].append(
            "Blind Horoscope: 10th House occupied while 4th House is empty. Career/Respect may suffer."
        )
        
    # 2. Half Blind
    if "Sun" in planets_in_4 and "Saturn" in planets_in_7:
        blind_status["is_half_blind"] = True
        blind_status["description"].append(
            "Half-Blind (Ratandha): Sun in 4th and Saturn in 7th. Difficulties for spouse/partners."
        )
        
    return blind_status

def check_dharmi_teva(lk_positions):
    """
    Checks for Dharmi Teva (Righteous Chart).
    1. Saturn + Jupiter Conjunction (any house).
    2. Rahu or Ketu in 4th House.
    """
    is_dharmi = False
    reasons = []
    
    # 1. Sat + Jup
    house_occupants = {}
    for p, h in lk_positions.items():
        if h not in house_occupants: house_occupants[h] = []
        house_occupants[h].append(p)
        
    for h, occ in house_occupants.items():
        if "Saturn" in occ and "Jupiter" in occ:
            is_dharmi = True
            reasons.append(f"Saturn-Jupiter Conjunction in House {h}")
            
    # 2. Nodes in 4th
    for p in ["Rahu", "Ketu"]:
        if lk_positions.get(p) == 4:
            is_dharmi = True
            reasons.append(f"{p} in 4th House")
            
    return {"is_dharmi": is_dharmi, "reasons": reasons}
