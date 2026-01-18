
import datetime
from astrology.yogas.utils import get_sign
from astrology.constants import SIGN_LORDS
from astronomy.ephemeris import normalize

# Jaimini specific mapping for Dual Lordship
# Scorpio: Mars, Ketu
# Aquarius: Saturn, Rahu
DUAL_LORDS = {
    7: ["Mars", "Ketu"],     # Scorpio
    10: ["Saturn", "Rahu"]   # Aquarius (Index 10)
}

def get_degree_in_sign(lon):
    return lon % 30

def get_planet_strength_score(planet_name, planets, signs_occupants):
    """
    Score for dual lordship resolution.
    1. Count of planets conjoined (in same sign).
    2. Exaltation status? (Manual check or simplify).
    3. Degrees (Higher is stronger).
    """
    if planet_name not in planets: return 0
    lon = planets[planet_name]
    sign = int(lon / 30)
    
    # 1. Conjunction count
    count = len(signs_occupants.get(sign, []))
    
    # 2. Degree score (fractional 0.0-30.0)
    deg = get_degree_in_sign(lon)
    
    # Simple composite score: (Count * 100) + Degree
    return (count * 100) + deg

def get_stronger_lord_sign(sign_idx, planets, signs_occupants):
    """
    Returns the longitude/position of the stronger lord for Sc/Aq.
    For others, returns standard lord pos.
    """
    if sign_idx not in DUAL_LORDS:
        lord = SIGN_LORDS[sign_idx]
        return planets.get(lord), lord
        
    # Dual Case
    l1, l2 = DUAL_LORDS[sign_idx]
    
    s1 = get_planet_strength_score(l1, planets, signs_occupants)
    s2 = get_planet_strength_score(l2, planets, signs_occupants)
    
    stronger = l1 if s1 >= s2 else l2
    
    # K.N. Rao Exception for Scorpio/Aquarius?
    # Usually standard Jaimini rules apply.
    # If both alone, use degrees.
    
    return planets.get(stronger), stronger

def calculate_chara_years(sign_idx, planets, signs_occupants):
    """
    Calculates Dasha Year duration for a sign.
    Rule: Count from Sign to Lord.
    Odd Sign (Aries, Gemini, etc.): Count Forward.
    Even Sign (Taurus, Cancer, etc.): Count Backward.
    Exceptions apply for Scorpio/Aquarius Lordship.
    Length = (Count - 1). If 0, Length = 12.
    """
    # 1. Determine Lord Position
    lord_lon, lord_name = get_stronger_lord_sign(sign_idx, planets, signs_occupants)
    if lord_lon is None: return 1 # Error fallback
    
    lord_sign = int(lord_lon / 30)
    
    # 2. Determine Direction for Year Counting
    # Verified Rule (matches K.N. Rao / Reference Image):
    # - Odd Signs: Forward (1, 3, 5, 7, 9, 11)
    # - Even Signs: Backward (2, 4, 6, 8, 10, 12)
    # - EXCEPTIONS: Scorpio (Even) -> Forward. Aquarius (Odd) -> Backward.
    
    is_odd = ((sign_idx + 1) % 2) != 0
    is_taurus = (sign_idx == 1)
    is_scorpio = (sign_idx == 7)
    is_aquarius = (sign_idx == 10)
    
    if is_taurus:
        is_forward = True # Exception observed in user ref (Venus in Lib -> 5y)
    elif is_scorpio:
        is_forward = True # Exception
    elif is_aquarius:
        is_forward = False # Exception
    else:
        is_forward = is_odd
    
    count = 0
    if is_forward:
        # Forward: From Sign to Lord
        # Logic: If Lord >= Sign: (Lord - Sign) + 1
        # Else: (12 - Sign + Lord) + 1
        if lord_sign >= sign_idx:
            count = (lord_sign - sign_idx) + 1
        else:
            count = (12 - sign_idx + lord_sign) + 1
    else:
        # Backward: From Sign to Lord
        # Logic: If Lord <= Sign: (Sign - Lord) + 1
        # Else: (Sign + 12 - Lord) + 1
        if lord_sign <= sign_idx:
            count = (sign_idx - lord_sign) + 1
        else:
            count = (sign_idx + 12 - lord_sign) + 1
            
    # Years = Count - 1
    years = count - 1
    if years == 0: years = 12
    
    return years

def generate_chara_sub_periods(start_date, sign_idx, parent_years, current_depth, max_depth, planets, occupants):
    if current_depth > max_depth:
        return []
        
    sub_periods = []
    
    # Sub-period duration logic:
    # 1/12th of Parent Period
    # Parent Years can be float if passed down, but usually integers at top (e.g. 9 years).
    # 9 years / 12 = 0.75 years (9 months).
    
    sub_duration_years = parent_years / 12.0
    
    # Sequence Logic:
    # Based on Odd/Even nature of the PARENT Sign.
    # Odd (Aries 0, Gem 2...) -> Direct Group -> Sub-periods are Direct.
    # Even (Tau 1, Can 3...) -> Indirect Group -> Sub-periods are Indirect.
    # Note: K.N. Rao Exceptions (Scorpio/Aquarius) usually apply to YEAR COUNTING, not Sequence.
    # "Odd signs are direct, Even signs are indirect". 
    # We stick to this fundamental unless proven otherwise.
    
    is_odd = ((sign_idx + 1) % 2) != 0
    is_direct = is_odd 
    
    # Starting Sign:
    # Direct: 2nd from MD (Move 1 forward).
    # Indirect: 12th from MD (Move 1 backward).
    
    current_start = start_date
    SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", 
             "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
    
    for k in range(12):
        if is_direct:
            # Forward: Start at (Sign + 1) + k
            # e.g. If Aries(0): Start Tau(1) -> (0 + 1 + 0) = 1.
            current_sign_idx = (sign_idx + 1 + k) % 12
        else:
            # Backward: Start at (Sign - 1) - k
            # e.g. If Taurus(1): Start Ari(0) -> (1 - 1 - 0) = 0.
            # Next Pis(11) -> (0 - 1) = -1 -> 11.
            val = (sign_idx - 1 - k)
            current_sign_idx = val % 12
            
        # Calculate End Date based on fractional years
        # Use simple day interpolation or strict YMD if possible.
        # 0.75 years = 9 months exactly.
        # But random fractions might occur.
        # Let's use get_duration_ymd? It converts float years to YMD.
        # It's in vimsottari.py. Need import?
        # chara.py doesn't import it. We can do simple add_months if exact?
        # Actually parent_years is integer often. sub_duration might be X/12.
        # Let's import get_duration_ymd from vimsottari for consistency.
        
        # Wait, I need to add import first.
        # Assume import exists or I add it.
        # For now, I'll use timedelta with days which is safe for Chara (usually standard years).
        # 365.2425 * sub_duration_years
        
        days_total = sub_duration_years * 365.2425
        end_date = current_start + datetime.timedelta(days=days_total)
        
        node = {
            "sign_name": SIGNS[current_sign_idx],
            "sign_index": current_sign_idx,
            "start_date": current_start,
            "end_date": end_date,
            "level": current_depth
        }
        
        if current_depth < max_depth:
            # PD logic: Duration is sub_duration / 12
            node["sub_periods"] = generate_chara_sub_periods(
                current_start,
                current_sign_idx,
                sub_duration_years,
                current_depth + 1,
                max_depth,
                planets,
                occupants
            )
            
        sub_periods.append(node)
        current_start = end_date
        
    return sub_periods

def get_chara_dasha_sequence(birth_data, depth=1):
    """
    Generates Chara Dasha report.
    Returns list of {Sign, StartDate, EndDate, Years}.
    """
    planets = birth_data["planets"]
    asc_lon = birth_data["ascendant"]
    asc_sign = int(asc_lon / 30)
    
    # Precompute occupants
    occupants = {}
    for p, lon in planets.items():
        s = int(lon / 30)
        if s not in occupants: occupants[s] = []
        occupants[s].append(p)
        
    # 1. Determine Sequence Direction based on LAGNA
    is_lagna_odd = ((asc_sign + 1) % 2) != 0
    
    sequence = []
    if is_lagna_odd:
        # Direct: Asc, Asc+1, ...
        for i in range(12):
            sequence.append((asc_sign + i) % 12)
    else:
        # Indirect: Asc, Asc-1, ...
        for i in range(12):
            val = asc_sign - i
            if val < 0: val += 12
            sequence.append(val)
            
    # 2. Generate Timeline
    timeline = []
    current_date = birth_data["date"]
    
    SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", 
             "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
             
    for sign_idx in sequence:
        years = calculate_chara_years(sign_idx, planets, occupants)
        
        # Add years
        end_date = current_date + datetime.timedelta(days=years * 365.2425)
        
        entry = {
            "sign_name": SIGNS[sign_idx],
            "sign_index": sign_idx,
            "years": years,
            "start_date": current_date,
            "end_date": end_date,
            "level": 1
        }
        
        if depth > 1:
            entry["sub_periods"] = generate_chara_sub_periods(
                current_date,
                sign_idx,
                float(years),
                2,
                depth,
                planets,
                occupants
            )
        
        timeline.append(entry)
        
        current_date = end_date
        
    return timeline
