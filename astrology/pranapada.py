"""
pranapada.py (updated)

Compute Pranapada (प्राणपद) per classical BPHS rules.

Changes from previous:
 - Default uses natal Sun longitude (BPHS-authoritative / recommended).
 - Optionally can use Sun-at-sunrise (useful for some practitioner variants).
 - Clean timezone and JD handling.
 - Clear debug output for validation.

Public function:
    compute_pranapada(birth, sun_reference='natal', use_topocentric_sun=False)

Arguments:
 - birth: dict with keys year,month,day,hour,minute,second,timezone,latitude,longitude
 - sun_reference: 'natal' (default) or 'sunrise'
 - use_topocentric_sun: False by default (geocentric sidereal is standard in Vedic)
"""

from datetime import timedelta, timezone
import math
import swisseph as swe

from astronomy.ephemeris import normalize, SIDM_MAP
from astronomy.sun_times import get_sunrise_sunset, get_birth_datetime
from config import AYANAMSA

# Ensure Sidereal Ayanamsa selection (Lahiri default if config missing)
def _ensure_sidereal():
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)

# ------------------------
# Helpers
# ------------------------
def _last_sunrise_before(birth):
    """
    Return timezone-aware datetime of most recent sunrise before birth moment.
    Uses get_sunrise_sunset for birth day and previous day fallback.
    """
    birth_dt = get_birth_datetime(birth)
    sr_today, ss_today = get_sunrise_sunset(birth)

    if birth_dt >= sr_today:
        return sr_today
    # previous day's sunrise
    prev = (birth_dt.date() - timedelta(days=1))
    prev_birth = birth.copy()
    prev_birth["year"] = prev.year
    prev_birth["month"] = prev.month
    prev_birth["day"] = prev.day
    sr_prev, _ = get_sunrise_sunset(prev_birth)
    return sr_prev

def _dt_to_jd_ut(dt):
    """Convert timezone-aware datetime to Julian day UT (float) for swe.julday."""
    if dt.tzinfo is not None:
        dt_utc = dt.astimezone(timezone.utc)
    else:
        # assume dt already UTC if naive (but ideally always tz-aware)
        dt_utc = dt
    return swe.julday(dt_utc.year, dt_utc.month, dt_utc.day,
                      dt_utc.hour + dt_utc.minute/60.0 + dt_utc.second/3600.0)

def _sun_longitude_at_dt(dt, topocentric=False, birth=None):
    """
    Return Sun longitude (sidereal) at given datetime `dt`.
    - topocentric: placeholder flag (if True, you may compute topocentric sun using swe with observer coords).
      For now this returns geocentric sidereal longitude (standard Vedic).
    - birth required if topocentric True (for lat/lon).
    """
    _ensure_sidereal()
    jd = _dt_to_jd_ut(dt)
    flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL
    # If topocentric needed, we would use swe.calc_topo or relevant flags; keep geocentric default
    # (Most Vedic practice uses geocentric sidereal Sun; topocentric differences are <~0.01° for Sun)
    lon = swe.calc_ut(jd, swe.SUN, flags)[0][0]
    return normalize(lon)

# ------------------------
# Main function
# ------------------------
def compute_pranapada(birth, sun_reference='natal', use_topocentric_sun=False, debug=False):
    """
    Compute pranapada longitude and breakdown.

    Parameters:
      birth (dict): year,month,day,hour,minute,second,timezone,latitude,longitude
      sun_reference (str): 'natal' (default) or 'sunrise'
      use_topocentric_sun (bool): placeholder; default False -> geocentric sidereal Sun
      debug (bool): include debug info in return

    Returns:
      dict with keys:
        - pranapada_deg (0..360)
        - pranapada_sign_index (0..11)
        - pranapada_deg_in_sign (0..30)
        - debug (if debug=True): intermediate values
    """

    _ensure_sidereal()

    birth_dt = get_birth_datetime(birth)
    # determine the reference sunrise used for elapsed time
    sunrise_ref = _last_sunrise_before(birth)
    elapsed_seconds = (birth_dt - sunrise_ref).total_seconds()
    # 1 vighati = 24 seconds
    elapsed_vighatis = elapsed_seconds / 24.0

    # X_signs = elapsed_vighatis / 15
    x_signs = elapsed_vighatis / 15.0
    # reduce modulo 12 signs
    x_signs_mod = x_signs % 12.0
    x_deg = x_signs_mod * 30.0

    # choose which Sun longitude to use:
    if sun_reference == 'natal':
        # natal Sun at birth-time (strict BPHS preference per reviewer)
        jd_birth = _dt_to_jd_ut(birth_dt)
        flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL
        sun_lon = normalize(swe.calc_ut(jd_birth, swe.SUN, flags)[0][0])
        used_sun_ref = 'natal'
        used_sun_dt = birth_dt.isoformat()
    elif sun_reference == 'sunrise':
        sr = sunrise_ref
        sun_lon = _sun_longitude_at_dt(sr, topocentric=use_topocentric_sun, birth=birth)
        used_sun_ref = 'sunrise'
        used_sun_dt = sr.isoformat()
    else:
        raise ValueError("sun_reference must be 'natal' or 'sunrise'")

    # Sun sign index (0..11)
    sun_sign = int(math.floor(sun_lon / 30.0))
    rem3 = sun_sign % 3
    # BPHS sign-type adjustment:
    # rem3 == 0 -> movable -> add 0
    # rem3 == 2 -> dual (dvisvabhava) -> add 120 deg
    # rem3 == 1 -> fixed (sthira) -> add 240 deg
    if rem3 == 0:
        add_adj = 0.0
    elif rem3 == 2:
        add_adj = 120.0
    else:
        add_adj = 240.0

    pranapada_deg = normalize(sun_lon + x_deg + add_adj)
    sign_index = int(math.floor(pranapada_deg / 30.0))
    deg_in_sign = pranapada_deg % 30.0

    result = {
        "pranapada_deg": pranapada_deg,
        "pranapada_sign_index": sign_index,
        "pranapada_deg_in_sign": deg_in_sign
    }

    if debug:
        result["debug"] = {
            "birth_dt_iso": birth_dt.isoformat(),
            "sunrise_ref_iso": sunrise_ref.isoformat(),
            "elapsed_seconds": elapsed_seconds,
            "elapsed_vighatis": elapsed_vighatis,
            "x_signs": x_signs,
            "x_signs_mod": x_signs_mod,
            "x_deg": x_deg,
            "used_sun_reference": used_sun_ref,
            "used_sun_datetime": used_sun_dt,
            "sun_longitude_used": sun_lon,
            "sun_sign_index": sun_sign,
            "sign_type_adj_deg": add_adj
        }

    return result
