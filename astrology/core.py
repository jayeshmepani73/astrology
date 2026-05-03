import math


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
    """Get house number (1-12) relative to ascendant sign."""
    return count_signs(sign_idx, asc_sign_idx)


def count_signs(target_sign: int, start_sign: int, forward: bool = True) -> int:
    """Count number of signs from start_sign to target_sign inclusive."""
    if forward:
        return ((target_sign - start_sign) % 12) + 1
    else:
        return ((start_sign - target_sign) % 12) + 1


def get_time_diff_minutes_precise(target_dt, reference_dt) -> float:
    """Returns (target - reference) in minutes with fractional precision."""
    diff_seconds = (target_dt - reference_dt).total_seconds()
    if diff_seconds < 0:
        diff_seconds += 86400.0
    return diff_seconds / 60.0


def r9(x):
    """Return numeric values without applying project-level precision rounding."""
    return float(x)


def to_dms(deg):
    """Convert decimal degrees to degrees-minutes-seconds string."""
    d = int(deg)
    m = int((deg - d) * 60)
    s = (deg - d - m / 60) * 3600
    return f"{d}° {m}' {s}\""
