# retro_combust.py
"""
Retrograde and Combustion Detection

Implements classical Vedic planetary state detection:
- Retrograde (Vakri): speed < 0
- Stationary: |speed| ≈ 0
- Combustion (Astangata): angular separation from Sun within canonical orbs

Sources:
- Surya-Siddhanta (canonical combustion orbs)
- BPHS and classical texts (outer planet retrograde exclusion)
- Wikipedia Vakri grahas, Sri Garuda combustion references
"""

import swisseph as swe
from astronomy.ephemeris import normalize

def minimal_angular_separation(a, b):
    """Calculate shortest arc between two longitudes (0-180 degrees)."""
    d = abs(normalize(a) - normalize(b))
    return min(d, 360.0 - d)

# Canonical orbs from Surya-Siddhanta (degrees)
COMBUST_ORBS = {
    'Moon': 12.0,
    'Mars': 17.0,
    'Mercury': 14.0,   # 12 if retrograde
    'Jupiter': 11.0,
    'Venus': 10.0,     # 8 if retrograde
    'Saturn': 15.0
}

# Retrograde-specific orbs for inner planets
COMBUST_ORBS_RETRO = {
    'Mercury': 12.0,
    'Venus': 8.0
}

# Planet mapping (excluding Sun and nodes for combustion check)
PLANET_IDS = {
    'Moon': swe.MOON,
    'Mars': swe.MARS,
    'Mercury': swe.MERCURY,
    'Jupiter': swe.JUPITER,
    'Venus': swe.VENUS,
    'Saturn': swe.SATURN,
    'Rahu': swe.MEAN_NODE
}

def compute_retrograde_and_combust(jd_ut, use_nodes='mean', station_tol=1e-6, flags=None):
    """
    Compute retrograde and combustion states for all planets.
    
    Parameters:
        jd_ut: Julian Day (UT) as float
        use_nodes: 'mean' or 'true' - affects Rahu/Ketu handling
        station_tol: degrees/day threshold for stationary detection
        flags: Swiss Ephemeris flags (defaults to SWIEPH|SIDEREAL|SPEED)
    
    Returns:
        dict: planet_name -> state dict with keys:
            - lon: sidereal longitude
            - speed_deg_per_day: daily longitudinal motion
            - is_retrograde: boolean
            - is_stationary: boolean (|speed| <= tolerance)
            - is_combust: boolean
            - separation_from_sun: angular distance from Sun (degrees)
            - orb_used: combustion orb applied
            - notes: explanatory text
    """
    if flags is None:
        flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
    
    out = {}
    
    # Get Sun position first
    sun_xx = swe.calc_ut(jd_ut, swe.SUN, flags)[0]
    sun_lon = normalize(sun_xx[0])
    
    for pname, pid in PLANET_IDS.items():
        xx = swe.calc_ut(jd_ut, pid, flags)[0]
        lon = normalize(xx[0])
        speed = xx[3]  # longitudinal speed in degrees/day
        
        # Retrograde detection
        if pname == 'Moon':
            is_retro = False
        elif pname == 'Rahu':
            # Mean node is always retrograde; true node can vary
            if use_nodes == 'mean':
                is_retro = True
            else:
                is_retro = (speed < 0.0)
        else:
            is_retro = (speed < 0.0)
        
        # Stationary detection
        is_stationary = abs(speed) <= station_tol
        
        # Combustion calculation
        sep = minimal_angular_separation(lon, sun_lon)
        
        # Select appropriate orb
        orb = COMBUST_ORBS.get(pname)
        if is_retro and pname in COMBUST_ORBS_RETRO:
            orb = COMBUST_ORBS_RETRO[pname]
        
        # Apply classical rule: outer planets cannot be combust when retrograde
        if pname in ('Mars', 'Jupiter', 'Saturn') and is_retro:
            is_combust = False
            notes = "Outer planet retrograde → combustion excluded (classical rule)"
        else:
            is_combust = (orb is not None and sep <= orb)
            if is_combust:
                notes = f"sep={sep:.3f}° ≤ orb({orb}°)"
            else:
                notes = f"sep={sep:.3f}° > orb({orb}°)" if orb else "no orb defined"
        
        # Add Ketu (opposite of Rahu)
        if pname == 'Rahu':
            ketu_lon = normalize(lon + 180.0)
            ketu_sep = minimal_angular_separation(ketu_lon, sun_lon)
            ketu_is_combust = False  # Nodes typically not considered for combustion
            
            out['Ketu'] = {
                "lon": ketu_lon,
                "speed_deg_per_day": -speed,  # Ketu moves opposite to Rahu
                "is_retrograde": is_retro,
                "is_stationary": is_stationary,
                "is_combust": ketu_is_combust,
                "separation_from_sun": ketu_sep,
                "orb_used": None,
                "notes": "Ketu (opposite of Rahu); nodes not typically combust"
            }
        
        out[pname] = {
            "lon": lon,
            "speed_deg_per_day": speed,
            "is_retrograde": bool(is_retro),
            "is_stationary": bool(is_stationary),
            "is_combust": bool(is_combust),
            "separation_from_sun": sep,
            "orb_used": orb,
            "notes": notes
        }
    
    return out
