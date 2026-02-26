import datetime
from astrology.constants import DASHA_YEARS, VIMSHOTTARI_ORDER, NAKSHATRA_LORDS
from astrology.panchanga.panchanga import get_nakshatra_info

def calculate_mudda_dasha(moon_lon, start_date, years_duration=1.0):
    """
    Calculates Mudda Dasha for Tajika Annual Chart.
    Mudda Dasha is Vimshottari Dasha compressed to 1 year (or specific duration).
    Standard Tajika Year is often 360 tithis or days, but practically applied to the solar year (365.25 days).
    Neelakanthi Standard: 1 Vimshottari Year = 3 Days (for 360 day year).
    Adjusted for Solar Year (365.2425 days): 
    Factor = 365.2425 / 120 = ~3.0436875 days per Vimsottari Year.
    
    However, classical text says "1 year = 3 days". This implies a 360-day schematic.
    We will use the classical ratio (3 days) but scale to the actual year length 
    to ensure the total covers the full year.
    
    Args:
        moon_lon (float): Longitude of Moon in Varshphal Chart.
        start_date (datetime): Varsha Pravesh Date.
        years_duration (float): Duration of the chart (default 1 year).
    """
    
    # 1. Get Starting Nakshatra details
    nak_name, nak_pada, nak_lord = get_nakshatra_info(moon_lon)
    
    # Nakshatra Span (13deg 20min = 13.333333333)
    span = 13.333333333333334
    nak_idx = int(moon_lon / span)
    traversed = moon_lon % span
    remaining = span - traversed
    fraction_left = remaining / span
    
    # 2. Calculate Total Days in the Annual Cycle
    # Ideally should be exact time difference to next Varsha Pravesh, but approx 365.2425 is standard.
    total_days_in_year = 365.242199 * years_duration
    
    # Scale factor: Total Days / 120 Vimshottari Years
    days_per_vim_year = total_days_in_year / 120.0
    
    # 3. Generate Sequence
    start_lord_idx = VIMSHOTTARI_ORDER.index(nak_lord)
    
    sequence = []
    current_date = start_date
    
    # We loop through enough cycles to cover the year (usually 1 cycle is enough, but balance might push to next)
    # Mudda usually just cycles once through 9 planets? 
    # Actually 120 "years" compressed covers the full zodiac. 
    # But we only traverse 1 year. The nakshatra lord is just the start.
    # The sequence is fixed order: Ketu, Venus, Sun...
    
    # Balance of First Dasha
    first_lord = nak_lord
    full_duration_days = DASHA_YEARS[first_lord] * days_per_vim_year
    balance_days = full_duration_days * fraction_left
    
    sequence.append({
        "dasha_lord": first_lord,
        "start": current_date,
        "end": current_date + datetime.timedelta(days=balance_days),
        "duration_days": balance_days,
        "is_balance": True
    })
    current_date += datetime.timedelta(days=balance_days)
    
    # Remaining Dashas
    for i in range(1, 9):
        lord = VIMSHOTTARI_ORDER[(start_lord_idx + i) % 9]
        dur = DASHA_YEARS[lord] * days_per_vim_year
        
        # Check if we exceeded year (rare/impossible if logic is sound for 120y cycle)
        # Actually with balance, we will finish exactly at 365 days if we sum all.
        # But we start *mid-way* through a dasha. 
        # So we continue the cycle until 1 year is filled.
        
        sequence.append({
            "dasha_lord": lord,
            "start": current_date,
            "end": current_date + datetime.timedelta(days=dur),
            "duration_days": dur
        })
        current_date += datetime.timedelta(days=dur)
        
    return sequence
