from astrology.constants import ZODIAC_SIGNS
from astronomy.ephemeris import normalize

def calculate_patyayini_dasha(planets, ascendant):
    """
    Calculates Patyayini Dasha for Tajika (Varshphal).
    
    Logic:
    1.  Crucial Planets: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Ascendant.
    2.  Krishnamsha: Calculate absolute degrees in sign (0-30).
    3.  Correction: Subtract Moon's Krishnamsha from all others. If result < 0, add 12 signs (360 deg)? 
        Actually standard Patyayini uses "Krishnamsha" = Degree Position. 
        Then Dasha Years = (Krishnamsha / Max_Possible) * 365 days.
        
        Standard Method (Dr. K.S. Charak / Neelakantha):
        1. Extract degrees of 7 planets + Asc. ignore signs.
        2. Find the planet with maximum degrees (or Moon? Texts vary. Usually max or Moon is seed).
        3. Actually, standard Patyayini is:
           - Years = (Degrees in Sign) / 30 * 1 Year (Theoretical max).
           - But total must be 1 Year (365 days).
           - Scale logic: Total Degrees of all 8 points = T.
           - Period = (Planet_Deg / T) * 365.25 days.
           
    Refined Algorithm (Neelakantha):
    1. Take longitude of 7 planets + Lagna.
    2. Remove signs (keep 0-30 deg). This is "Krishnamsha".
    3. Sort by Ascending order of degrees.
    4. Sub-period math involves "Vyaya" or subtraction logic from the next, but the "Standard" modern implementation often just uses the proportional strength.
    
    We will use the Proportional Method (Common in software):
    - Dasha Years = (Planet_Deg / Total_Sum_Deg) * 365.25 days.
    
    Returns:
    List of {Planet, Duration_Days, Start, End}
    """
    
    # 1. Get Krishnamsha (Degrees 0-30)
    # Patyayini includes Ascendant
    candidates = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    
    points = {}
    total_deg = 0.0
    
    # Ascendant
    asc_deg = ascendant % 30.0
    points["Ascendant"] = asc_deg
    total_deg += asc_deg
    
    for p in candidates:
        d = planets[p] % 30.0
        points[p] = d
        total_deg += d
        
    if total_deg == 0: return [] # Prevention
    
    # 2. Calculate Durations
    dasha_seq = []
    
    # Order: Standard implies ordering by magnitude or specific sequence (Asc, then planets).
    # Often ordered by 'Math' order (Ascending degrees) but classically Sun-Moon...
    # We will output in Standard Chaldean order + Asc.
    
    order = ["Ascendant", "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    
    for p in order:
        deg = points[p]
        duration_days = (deg / total_deg) * 365.256 # Sidereal year
        
        dasha_seq.append({
            "lord": p,
            "krishnamsha_deg": round(deg, 4),
            "duration_days": duration_days
        })
        
    return dasha_seq
