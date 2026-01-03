import swisseph as swe
from .time_utils import to_jd_utc
from config import AYANAMSA

# Map config string to swisseph SIDM constant
SIDM_MAP = {
    "LAHIRI": swe.SIDM_LAHIRI,
    "KP": swe.SIDM_KRISHNAMURTI,
    "RAMAN": swe.SIDM_RAMAN,
    "FAGAN": swe.SIDM_FAGAN_BRADLEY
}

PLANETS = {
    "Sun": swe.SUN,
    "Moon": swe.MOON,
    "Mars": swe.MARS,
    "Mercury": swe.MERCURY,
    "Jupiter": swe.JUPITER,
    "Venus": swe.VENUS,
    "Saturn": swe.SATURN,
    "Rahu": swe.TRUE_NODE
}

def normalize(x): return x % 360

def to_dms(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    s = round((deg - d - m/60) * 3600, 2)
    return f"{d}° {m}' {s}\""

def get_planets(birth):
    jd, _ = to_jd_utc(birth)
    
    # Set Sidereal Mode
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)
    
    out = {}
    flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL
    
    for p, pid in PLANETS.items():
        # result is (data_tuple, return_flags)
        # data_tuple is (longitude, latitude, distance, speed_long, speed_lat, speed_dist)
        out[p] = normalize(swe.calc_ut(jd, pid, flags)[0][0])
        
    out["Ketu"] = normalize(out["Rahu"] + 180)
    return out

def get_ascendant(birth):
    jd, _ = to_jd_utc(birth)
    
    # Set Sidereal Mode for consistency
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)
    ayanamsa = swe.get_ayanamsa_ut(jd)
    
    _, ascmc = swe.houses(jd, birth["latitude"], birth["longitude"])
    # ascmc[0] is tropical ascendant. Subtract ayanamsa for sidereal.
    return normalize(ascmc[0] - ayanamsa)

def get_julian_day(birth):
    """Return Julian Day as a float (wrapper around to_jd_utc)."""
    jd, _ = to_jd_utc(birth)
    return jd
