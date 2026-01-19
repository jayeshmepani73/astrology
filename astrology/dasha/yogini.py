
import datetime
from astrology.constants import NAKSHATRA_NAMES
from astrology.dasha.vimsottari import get_duration_ymd, add_period

# Yogini Constants
# Order and Duration
YOGINI_ORDER = [
    "Mangala",   # 1
    "Pingala",   # 2
    "Dhanya",    # 3
    "Bhramari",  # 4
    "Bhadrika",  # 5
    "Ulka",      # 6
    "Siddha",    # 7
    "Sankata"    # 8
]

YOGINI_YEARS = {
    "Mangala": 1,
    "Pingala": 2,
    "Dhanya": 3,
    "Bhramari": 4,
    "Bhadrika": 5,
    "Ulka": 6,
    "Siddha": 7,
    "Sankata": 8
}

TOTAL_YOGINI_CYCLE = 36

def get_yogini_balance(moon_lon, birth_date):
    """
    Calculates Yogini Dasha Balance.
    Formula: (Nakshatra Index + 3) % 8
    Remainder -> Starting Dasha.
    Balance logic is same intra-nakshatra fraction.
    """
    # Nak 1-27
    # 0-360 deg. 13.33 deg per nak.
    nak_span = 13.333333333333334
    
    nak_idx_0 = moon_lon / nak_span
    nak_idx_int = int(nak_idx_0) # 0-26 (Ashwini=0)
    
    # Formula uses 1-based Nakshatra Index usually?
    # Source: (Nak + 3) % 8.
    # If Ashwini (1) -> (1+3)%8 = 4 -> Bhramari?
    # Let's verify standard.
    # standard: Ashwini(1) -> Mangala?
    # Research said: Remainder 1 = Mangala.
    # Let's re-read search result.
    # "Add 3 to Nakshatra number. Divide by 8. Remainder."
    # If Ashwini (1): (1+3) = 4. Remainder 4 -> Bhramari.
    # User image has Yogini? No, user image 0 is Yogini.
    # Image shows: "Ulka (Sa)". Start 15-4-2020.
    # DOB: 1998-08-24. Moon in Uttara Ashadha (Nak 21).
    # 21 + 3 = 24. 24 % 8 = 0.
    # 0/8 -> Sankata?
    # Let's check logic.
    # If rem=0 -> Sankata.
    # Image says CURRENT DASHA (in 2026) is Ulka. 
    # Or Major Yogini Dasha: Ulka (Sa). Start 15-4-2020, End 15-4-2026.
    # If Sankata started at birth...
    # Sankata (8y).
    # Follows: Mangala(1), Pingala(2), Dhanya(3), Bhramari(4), Bhadrika(5), Ulka(6), Siddha(7), Sankata(8).
    # Sequence: San -> Man -> Pin -> Dha -> Bhr -> Bha -> Ulk.
    # Birth 1998. Moon Nak 21.
    # If Birth was Sankata.
    # Sankata (8) -> Mangala (1) -> Pingala (2) -> Dhanya (3) -> Bhramari (4) -> Bhadrika (5) -> Ulka (6).
    # Total from Sankata start to Ulka start?
    # Wait, cycle repeats every 36 years.
    
    # My Check:
    # 21 (Uttara Ashadha) + 3 = 24. 24 % 8 = 0 (Sankata).
    # So Birth ~ Sankata.
    # Let's calculate precise balance.
    # Moon in Uttara Ashadha.
    # Fraction traversed?
    # We need to compute and see if it aligns with Ulka in 2020.
    # We need to compute and see if it aligns with Ulka in 2020.
    
    # Calculation Logic
    nak_num = nak_idx_int + 1
    val = nak_num + 3
    rem = val % 8
    if rem == 0: rem = 8
    
    start_dasha_idx = rem - 1 # 0-based index for YOGINI_ORDER
    
    current_lord = YOGINI_ORDER[start_dasha_idx]
    years = YOGINI_YEARS[current_lord]
    
    # Balance
    degrees_in_nak = moon_lon % nak_span
    fraction_traversed = degrees_in_nak / nak_span
    fraction_remaining = 1.0 - fraction_traversed
    
    balance_years = years * fraction_remaining
    elapsed_years = years * fraction_traversed
    
    # Calculate Logical Start Date
    by, bm, bd = get_duration_ymd(elapsed_years, 1.0)
    
    # Subtract from Birth
    dt = birth_date - datetime.timedelta(days=bd)
    # Subtract Months
    tm = dt.month - bm
    ty = dt.year
    while tm < 1:
        tm += 12
        ty -= 1
    
    import calendar
    _, dim = calendar.monthrange(ty, tm)
    dt = dt.replace(year=ty, month=tm, day=min(dt.day, dim))
    
    # Subtract Years
    start_date = dt.replace(year=dt.year - by)
    
    return {
        "lord": current_lord,
        "start_date": start_date,
        "start_idx": start_dasha_idx
    }

def generate_sub_periods(start_date, lord_name, parent_duration_years, current_depth, max_depth):
    if current_depth > max_depth:
        return []
        
    sub_periods = []
    current_start = start_date
    
    # Starting Lord index
    try:
        start_idx = YOGINI_ORDER.index(lord_name)
    except ValueError:
        return []
        
    for i in range(8):
        # Cyclical order
        idx = (start_idx + i) % 8
        sub_lord = YOGINI_ORDER[idx]
        sub_years_base = YOGINI_YEARS[sub_lord]
        
        # Proportional Duration:
        # (Sub_Base / 36) * Parent_Duration
        # e.g. If Parent is 8y (Sankata), and Sub is Mangala (1y): (1/36)*8 = 0.222 years.
        duration_years = (sub_years_base / 36.0) * parent_duration_years
        
        # Calculate End Date
        y, m, d = get_duration_ymd(duration_years, 1.0)
        end_date = add_period(current_start, y, m, d)
        
        node = {
            "lord": sub_lord,
            "start": current_start,
            "end": end_date,
            "level": current_depth
        }
        
        # Recursion
        if current_depth < max_depth:
            node["sub_periods"] = generate_sub_periods(
                current_start, 
                sub_lord, 
                duration_years, 
                current_depth + 1, 
                max_depth
            )
            
        sub_periods.append(node)
        current_start = end_date
        
    return sub_periods

def generate_yogini_sequence(birth_data, depth=1):
    moon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    data = get_yogini_balance(moon, dob)
    
    current_start = data["start_date"]
    start_idx = data["start_idx"]
    
    timeline = []
    life_end = dob.replace(year=dob.year + 100)
    
    cycle_count = 0 
    while current_start < life_end:
        idx = (start_idx + cycle_count) % 8
        lord = YOGINI_ORDER[idx]
        dur = YOGINI_YEARS[lord]
        
        end_date = current_start.replace(year=current_start.year + dur)
        
        # Only add if it overlaps with life (starts after birth or ends after birth)
        # Actually standard dasha lists usually start from Birth Date if balance is partial.
        # But here we calculated the "theoretical start" of the first dasha.
        # If this is the first dasha, its 'start' (current_start) might be BEFORE birth.
        # We should clamp the display but keep calculation logic intact.
        # However, for recursion, we pass the FULL duration logic, ensuring dates align.
        
        if end_date > dob:
            entry = {
                "lord": lord,
                "start": current_start,
                "end": end_date,
                "duration": dur,
                "level": 1
            }
            
            if depth > 1:
                entry["sub_periods"] = generate_sub_periods(
                    current_start,
                    lord,
                    dur,
                    2,
                    depth
                )
            
            timeline.append(entry)
        
        current_start = end_date
        cycle_count += 1
        
    return timeline
