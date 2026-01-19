
from astrology.constants import SIGN_LORDS, EXALTATION_SIGNS, DEBILITATION_SIGNS
from astrology.yogas.utils import get_sign_lord, get_sign

# -----------------------------------------------------------------------------
# CONSTANTS
# -----------------------------------------------------------------------------
ODD_FOOTED_SIGNS = [0, 1, 2, 6, 7, 8] # Ar, Ta, Ge, Li, Sc, Sg (Aries=0)
EVEN_FOOTED_SIGNS = [3, 4, 5, 9, 10, 11] # Cn, Le, Vi, Cp, Aq, Pi

# -----------------------------------------------------------------------------
# UTILS
# -----------------------------------------------------------------------------

def get_sign_strength(sign_idx, planets_by_sign, planet_longitudes):
    """
    Calculates the strength of a Sign for Dasha Seed purposes.
    Rules (Hierarchical):
    1. Count of Planets (More is stronger).
    2. Aspects (Jup/Mer/Lord aspect).
    3. Exaltation of planets in sign.
    4. Odd/Even nature of Lord's placement? (Complex Jaimini Rules).
    
    MVP Implementation: Use Planet Count + Exaltation Bonus.
    """
    # 1. Planet Count
    count = len(planets_by_sign.get(sign_idx, []))
    score = count * 10
    
    # 2. Exaltation Bonus
    for p in planets_by_sign.get(sign_idx, []):
        # Is p exalted in sign_idx?
        if EXALTATION_SIGNS.get(p) == sign_idx:
            score += 5
    
    # 3. Atmkaraka in Sign? (Requires Chara Karaka info, assumed unavailable here, skip for MVP)
    
    # 4. Tie-breaker: Natural Strength (Dual > Fixed > Movable)
    # Movable: 0, 3, 6, 9
    # Fixed: 1, 4, 7, 10
    # Dual: 2, 5, 8, 11
    mod = sign_idx % 3
    if mod == 2: score += 3 # Dual
    elif mod == 1: score += 2 # Fixed
    else: score += 1 # Movable
    
    return score

def get_stronger_sign(s1, s2, planets_by_sign, planet_longitudes):
    score1 = get_sign_strength(s1, planets_by_sign, planet_longitudes)
    score2 = get_sign_strength(s2, planets_by_sign, planet_longitudes)
    
    if score1 >= score2: return s1
    return s2

def get_dasha_period(sign_idx, planet_positions):
    """
    Calculates Narayana Dasha duration for a sign in years.
    Rule: Count from Sign to Lord.
    - Odd-Footed Sign: Count Forward (Zodiacal).
    - Even-Footed Sign: Count Backward (Anti-Zodiacal).
    - Count includes both signs? Standard: (Distance - 1).
    - Exception: Lord in Own Sign -> 12 Years.
    - Exalted Lord: +1 Year.
    - Debilitated Lord: -1 Year.
    - Max 12 Years.
    
    Dual Lordship (Sc/Aq) logic: Stronger of two lords?
    For MVP, we use Mars for Sc and Saturn for Aq (Standard Parashara). 
    Advanced Jaimini uses Ketu/Rahu if stronger.
    """
    lord = SIGN_LORDS[sign_idx]
    
    # Find Lord's Sign
    if lord not in planet_positions:
        # Fallback (e.g. Nodes?)
        # Sc/Aq exception check usually happens here.
        lord_sign = sign_idx # Default
    else:
        lord_lon = planet_positions[lord]
        lord_sign = int(lord_lon / 30)
        
    # Count
    if sign_idx in ODD_FOOTED_SIGNS:
        # Forward: Sign to Lord
        # e.g. Ar(0) to Ar(0) -> 1
        # Ar(0) to Ta(1) -> 2
        count = (lord_sign - sign_idx + 12) % 12
        if count == 0: count = 12 # Same sign
        else: count = count # Distance (e.g. 1 is same sign? usually distance 1=1yr? No. 1 is same sign.)
        # Wait, if Distance is 1 (Same sign), logic says 12 years.
        # If Distance is 2 (Next sign), logic says 1 year? (Dist - 1)
        # Standard Chara Dasha: Period = Distance - 1.
        # But if Distance is 1 (Same Sign), Period = 12.
    else:
        # Backward: Sign to Lord
        # e.g. Cn(3) to Cn(3) -> 1
        # Cn(3) to Ge(2) -> 2
        count = (sign_idx - lord_sign + 12) % 12
        if count == 0: count = 12 # Same sign
    
    # Base Years = Count - 1
    # If Count is 12 (Same Sign), Exception: 12 Years.
    # If Count is 1 (Next Sign), Years = 0? usually min 1 or special rule.
    # Actually:
    # "Count the number of signs... Subtract 1."
    # If Lord in own sign (Count=1/12? No distance is 1, so 1-1=0? No rule is 12).
    
    # Standard Interpretation:
    # Dist 1 (Same Sign) -> 12 Years.
    # Dist 2 -> 1 Year.
    # Dist 12 -> 11 Years.
    
    # Let's adjust 'count' to be 1-based distance representation first.
    # If Zodiacal: 0->0 is 1. 0->1 is 2.
    # (lord - sign) % 12 returns 0 for same sign, 1 for next.
    # We want 1-based distance.
    dist = 0
    if sign_idx in ODD_FOOTED_SIGNS:
        dist = (lord_sign - sign_idx + 12) % 12
    else:
        dist = (sign_idx - lord_sign + 12) % 12
        
    if dist == 0: 
        years = 12
    else:
        years = dist # dist is 1..11. Years = dist.
        # Wait. If dist is 1 (Next sign), years = 1?
        # Ex: Ar(0) lord Mar in Ta(1). Dist = 1. Years = 0?
        # Rule: "Count - 1".
        # 0->1 is 2nd sign (Dist 2?).
        # My 'dist' calc above: 1-0 = 1.
        # If I count signs inclusive: Ar, Ta. That is 2 signs.
        # (1 - 0) % 12 = 1.
        # Real distance inclusive = (diff) + 1.
        # So 0->1 is 2. 0->0 is 1.
        
        real_dist_inclusive = dist + 1 # 1 to 12
        years = real_dist_inclusive - 1
    
    # 0 handling?
    # If distance was 1 (Same sign), years would be 0.
    # But exception says 12.
    if years == 0: years = 12
    
    # Adjustments
    # Exalted +1
    if EXALTATION_SIGNS.get(lord) == lord_sign:
        years += 1
    # Debilitated -1
    if DEBILITATION_SIGNS.get(lord) == lord_sign:
        years -= 1
        
    # Max Cap 12
    if years > 12: years = 12
    # Min Cap 1? Usually yes.
    if years < 0: years = 0 # Can be 0? usually min 1.
        
    return years

# -----------------------------------------------------------------------------
# MAIN CALCULATION
# -----------------------------------------------------------------------------

def calculate_narayana_dasha(asc_sign, planet_positions):
    """
    Calculates Narayana Dasha sequence and timing.
    
    Args:
        asc_sign (int): Sign index of Ascendant (0-11).
        planet_positions (dict): {Planet: Lon}
        
    Returns:
        list: [{Sign, Duration, StartAge, EndAge}]
    """
    # 1. Determine Start Sign (Lagna vs 7th)
    # Organize planets by sign
    planets_by_sign = {}
    for p, lon in planet_positions.items():
        s = int(lon / 30)
        if s not in planets_by_sign: planets_by_sign[s] = []
        planets_by_sign[s].append(p)
        
    s7 = (asc_sign + 6) % 12
    start_sign = get_stronger_sign(asc_sign, s7, planets_by_sign, planet_positions)
    
    # 2. Determine Progression (Direction)
    # Rule: Check 9th from Start Sign.
    # If 9th is Odd-Footed -> Zodiacal (Forward).
    # If 9th is Even-Footed -> Anti-Zodiacal (Backward).
    s9 = (start_sign + 8) % 12 # 9th house is index + 8
    
    is_forward = (s9 in ODD_FOOTED_SIGNS)
    
    # Saturn Exception: If Saturn in Lagna (Start Sign), Standard Forward?
    # Usually: "If Sat is in Lagna, Dasha is regular zodiacal."
    # Let's check occupants of start_sign.
    occupants = planets_by_sign.get(start_sign, [])
    if "Saturn" in occupants:
        is_forward = True
    elif "Ketu" in occupants: # Exception logic often cited
        is_forward = not is_forward
        
    # 3. Generate Sequence
    # Narayana Dasha is a "Padakrama" (pada) dasha? 
    # Or simple Rashi Dasha Order (1,2,3 or 1,12,11)?
    # "Padakrama" implies specific jumping (e.g. 1, 6, 11...).
    # Standard Narayana/Chara usually goes 1, 2, 3... (or reverse).
    # Wait. Jaimini Sutras 2.4.11 "The dasha commences from the stronger..."
    # Sutra 2.4.12: "If the 9th is odd... order is regular."
    # Regular means 1, 2, 3...
    # Reverse means 1, 12, 11...
    # Padakrama is applied for certain variations (Manduka/Trikona). 
    # Standard Narayana is typically continuous signs.
    # We will use Continuous 1, 2, 3... (or reverse).
    
    dashas = []
    current_sign = start_sign
    total_age = 0
    
    # Usually 12 dashas (one cycle of 12 signs)
    for _ in range(12):
        # Calculate Duration
        years = get_dasha_period(current_sign, planet_positions)
        
        entry = {
            "sign": current_sign,
            "duration": years,
            "start_age": total_age,
            "end_age": total_age + years
        }
        dashas.append(entry)
        
        total_age += years
        
        # Next Sign
        if is_forward:
            current_sign = (current_sign + 1) % 12
        else:
            current_sign = (current_sign - 1 + 12) % 12
            
    return dashas
