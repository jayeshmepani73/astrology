import datetime
from astrology.constants import VIMSHOTTARI_ORDER, DASHA_YEARS

# Constants
NAK_SPAN = 13.333333333333334 # 13 deg 20 min
TOTAL_DASHA_YEARS = 120

def add_ymd(start_date, years, months, days):
    """
    Adds Years, Months (30 days), and Days to a date.
    Standard Vedic Astrology logic: 1 Month = 30 Days. 1 Year = 12 Months = 360 Days.
    However, for Timeline generation on Gregorian Calendar, we usually:
    1. Add Years (Gregorian).
    2. Add Months (Calendar months or 30 days?). 
       Most Vimsottari software uses:
       EndDate = StartDate + DurationYears (Gregorian) + DurationMonths + DurationDays.
       Let's stick to the method that produced '24-08-2021' to '24-08-2039' (exactly 18 years).
       This implies we should use `relativedelta` for years/months if possible, 
       OR simply: Date + (Years * 365.25??). 
       Wait, User's Ref Image showed "24-08-2021" to "24-08-2039". That is exactly 18 calendar years.
    
    If we use 360 days/year, it would drift by ~5 days per year relative to Gregorian.
    Since the User's Ref Image matches Gregorian Years (18y for Rahu), 
    we must use **Calendar Years** addition.
    
    Sub-periods (e.g. Venus-Mars = 1y 2m 0d):
    Should we add 1 calendar year + 2 calendar months?
    """
    # Simple recursive addition wrapper
    # But we don't have dateutil.relativedelta in standard lib (unless installed).
    # We must approximate or implement a robust 'add_calendar_years' helper.
    # Given the strict environment, we can assume 'dateutil' might not be available or risky.
    # Let's use simple logic:
    
    # Target Year
    y = start_date.year + years
    m = start_date.month + months
    d = start_date.day + days
    
    # Adjust months > 12
    while m > 12:
        m -= 12
        y += 1
    
    # Adjust days (approximate 30 day months for carry over? Or simpler?)
    # The most universally accepted Vimsottari Date finding method in software:
    # Convert duration to Days using 365.2425? NO, that drifts.
    
    # Let's try to be as close to 'dateutil' as possible without importing it if possible,
    # OR better: Is dateutil available? It usually is in python envs.
    # If not, we do best effort.
    
    # To avoid import errors, let's use a simpler "mixed" approach:
    # 1. Add Years via timedelta (approx 365.25) -> NO.
    # 2. Add Exact Days?
    
    # Let's look at the result: "2021-08-24" to "2039-08-24".
    # This is EXACTLY 18 years.
    # So we MUST add calendar years.
    
    try:
        new_date = start_date.replace(year=start_date.year + years)
    except ValueError:
        # Leap year case: Feb 29 + 1 year -> Feb 28
        new_date = start_date.replace(year=start_date.year + years, day=28)
        
    # Add months (approx 30.4 days? or strict calendar months?)
    # Reference: Jup-Jup is 2y 1m 18d.
    # Let's convert (y, m, d) to total days using a standard constant?
    # NO. If Rahu is exactly 18 years, then sub-periods must sum up exactly to 18 years.
    
    # Let's use a "TimeDelta" approach based on 365.242199 days per year?
    # No, that drifts.
    
    # Let's stick to the user's drift report. "Timing is bit off".
    # My previous code used `days = years * 365.2425`.
    # This caused a drift.
    # The reference is likely using:
    # Duration = Years + Months/12 + Days/360.
    
    # Let's attempt to simply add total days assuming 1 Year = 365.2425 days?
    # Wait, 24-08-2021 to 24-08-2039 is exactly 18 years.
    # If I use 365.2425 * 18 = 6574.365 days.
    # 24-08-39 - 24-08-21 = 6574 days (approx).
    
    # Okay, let's use a robust function that handles fractional adds.
    # But effectively:
    # We calculate the End Date of a Dasha by adding its Fraction of the Total Cycle.
    
    # Better approach to avoid cumulative drift:
    # Calculate offset from Start of Cycle for EVERY sub-period, rather than adding to previous.
    pass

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


