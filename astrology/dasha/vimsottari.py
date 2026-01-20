import datetime
from astrology.constants import VIMSHOTTARI_ORDER, DASHA_YEARS

# Constants
NAK_SPAN = 13.333333333333334 # 13 deg 20 min
TOTAL_DASHA_YEARS = 120



def get_duration_ymd(total_years, fraction_of_120):
    """
    Converts a fractional period (relative to 120y) into Years, Months, Days.
    Standard rule:
    value_years = total_years * fraction
    Y = int(value_years)
    rem_y = value_years - Y
    
    value_months = rem_y * 12
    M = int(value_months)
    rem_m = value_months - M
    
    value_days = rem_m * 30
    D = round(value_days)
    
    return Y, M, D
    """
    val = total_years * fraction_of_120
    # But wait, logic is: (LordYears / 120) * ParentDuration.
    # So effectively we just take `duration_years` (float) and convert to YMD.
    
    y_float = total_years # This IS the duration in years
    
    years = int(y_float)
    rem_y = y_float - years
    
    start_months = rem_y * 12
    months = int(start_months)
    rem_m = start_months - months
    
    days = rem_m * 30
    
    return years, months, days

def add_period(start_dt, y, m, d_float):
    """
    Adds Y, M, D to a date.
    D is float, so we add seconds too.
    """
    # 1. Add Years
    try:
        dt = start_dt.replace(year=start_dt.year + y)
    except ValueError:
        dt = start_dt.replace(year=start_dt.year + y, day=28)
        
    # 2. Add Months
    # Logic: increment month, adjust year. Day remains same (clamped).
    target_m = dt.month + m
    target_y = dt.year
    while target_m > 12:
        target_m -= 12
        target_y += 1
    
    # Handle end of month clamping (e.g. Jan 31 + 1 month = Feb 28)
    # This is standard simple adding.
    # But Vimsottari often uses '30 days = 1 month' for day addition.
    # Let's assume 'Civil' addition for Months.
    
    # Hack: Add M*30 days? No, standard is calendar months.
    # Let's iterate months.
    # A simplified reliable way for scripts without dateutil:
    # dt = dt + timedelta(days=m*30.44) ?? No.
    
    # Correct way:
    # year_diff = (dt.month + m - 1) // 12
    # new_month = (dt.month + m - 1) % 12 + 1
    # dt = dt.replace(year=dt.year + year_diff, month=new_month)
    # (Clamp day)
    
    year_diff = (dt.month + m - 1) // 12
    new_month = (dt.month + m - 1) % 12 + 1
    new_year = dt.year + year_diff
    
    # Clamp day
    # minimal implementation of month length
    import calendar
    _, days_in_month = calendar.monthrange(new_year, new_month)
    new_day = min(dt.day, days_in_month)
    
    dt = dt.replace(year=new_year, month=new_month, day=new_day)
    
    # 3. Add Days
    dt = dt + datetime.timedelta(days=d_float)
    
    return dt

def get_dasha_balance(moon_lon, birth_date):
    """
    Calculates Balance.
    Note: Balance is tricky because it's a 'remainder'.
    Using exact YMD arithmetic on balance is hard.
    Best: Find the 'Logical Start Date' of the birth dasha, then project forward.
    """
    nak_idx = int(moon_lon / NAK_SPAN)
    if nak_idx > 26: nak_idx = 26
    
    degrees_in_nak = moon_lon % NAK_SPAN
    fraction_traversed = degrees_in_nak / NAK_SPAN
    
    # Lord
    lord_idx = nak_idx % 9
    lord_name = VIMSHOTTARI_ORDER[lord_idx]
    dasha_years = DASHA_YEARS[lord_name]
    
    # Elapsed Years
    elapsed_years_float = dasha_years * fraction_traversed
    
    # We find the Start Date of this Dasha.
    # Start = Birth - Elapsed
    
    # Convert Elapsed Float to YMD
    e_y, e_m, e_d = get_duration_ymd(elapsed_years_float, 1.0) # 1.0 because 'elapsed_years_float' is already the duration
    
    # Subtracting YMD from a date is the inverse of adding.
    # Start = Birth - Days - Months - Years
    
    dt = birth_date - datetime.timedelta(days=e_d)
    
    # Subtract Months
    target_m = dt.month - e_m
    target_y = dt.year
    while target_m < 1:
        target_m += 12
        target_y -= 1
        
    import calendar
    _, days_in_month = calendar.monthrange(target_y, target_m)
    new_day = min(dt.day, days_in_month)
    dt = dt.replace(year=target_y, month=target_m, day=new_day)
    
    # Subtract Years
    try:
        start_date = dt.replace(year=dt.year - e_y)
    except ValueError:
        start_date = dt.replace(year=dt.year - e_y, day=28)
        
    # Calculate End Date (Start + Total Dasha Years)
    end_date = start_date.replace(year=start_date.year + dasha_years)
    
    # Balance (for display)
    balance_years = dasha_years * (1.0 - fraction_traversed)
    
    return {
        "lord": lord_name,
        "start_date": start_date,
        "end_date": end_date,
        "balance_years": balance_years,
        "total_years": dasha_years,
        "lord_idx": lord_idx
    }

def generate_vimsottari_sub_periods(start_date, lord_name, parent_duration_years, current_depth, max_depth):
    if current_depth > max_depth:
        return []
        
    sub_periods = []
    current_start = start_date
    
    # Starting Lord Index
    try:
        start_idx = VIMSHOTTARI_ORDER.index(lord_name)
    except ValueError:
        return []
        
    for i in range(9):
        idx = (start_idx + i) % 9
        sub_lord = VIMSHOTTARI_ORDER[idx]
        sub_years_base = DASHA_YEARS[sub_lord]
        
        # Proportional Duration:
        # (Sub_Base / 120) * Parent_Duration
        val_y = (sub_years_base / 120.0) * parent_duration_years
        
        # Calculate End Date
        y, m, d = get_duration_ymd(val_y, 1.0)
        end_date = add_period(current_start, y, m, d)
        
        node = {
            "lord": sub_lord,
            "level": current_depth,
            "start": current_start,
            "end": end_date
        }
        
        # Recursion
        if current_depth < max_depth:
            node["sub_periods"] = generate_vimsottari_sub_periods(
                current_start,
                sub_lord,
                val_y,
                current_depth + 1,
                max_depth
            )
            
        sub_periods.append(node)
        current_start = end_date
        
    return sub_periods

def generate_vimsottari_sequence(birth_data, depth=5):
    moon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    # 1. Get Balance & Logical Start
    balance = get_dasha_balance(moon, dob)
    
    timeline = []
    
    start_lord_idx = balance["lord_idx"]
    current_start = balance["start_date"]
    
    # Generate 120 years from the Logical Start
    life_end = dob.replace(year=dob.year + 100)
    
    for i in range(15): # 15 dashas is enough
        idx = (start_lord_idx + i) % 9
        lord = VIMSHOTTARI_ORDER[idx]
        y_dur = DASHA_YEARS[lord]
        
        # Exact Gregorian Add (Years only for MD)
        # Note: add_period logic handles years well.
        # But we previously used strict year replacement for MD.
        # Let's use add_period to be consistent with get_dasha_balance logic.
        # Actually balance logic used Replace for MD.
        # Let's stick to calendar years for MD to ensure 18y = 18y.
        try:
            md_end = current_start.replace(year=current_start.year + y_dur)
        except ValueError:
             md_end = current_start.replace(year=current_start.year + y_dur, day=28)
        
        if md_end > dob:
            # MD Entry
            md_entry = {
                "lord": lord,
                "level": 1,
                "start": current_start,
                "end": md_end
            }
            
            if depth > 1:
                md_entry["sub_periods"] = generate_vimsottari_sub_periods(
                    current_start,
                    lord,
                    float(y_dur),
                    2,
                    depth
                )
                    
            timeline.append(md_entry)
        
        current_start = md_end
        if current_start > life_end:
            break
            
    return timeline


