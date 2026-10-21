import calendar
import datetime
import math
from typing import Any

from astrology.zodiac_division import navamsa_sign

SECONDS_PER_HOUR = 3600.0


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
    return navamsa_sign(lon)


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


# ===== NEW MATH HELPERS (Ported from panchang-core) =====


def signed_diff(angle: float, target: float) -> float:
    """Calculates signed angular difference within (-180, 180]."""
    diff = normalize(angle - target)
    if diff > 180.0:
        diff -= 360.0
    return diff


def minimal_angular_separation(a: float, b: float) -> float:
    """Shortest arc between two longitudes (0-180)."""
    delta = abs(normalize(a) - normalize(b))
    return min(delta, 360.0 - delta)


def to_decimal_hours(dt: datetime.datetime) -> float:
    """Converts datetime to decimal hours (0-24)."""
    return (
        dt.hour + dt.minute / 60.0 + (dt.second + dt.microsecond / 1_000_000) / 3600.0
    )


def to_decimal_hours_from_base(dt: datetime.datetime, base: datetime.datetime) -> float:
    """Calculates decimal hours passed from a base datetime."""
    diff = (dt - base).total_seconds()
    return diff / 3600.0


def format_time(dt: datetime.datetime, notation: str = "12h") -> str:
    """Formats time according to 12h or 24h notation."""
    if notation == "24h":
        return dt.strftime("%H:%M:%S")
    return dt.strftime("%I:%M:%S %p")


def format_date_time(dt: datetime.datetime, fmt: str = "indian_12h") -> str:
    """Formats date and time according to Indian or ISO standards."""
    if fmt == "indian_24h":
        return dt.strftime("%d/%m/%Y %H:%M:%S")
    if fmt == "iso8601":
        return dt.isoformat()
    # Default indian_12h
    return dt.strftime("%d/%m/%Y %I:%M:%S %p")


def format_angle(angle: float, unit: str = "degree") -> Any:
    """Formats an angle as decimal degrees or DMS string."""
    if unit == "dms":
        d, m, s = to_dms(angle)
        return f"{d}° {m}' {s:.2f}\""
    return normalize(angle)


def format_duration(minutes: float) -> str:
    """Formats minutes using the panchang-core mixed duration convention."""
    h = int(math.floor(minutes / 60.0))
    m = int(math.floor(minutes % 60.0))
    s = (minutes * 60.0) % 60.0
    s_str = f"{s:.14g}"
    if h > 0:
        return f"{h}h {m}m {s_str}s"
    return f"{m}m {s_str}s"
