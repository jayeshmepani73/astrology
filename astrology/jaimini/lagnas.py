import math
from typing import Dict, Optional, Tuple, List
import datetime
from astrology.constants import SIGN_LORDS, PLANETARY_RAYS

# ==============================================================================
# HELPERS
# ==============================================================================

def get_sign(lon: float) -> int:
    return int(lon / 30.0) % 12

def normalize_sign(s: int) -> int:
    return s % 12

def is_odd_sign(sign_idx: int) -> bool:
    """
    Odd Signs: Aries(0), Gemini(2), Leo(4), Libra(6), Sag(8), Aqu(10)
    Note: Even numbers in 0-index are Odd signs.
    """
    return (sign_idx % 2) == 0

def get_sign_count_from_start(target_sign: int, start_sign: int, forward: bool = True) -> int:
    """
    Count from start_sign to target_sign inclusive.
    """
    if forward:
        # Aries(0) -> Target
        # If Target=0, Start=0, Count=1
        count = ((target_sign - start_sign) % 12) + 1
        return count
    else:
        # Reverse from Start to Target
        # Ex: Pisces(11) to Cancer(3)
        # 11, 10, 9, 8, 7, 6, 5, 4, 3 => Count 9?
        # Logic: (Start - Target) + 1
        count = ((start_sign - target_sign) % 12) + 1
        return count

def get_time_diff_minutes_precise(birth_dt: datetime.datetime, sunrise_dt: datetime.datetime) -> float:
    """
    Returns (birth - sunrise) in minutes with fractional precision (seconds).
    Handles crossing midnight if birth_dt < sunrise_dt (assumes same day cycle).
    However, assuming birth_dt and sunrise_dt correspond to the correct day/event.
    """
    diff_seconds = (birth_dt - sunrise_dt).total_seconds()
    
    # If birth is before sunrise, it usually means previous day sunrise should have been used,
    # OR it's just earlier in the day? 
    # Standard: Ishtkaal is always positive from Sunrise.
    # If diff is negative, we add 24 hours (86400 seconds).
    if diff_seconds < 0:
        diff_seconds += 86400.0
        
    return diff_seconds / 60.0

# ==============================================================================
# VARNADA LAGNA
# ==============================================================================

def get_varnada_lagna_sign(lagna_sign: int, hora_lagna_sign: int) -> int:
    """
    Calculates Varnada Lagna (VL) Sign based on Jaimini Sutras.
    """
    l_odd = is_odd_sign(lagna_sign)
    hl_odd = is_odd_sign(hora_lagna_sign)
    
    if l_odd:
        count_l = get_sign_count_from_start(lagna_sign, 0, forward=True)
    else:
        count_l = get_sign_count_from_start(lagna_sign, 11, forward=False)
        
    if hl_odd:
        count_hl = get_sign_count_from_start(hora_lagna_sign, 0, forward=True)
    else:
        count_hl = get_sign_count_from_start(hora_lagna_sign, 11, forward=False)
        
    if l_odd == hl_odd:
        final_count = count_l + count_hl
    else:
        final_count = abs(count_l - count_hl)
        
    if final_count == 0: final_count = 12
    while final_count > 12: final_count -= 12
    
    if l_odd:
        vl_sign = (0 + final_count - 1) % 12
    else:
        vl_sign = (11 - (final_count - 1)) % 12
        
    return vl_sign

# ==============================================================================
# SPECIAL LAGNAS (TIME BASED)
# ==============================================================================

def calculate_time_based_lagna(start_lon: float, diff_min: float, rate_deg_per_min: float) -> float:
    """Generic formula: Start + (TimeDiff * Rate)."""
    increment = diff_min * rate_deg_per_min
    return (start_lon + increment) % 360.0

def calculate_hora_lagna_longitude(sunrise_deg: float, diff_min: float) -> float:
    """HoL: 1 Rashi (30 deg) per 2.5 Ghatis (60 mins). Rate = 0.5 deg/min."""
    return calculate_time_based_lagna(sunrise_deg, diff_min, 0.5)

def calculate_ghatika_lagna_longitude(sunrise_deg: float, diff_min: float) -> float:
    """GL: 1 Rashi (30 deg) per 1 Ghati (24 mins). Rate = 1.25 deg/min.
       Also used for Sree Lagna base rate."""
    return calculate_time_based_lagna(sunrise_deg, diff_min, 1.25)

def calculate_vighati_lagna_longitude(sunrise_deg: float, diff_min: float) -> float:
    """VGL: 1 Rashi (30 deg) per 1 Vighati (24 seconds / 0.4 mins).
       Rate = 30 / 0.4 = 75 deg/min."""
    return calculate_time_based_lagna(sunrise_deg, diff_min, 75.0)

def calculate_bhava_lagna_longitude(sunrise_deg: float, diff_min: float) -> float:
    """BL: 1 Rashi per 2 Hours (5 Ghatis). Rate = 0.25 deg/min."""
    return calculate_time_based_lagna(sunrise_deg, diff_min, 0.25)

def calculate_pranapada_lagna_longitude(sun_sunrise_deg: float, diff_min: float) -> float:
    """
    Pranapada Lagna (Method 2: Parashara BPHS Ch 3)
    Rate = 1 Sign per 15 Vighatis (6 mins) -> 5 deg/min.
    """
    # 1. Base calc
    pp_base = calculate_time_based_lagna(sun_sunrise_deg, diff_min, 5.0)
    
    # 2. Adjustment based on Sun Sign
    sun_sign = int(sun_sunrise_deg / 30)
    rem3 = sun_sign % 3
    add_adj = [0.0, 240.0, 120.0][rem3] # 0=Movable(+0), 1=Fixed(+240), 2=Dual(+120)
    
    final_pp = (pp_base + add_adj) % 360.0
    return final_pp

def calculate_sree_lagna_proportional(asc_lon: float, moon_lon: float) -> float:
    """
    Sree Lagna (SL): Proportional Method (Standard Jaimini/BPHS).
    Formula: SL = Ascendant + (Moon's Progress in Nakshatra * 360).
    Steps:
    1. Determine Nakshatra Span (13°20' = 360/27).
    2. Calc Moon's traversed degrees in current Nakshatra.
    3. Calc Proportion (Traversed / Span).
    4. Multiplier = Proportion * 360.
    5. SL = (Ascendant + Multiplier) % 360.
    """
    nak_span = 360.0 / 27.0
    traversed = moon_lon % nak_span
    proportion = traversed / nak_span
    
    multiplier = proportion * 360.0
    sree_lagna = (asc_lon + multiplier) % 360.0
    return sree_lagna

# ==============================================================================
# MAIN EXPORT
# ==============================================================================

    sree_lagna = (asc_lon + multiplier) % 360.0
    return sree_lagna

# ==============================================================================
# CHART POINTS (INDU, ETC)
# ==============================================================================

def calculate_indu_lagna(asc_lon: float, moon_lon: float) -> float:
    """
    Indu Lagna (Wealth).
    """
    asc_sign = int(asc_lon / 30)
    mon_sign = int(moon_lon / 30)
    
    ninth_asc = (asc_sign + 8) % 12
    lord_asc = SIGN_LORDS[ninth_asc]
    
    ninth_mon = (mon_sign + 8) % 12
    lord_mon = SIGN_LORDS[ninth_mon]
    
    total_rays = PLANETARY_RAYS.get(lord_asc, 0) + PLANETARY_RAYS.get(lord_mon, 0)
    remainder = total_rays % 12
    if remainder == 0: remainder = 12
    
    indu_sign_idx = (mon_sign + remainder - 1) % 12
    moon_relative_deg = moon_lon % 30
    return (indu_sign_idx * 30.0) + moon_relative_deg

# ==============================================================================
# MAIN EXPORT
# ==============================================================================

def calculate_all_jaimini_lagnas(
    lagna_lon: float,
    sun_sunrise_lon: float,
    moon_natal_lon: float,
    birth_dt: datetime.datetime, 
    sunrise_dt: datetime.datetime 
) -> Dict[str, float]:
    
    # Calculate precise difference in minutes (float)
    diff_min = get_time_diff_minutes_precise(birth_dt, sunrise_dt)
    
    # 1. Time Based
    hl_lon = calculate_hora_lagna_longitude(sun_sunrise_lon, diff_min)
    gl_lon = calculate_ghatika_lagna_longitude(sun_sunrise_lon, diff_min)
    vgl_lon = calculate_vighati_lagna_longitude(sun_sunrise_lon, diff_min)
    bl_lon = calculate_bhava_lagna_longitude(sun_sunrise_lon, diff_min)
    pp_lon = calculate_pranapada_lagna_longitude(sun_sunrise_lon, diff_min)
    
    # 2. Sree Lagna (Proportional / Chart Based)
    sl_lon = calculate_sree_lagna_proportional(lagna_lon, moon_natal_lon)
    
    # 2. Chart Based
    # Indu Lagna uses Natal Chart (Natal Asc/Moon)
    indu_lon = calculate_indu_lagna(lagna_lon, moon_natal_lon)
    
    # 3. Varnada (Sign Based)
    lagna_sign = get_sign(lagna_lon)
    hl_sign = get_sign(hl_lon)
    vl_sign_idx = get_varnada_lagna_sign(lagna_sign, hl_sign)
    vl_lon = (vl_sign_idx * 30.0) + 15.0 # Center
    
    return {
        "Hora Lagna": hl_lon,
        "Ghatika Lagna": gl_lon,
        "Vighati Lagna": vgl_lon,
        "Bhava Lagna": bl_lon,
        "Pranapada Lagna": pp_lon,
        "Sree Lagna": sl_lon,
        "Indu Lagna": indu_lon,
        "Varnada Lagna": vl_lon
    }


