import calendar
import datetime


def r9(x):
    """Universal standardization helper casting input to float and rounding to precisely 9 decimal places."""
    try:
        return round(float(x), 9)
    except (ValueError, TypeError):
        return 0.0


def to_dms(deg):
    """Converts decimal degrees to (Degrees, Minutes, Seconds) tuple."""
    d = int(deg)
    rem_d = abs(deg - d)
    m = int(rem_d * 60)
    s = (rem_d * 60 - m) * 60
    return d, m, s


def normalize(x):
    """Normalize angle to 0-360 degrees."""
    return x % 360


def get_angular_distance(a, b):
    """Shortest distance between two angles on circle (0-180)."""
    diff = abs(a - b)
    if diff > 180:
        diff = 360 - diff
    return diff


def get_sign(lon):
    """Get sign index (0-11) from longitude."""
    return int(lon / 30) % 12


def get_sign_lon(lon):
    """Get degrees within the sign (0-30)."""
    return lon % 30


def get_house_num_from_lagna(sign_idx, asc_sign_idx):
    """Calculates house number (1-12) based on sign and ascendant sign."""
    return count_signs(sign_idx, asc_sign_idx)


def count_signs(target, start, forward=True):
    """Calculates inclusive sign count (1-12) between two signs."""
    if forward:
        return (target - start) % 12 + 1
    else:
        return (start - target) % 12 + 1


def get_time_diff_minutes_precise(dt1, dt2):
    """Calculates high-precision difference in minutes between two datetime objects."""
    diff = dt1 - dt2
    return diff.total_seconds() / 60.0


def get_navamsa_sign(lon):
    """Calculates Navamsha sign index (0-11)."""
    return int((lon * 9) / 30) % 12


def get_duration_ymd(total_years, fraction_of_120=1.0):
    """
    Converts a fractional period into Years, Months, Days.
    """
    val = total_years * fraction_of_120

    years = int(val)
    rem_y = val - years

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
    year_diff = (dt.month + m - 1) // 12
    new_month = (dt.month + m - 1) % 12 + 1
    new_year = dt.year + year_diff

    # Clamp day
    _, days_in_month = calendar.monthrange(new_year, new_month)
    new_day = min(dt.day, days_in_month)

    dt = dt.replace(year=new_year, month=new_month, day=new_day)

    # 3. Add Days
    dt = dt + datetime.timedelta(days=d_float)

    return dt
