import datetime

import pytz

from astrology.constants import JME_PLANET_IDS as PLANETS
from astrology.constants import SIDM_MAP

# ==============================================================================
# UTILITIES (Centralized imports where possible)
# ==============================================================================
# Import normalize from central location for consistency
# Import to_dms from central location for consistency
from astrology.core import normalize, to_dms
from astronomy import jme_compat as jme


def get_tzinfo(birth):
    """Return fixed-offset tzinfo when a historical LMT offset is configured."""
    if "utc_offset_seconds" in birth:
        offset = datetime.timedelta(seconds=float(birth["utc_offset_seconds"]))
        return datetime.timezone(offset, birth.get("time_system", "LMT"))
    return pytz.timezone(birth["timezone"])


def to_jd_utc(birth):
    """
    Convert birth time dictionary to Julian Day in UTC.
    """
    local_dt = datetime.datetime(
        birth["year"],
        birth["month"],
        birth["day"],
        birth["hour"],
        birth["minute"],
        birth["second"],
        int(birth.get("microsecond", 0)),
    )
    tz = get_tzinfo(birth)
    try:
        local_dt = tz.localize(local_dt)
    except AttributeError:
        local_dt = local_dt.replace(tzinfo=tz)
    except ValueError:
        pass
    utc_dt = local_dt.astimezone(pytz.UTC)
    hour_decimal = (
        utc_dt.hour
        + utc_dt.minute / 60.0
        + (utc_dt.second + utc_dt.microsecond / 1_000_000.0) / 3600.0
    )
    return jme.julday(utc_dt.year, utc_dt.month, utc_dt.day, hour_decimal), 0


# ==============================================================================
# CORE CORE
# ==============================================================================


def _set_ayanamsa(jd):
    from config import AYANAMSA, AYANAMSA_DEG

    # USER keeps a fixed degree. Named modes, including True Citra, are computed.
    if str(AYANAMSA).upper() == "USER" and AYANAMSA_DEG is not None:
        jme.set_sid_mode(jme.SIDM_USER, jd, AYANAMSA_DEG)
        return
    mode = SIDM_MAP.get(str(AYANAMSA).upper())
    if mode is None:
        raise ValueError(f"Unknown ayanamsa: {AYANAMSA}")
    jme.set_sid_mode(mode)


def get_planets(birth):
    jd, _ = to_jd_utc(birth)
    _set_ayanamsa(jd)
    out = {}
    flags = jme.FLG_JME | jme.FLG_SIDEREAL
    for p, pid in PLANETS.items():
        res, _ = jme.calc_ut(jd, pid, flags)
        out[p] = normalize(res[0])
    out["Ketu"] = normalize(out["Rahu"] + 180)
    return out


def get_full_orbital_data(birth):
    """
    Returns longitudes, latitudes, and speeds for all planets.
    Used for advanced Samhita calculations (Graha Yuddha, etc.)
    """
    jd, _ = to_jd_utc(birth)
    _set_ayanamsa(jd)
    longs = {}
    lats = {}
    speeds = {}
    flags = jme.FLG_JME | jme.FLG_SIDEREAL
    for p, pid in PLANETS.items():
        res, _ = jme.calc_ut(jd, pid, flags)
        longs[p] = normalize(res[0])
        lats[p] = res[1]
        speeds[p] = res[3]

    # Ketu is Rahu + 180
    longs["Ketu"] = normalize(longs["Rahu"] + 180)
    lats["Ketu"] = -lats["Rahu"]  # Mirror node
    speeds["Ketu"] = speeds["Rahu"]  # Usually same speed magnitude and direction? Check
    # Actually Ketu and Rahu move together.

    return longs, lats, speeds


def get_ascendant(birth):
    jd, _ = to_jd_utc(birth)
    _set_ayanamsa(jd)
    ayanamsa = jme.get_ayanamsa_ut(jd, jme.SIDM_TRUE_CITRA)
    _, ascmc = jme.houses(jd, birth["latitude"], birth["longitude"])
    return normalize(ascmc[0] - ayanamsa)


def get_julian_day(birth):
    jd, _ = to_jd_utc(birth)
    return jd


def get_ayanamsa(jd):
    _set_ayanamsa(jd)
    return jme.get_ayanamsa_ut(jd, jme.SIDM_TRUE_CITRA)


def calculate_planets(dt, lat, lon):
    """Bridge for generic calls (Lal Kitab/Varshphal)."""
    jd = jme.jd_from_datetime(dt)
    _set_ayanamsa(jd)
    out = {}
    flags = jme.FLG_JME | jme.FLG_SIDEREAL
    for p, pid in PLANETS.items():
        out[p] = normalize(jme.calc_ut(jd, pid, flags)[0][0])
    out["Ketu"] = normalize(out["Rahu"] + 180)
    return out


def calculate_houses(dt, lat, lon):
    """Bridge for generic calls."""
    jd = jme.jd_from_datetime(dt)
    _set_ayanamsa(jd)
    ayan = jme.get_ayanamsa_ut(jd, jme.SIDM_TRUE_CITRA)
    cusps, ascmc = jme.houses(jd, lat, lon)
    return [normalize(c - ayan) for c in cusps], [normalize(a - ayan) for a in ascmc]
