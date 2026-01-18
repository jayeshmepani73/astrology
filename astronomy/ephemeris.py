import swisseph as swe
from .time_utils import to_jd_utc
from config import AYANAMSA, AYANAMSA_DEG
from astrology.constants import PLANETS_LIST, SIDM_MAP, SWISSEPH_PLANET_IDS as PLANETS

def normalize(x): return x % 360

def to_dms(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    s = round((deg - d - m/60) * 3600, 2)
    return f"{d}° {m}' {s}\""

def _set_ayanamsa(jd):
    """Set Sidereal Mode based on Config."""
    try:
        if AYANAMSA_DEG is not None:
            # User forcing a specific value.
            # set_sid_mode(SIDM_USER, t0, ayan_t0). 
            # t0 = Reference Date (JD), ayan_t0 = Value at t0
            swe.set_sid_mode(swe.SIDM_USER, jd, AYANAMSA_DEG)
            return
    except ImportError:
        pass
    except AttributeError:
        pass
        
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)

def get_planets(birth):
    jd, _ = to_jd_utc(birth)
    
    # Set Sidereal Mode
    _set_ayanamsa(jd)
    
    out = {}
    flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL
    
    for p, pid in PLANETS.items():
        # result is (data_tuple, return_flags)
        out[p] = normalize(swe.calc_ut(jd, pid, flags)[0][0])
        
    out["Ketu"] = normalize(out["Rahu"] + 180)
    return out

def get_ascendant(birth):
    jd, _ = to_jd_utc(birth)
    
    # Set Sidereal Mode for consistency
    _set_ayanamsa(jd)
    ayanamsa = swe.get_ayanamsa_ut(jd)
    
    _, ascmc = swe.houses(jd, birth["latitude"], birth["longitude"])
    # ascmc[0] is tropical ascendant. Subtract ayanamsa for sidereal.
    return normalize(ascmc[0] - ayanamsa)

def get_julian_day(birth):
    """Return Julian Day as a float (wrapper around to_jd_utc)."""
    jd, _ = to_jd_utc(birth)
    return jd

def get_ayanamsa(jd):
    """Return current Ayanamsa value for the given Julian Day."""
    _set_ayanamsa(jd)
    return swe.get_ayanamsa_ut(jd)
