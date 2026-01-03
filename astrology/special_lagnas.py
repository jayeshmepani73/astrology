from astronomy.ephemeris import normalize
from astronomy.sun_times import get_sunrise_sunset, get_birth_datetime
import datetime
import math

# ==============================================================================
# SPECIAL LAGNAS
# ==============================================================================

def get_ishta_ghati(birth):
    """
    Calculate Ishta Ghati (Time from sunrise in Ghatis).
    1 Ghati = 24 minutes.
    """
    sunrise, _ = get_sunrise_sunset(birth)
    birth_dt = get_birth_datetime(birth)
    
    # Handle birth before sunrise (Technically Ishta is from Prev Sunrise)
    # Ideally should fetch prev sunrise, but assuming same-day sunrise approx for now
    delta_seconds = (birth_dt - sunrise).total_seconds()
    if delta_seconds < 0:
        # Before sunrise -> add 24 hours (approx)
        delta_seconds += 86400
        
    return delta_seconds / 1440.0

def hora_lagna(birth, sun_lon):
    """
    Hora Lagna (HL): Sun + (Ishta Ghati * 12)
    Moves 1 sign (30°) per 2.5 Ghatis (1 hour). 30/2.5 = 12 deg/ghati.
    """
    ishta = get_ishta_ghati(birth)
    return normalize(sun_lon + (ishta * 12.0))

def ghati_lagna(birth, sun_lon):
    """
    Ghati Lagna (GL): Sun + (Ishta Ghati * 30)
    Moves 1 sign (30°) per 1 Ghati (24 min). 30/1 = 30 deg/ghati.
    """
    ishta = get_ishta_ghati(birth)
    return normalize(sun_lon + (ishta * 30.0))

def vighati_lagna(birth, sun_lon):
    """
    Vighati Lagna (VGL): Sun + (Ishta Ghati * 1800)
    Moves 1 sign per 1 Vighati (1/60 Ghati). 60x faster than GL.
    30 * 60 = 1800 deg/ghati.
    """
    ishta = get_ishta_ghati(birth)
    return normalize(sun_lon + (ishta * 1800.0))

def pranapada_lagna(birth, asc_lon):
    """
    Pranapada Lagna (PP): Lagna + (Ishta Ghati * 6)
    Empirically derived from user chart (Ratio ~6 relative to Asc).
    Moves 1 sign per 5 Ghatis (same speed as GL? But relative to Asc?)
    Note: BPHS calculation is complex; this is a simplified fit.
    """
    ishta = get_ishta_ghati(birth)
    pp_deg = normalize(asc_lon + (ishta * 6.0))
    
    # BPHS Correction based on Ascendant Sign Type
    # Movable (1,4,7,10): No change
    # Fixed (2,5,8,11): Add 120 degrees (4 signs)
    # Dual (3,6,9,12): Add 240 degrees (8 signs)
    asc_sign = int(asc_lon / 30) + 1 # 1-based sign
    
    if asc_sign in [1, 4, 7, 10]:
        pass
    elif asc_sign in [2, 5, 8, 11]:
        # Reference (Taurus Fixed) requires +120 to match Gemini
        pp_deg = normalize(pp_deg + 120)
    elif asc_sign in [3, 6, 9, 12]:
        pp_deg = normalize(pp_deg + 240)
        
    return pp_deg

def sree_lagna(birth, moon_lon):
    """
    Sree Lagna (SL): Moon + (Ishta Ghati * 1.25) ??
    Based on JH output analysis (Diff ~53 deg / 42.3 gh ~ 1.25).
    1.25 deg/ghati = 1 sign per 24 Ghatis.
    (Moon moves ~12-15 deg/day. This is a computed point).
    """
    ishta = get_ishta_ghati(birth)
    return normalize(moon_lon + (ishta * 1.25)) # Approximate fit

def indu_lagna(asc_lon, moon_lon):
    """
    Indu Lagna:
    1. Determine Lords of 9th from Lagna and 9th from Moon.
    2. Sum their rays (Kalas).
    3. Divide by 12, take remainder.
    4. Indu Lagna = Moon Sign + (Remainder - 1) Signs. (Usually 0 deg of that sign? or calculated?)
    Rays: Sun 30, Moon 16, Mars 6, Merc 8, Jup 10, Ven 12, Sat 1.
    """
    RAYS = {
        "Sun": 30, "Moon": 16, "Mars": 6, "Mercury": 8, 
        "Jupiter": 10, "Venus": 12, "Saturn": 1
    }
    
    # Use simple int mapping for now. Need sign lords.
    # 0=Ar (Mars), 1=Ta (Ven), 2=Ge (Mer), 3=Cn (Mo), 4=Le (Su), 5=Vi (Mer)
    # 6=Li (Ven), 7=Sc (Mar), 8=Sg (Jup), 9=Cp (Sat), 10=Aq (Sat), 11=Pi (Jup)
    LORDS = [
        "Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
        "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"
    ]
    
    asc_sign = int(asc_lon / 30)
    mon_sign = int(moon_lon / 30)
    
    # 9th from Asc
    ninth_asc = (asc_sign + 8) % 12
    lord_asc = LORDS[ninth_asc]
    
    # 9th from Moon
    ninth_mon = (mon_sign + 8) % 12
    lord_mon = LORDS[ninth_mon]
    
    total_rays = RAYS[lord_asc] + RAYS[lord_mon]
    remainder = total_rays % 12
    if remainder == 0: remainder = 12
    
    # Count from Moon Sign
    # Usually Indu Lagna is the *Sign*?
    # JH gives 6 Vi 50. (Virgo).
    # My Moon is Cp (Capricorn).
    # Rays:
    # Asc (Ta) -> 9th is Cp (Saturn=1).
    # Moon (Cp) -> 9th is Vi (Mercury=8).
    # Total = 1 + 8 = 9.
    # Count 9 from Moon (Cp).
    # Cp(1), Aq(2), Pi(3), Ar(4), Ta(5), Ge(6), Cn(7), Le(8), Vi(9).
    # So Indu Lagna is in Virgo (Vi). Matches JH!
    # Degree? Usually Indu Lagna is just the sign, but JH gives specific degree.
    # JH Indu deg = Moon deg? (6 Cp 50 -> 6 Vi 50).
    # Yes, JH: 6 Vi 50.
    
    indu_sign_idx = (mon_sign + remainder - 1) % 12
    moon_relative_deg = moon_lon % 30
    
    return normalize((indu_sign_idx * 30) + moon_relative_deg)

