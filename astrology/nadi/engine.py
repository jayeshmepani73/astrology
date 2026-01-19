
from astrology.constants import MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS

# -----------------------------------------------------------------------------
# NADI PROGRESSION
# -----------------------------------------------------------------------------

def calculate_nadi_progression(planet_name, natal_lon, age_years):
    """
    Calculates the Progressed Longitude of a planet based on Nadi Age Progression.
    
    Rates:
    - Jupiter: 1 Sign (30 deg) per Year. (12 Year Cycle)
    - Saturn: 1 Sign (30 deg) per 2.5 Years. (30 Year Cycle) => 12 degrees per year.
    - Sun: 1 Sign per Month? (Usually Nadi mainly progresses Jup/Sat/Rahu/Ketu).
      We will implement Jupiter and Saturn primarily.
      
    Args:
        planet_name (str): "Jupiter" or "Saturn"
        natal_lon (float): Natal longitude (0-360)
        age_years (float): Current age in years.
        
    Returns:
        float: Progressed Longitude (0-360)
    """
    if planet_name == "Jupiter":
        # Rate: 30 degrees per year
        movement = age_years * 30.0
    elif planet_name == "Saturn":
        # Rate: 30 degrees / 2.5 years = 12 degrees per year
        movement = age_years * 12.0
    elif planet_name == "Rahu":
        # Rate: Retrograde? Nadi Rahu progression is complex. 
        # Often approx 18 months per sign (like transit) or fixed symbolic.
        # Placeholder for future.
        return natal_lon
    else:
        # Default/unsupported
        return natal_lon
        
    progressed_lon = (natal_lon + movement) % 360
    return progressed_lon

# -----------------------------------------------------------------------------
# NADIAMSA (D-150) CALCULATION
# -----------------------------------------------------------------------------

def calculate_d150_nadiamsa(lon):
    """
    Calculates the Nadiamsa (D-150) segment index (1-150).
    
    Rules:
    - Each Sign (30 deg) divided into 150 parts.
    - Each Part = 30 / 150 = 0.2 degrees = 12 arc minutes.
    
    Counting:
    - Movable (Chara): 0 -> 30 (1 to 150)
    - Fixed (Sthira): 30 -> 0 (1 to 150) i.e. Reverse.
    - Dual (Dwiswabhava): 
        - 15 -> 30 (1 to 75)
        - 0 -> 15 (76 to 150)
        
    Args:
        lon (float): Longitude (0-360)
        
    Returns:
        dict: {
            "sign_index": int,
            "d150_number": int, # 1-150
            "start_deg_in_sign": float,
            "end_deg_in_sign": float
        }
    """
    part_size = 0.2 # degrees
    
    sign_idx = int(lon / 30)
    deg_in_sign = lon % 30
    
    # Raw part index (0-based, 0 to 149) simply by dividing position by size
    # But we must respect the counting direction.
    
    nadi_num = 0
    
    if sign_idx in MOVABLE_SIGNS:
        # Forward: 0->30
        # Part 1 is 0.0 to 0.2
        # deg / 0.2 -> 0.xxx -> int(0) -> +1 = 1
        nadi_num = int(deg_in_sign / part_size) + 1
        
    elif sign_idx in FIXED_SIGNS:
        # Reverse: 30->0
        # Part 1 is 29.8 to 30.0
        # Formula: 150 - int(deg / 0.2)
        # Check edge case: 30.0 -> 150? No, 29.99 is 150th slot (0-based 149).
        # int(30/0.2) = 150. 
        # Let's map 0-149 first.
        
        raw_idx = int(deg_in_sign / part_size) # 0 to 149
        if raw_idx >= 150: raw_idx = 149 # Cap at max
        
        # Reverse mapping:
        # If deg=29.9 (raw 149), number should be 1.
        # If deg=0.1 (raw 0), number should be 150.
        # Formula: 150 - raw_idx
        nadi_num = 150 - raw_idx
        
    elif sign_idx in DUAL_SIGNS:
        # Dual:
        # 1 to 75 covers 15.0 to 30.0
        # 76 to 150 covers 0.0 to 15.0
        
        if deg_in_sign >= 15.0:
            # First Half of Counting (1-75) which is physically 2nd half of sign
            # Starts at 15.0 -> 1
            # 15.0 to 15.2 -> 1
            remaining_deg = deg_in_sign - 15.0
            nadi_num = int(remaining_deg / part_size) + 1
            # Standard logic.
            
        else:
            # Second Half of Counting (76-150) which is physically 1st half of sign
            # Starts at 0.0 -> 76
            # 0.0 to 0.2 -> 76
            nadi_num = 76 + int(deg_in_sign / part_size)
            
    # Safety clamp
    if nadi_num < 1: nadi_num = 1
    if nadi_num > 150: nadi_num = 150
            
    return {
        "sign_index": sign_idx,
        "d150_number": nadi_num,
        "note": "Nadi Amsa Number (1-150)"
    }
