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
    return ((sign_idx - asc_sign_idx) % 12) + 1
