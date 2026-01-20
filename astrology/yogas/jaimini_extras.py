from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS
from astrology.yogas.utils import get_sign

def calculate_arudha_padas(asc_sign, planets):
    """
    Calculates Arudha Padas (A1 to A12) for all 12 houses.
    Rule:
    1. Count from House to Lord.
    2. Count same distance from Lord.
    3. Exception: If result is in House itself or 7th from it, jump 10 signs.
    """
    padas = {}
    
    for h in range(12): # 0 to 11 (House Index)
        # House Sign
        house_sign = (asc_sign + h) % 12
        
        # Lord
        lord_name = SIGN_LORDS[house_sign]
        lord_lon = planets[lord_name]
        lord_sign = int(lord_lon / 30)
        
        # Distance (House to Lord)
        dist = (lord_sign - house_sign) % 12 
        # Note: If lord is in same house, dist=0.
        
        # Provisional Arudha
        prov_sign = (lord_sign + dist) % 12
        
        # Exceptions
        # If Prov is House (dist + dist = 0 or 12 or 24)
        # i.e. dist=0 -> Prov=House.
        # If Prov is 7th (dist + dist = 6 or 18) -> Prov is opp.
        
        # Check relative to HOUSE
        rel_pos = (prov_sign - house_sign) % 12
        
        if rel_pos == 0 or rel_pos == 6:
            # Exception: Jump 10 signs from Prov
            final_sign = (prov_sign + 9) % 12 # +10th house is +9 index
        else:
            final_sign = prov_sign
            
        label = f"A{h+1}"
        if h == 0: label += " (AL)"
        if h == 11: label += " (UL)"
        
        padas[label] = {
            "sign": ZODIAC_SIGNS[final_sign],
            "sign_id": final_sign + 1
        }
        
    return padas
