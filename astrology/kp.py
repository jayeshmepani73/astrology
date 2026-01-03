from astronomy.ephemeris import normalize
from astrology.nakshatra import NAKSHATRAS
import math

# Vimshottari Dasha Years
DASHA_YEARS = {
    'Ketu': 7,
    'Venus': 20,
    'Sun': 6,
    'Moon': 10,
    'Mars': 7,
    'Rahu': 18,
    'Jupiter': 16,
    'Saturn': 19,
    'Mercury': 17
}

# Order of Lords
VIMSHOTTARI_ORDER = [
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'
]

# Nakshatra Lords (0..26)
NAKSHATRA_OWNERS = [
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury', # 1-9
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury', # 10-18
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'  # 19-27
]

def kp_sub_and_sublord(lon):
    """
    Calculate KP Star Lord, Sub Lord, and Sub-Sub Lord.
    Uses Uneven divisions based on Vimshottari Dasha years.
    
    Nakshatra Span = 13 deg 20 min = 800 minutes.
    Total Dasha = 120 years.
    
    Sub Span (minutes) = (Planet Years / 120) * 800.
    """
    lon = normalize(lon)
    
    # 1. Nakshatra (Star)
    # 13 deg 20 min = 13.3333 degrees
    NAK_SPAN = 13.333333333333334
    
    nak_idx = int(lon / NAK_SPAN)
    star_lord = NAKSHATRA_OWNERS[nak_idx]
    nak_name = NAKSHATRAS[nak_idx]
    
    # Degrees traversed *within* the nakshatra
    degrees_in_nak = lon - (nak_idx * NAK_SPAN)
    minutes_in_nak = degrees_in_nak * 60.0
    
    # 2. Sub Lord
    # Cycle starts from the Star Lord
    start_lord_idx = VIMSHOTTARI_ORDER.index(star_lord)
    
    current_min = 0.0
    sub_lord = None
    remaining_min_for_subsub = 0.0
    sub_lord_planet_idx = -1
    
    # Iterate through 9 subs
    for i in range(9):
        p_idx = (start_lord_idx + i) % 9
        planet = VIMSHOTTARI_ORDER[p_idx]
        years = DASHA_YEARS[planet]
        
        # Sub Span in Minutes = (Years / 120) * 800
        sub_span = (years / 120.0) * 800.0
        
        if current_min + sub_span > minutes_in_nak:
            # Found the sub lord
            sub_lord = planet
            sub_lord_planet_idx = p_idx
            remaining_min_for_subsub = minutes_in_nak - current_min
            break
            
        current_min += sub_span
        
    # Safety fallback (precision issues?)
    if not sub_lord:
        sub_lord = VIMSHOTTARI_ORDER[(start_lord_idx + 8) % 9]
        sub_lord_planet_idx = (start_lord_idx + 8) % 9

    # 3. Sub-Sub Lord
    # Cycle starts from Sub Lord
    # Sub-Sub Span = (Planet Years / 120) * Sub_Span_of_SubLord
    
    # Current Sub Lord's Total Span
    sub_lord_years = DASHA_YEARS[sub_lord]
    sub_lord_span_min = (sub_lord_years / 120.0) * 800.0
    
    start_sub_idx = sub_lord_planet_idx
    current_ss_min = 0.0
    sub_sub_lord = None
    
    for i in range(9):
        p_idx = (start_sub_idx + i) % 9
        planet = VIMSHOTTARI_ORDER[p_idx]
        years = DASHA_YEARS[planet]
        
        # Sub-Sub Span
        # Proportion of the Sub Lord's span!
        ss_span = (years / 120.0) * sub_lord_span_min
        
        if current_ss_min + ss_span > remaining_min_for_subsub:
            sub_sub_lord = planet
            break
            
        current_ss_min += ss_span
        
    if not sub_sub_lord:
        sub_sub_lord = VIMSHOTTARI_ORDER[(start_sub_idx + 8) % 9]
        
    return {
        "nakshatra": nak_name,
        "nakshatra_lord": star_lord,
        "sub_lord": sub_lord,
        "sub_sub_lord": sub_sub_lord
    }
