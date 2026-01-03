"""

Strict Parāśarī computation of ALL classical Upagrahas (11 total).

Sources:
- Brihat Parashara Hora Shastra (Ch. 3)
- Phaladipika
- Uttara Kalamrita
- Jagannatha Hora (reference behavior)

Groups:
A) Dhumādi (Sun-based) → 5
B) Gulikādi (Time-based) → 6
"""

import datetime
import swisseph as swe

# Note: Adjusted imports to match project structure
from astronomy.ephemeris import normalize
from astronomy.sun_times import get_interval_and_start, get_birth_datetime

# =============================================================================
# A. DHUMĀDI GROUP (Sun-based) — 5
# =============================================================================

def dhumadi_upagrahas(sun_long):
    """
    Pure longitude-based shadow points (BPHS 3.64–66).
    """
    dhuma = normalize(sun_long + 133.3333333333)
    vyatipata = normalize(360.0 - dhuma)
    parivesha = normalize(vyatipata + 180.0)
    indrachapa = normalize(360.0 - parivesha)
    upaketu = normalize(indrachapa + 16.6666666667)

    return {
        "Dhuma": dhuma,
        "Vyatipata": vyatipata,
        "Parivesha": parivesha,
        "Indrachapa": indrachapa,
        "Upaketu": upaketu
    }

# =============================================================================
# B. GULIKĀDI GROUP (Time-based) — 6
# =============================================================================

SUN, MOON, MARS, MERCURY, JUPITER, VENUS, SATURN = range(7)

MANDI_GHATI_DAY = {
    SUN: 26, MOON: 22, MARS: 18,
    MERCURY: 14, JUPITER: 10, VENUS: 6, SATURN: 2
}

MANDI_GHATI_NIGHT = {
    SUN: 10, MOON: 6, MARS: 2,
    MERCURY: 26, JUPITER: 22, VENUS: 18, SATURN: 14
}

def _ascendant_at_time(dt, birth):
    from astronomy.ephemeris import SIDM_MAP
    from config import AYANAMSA

    swe.set_sid_mode(SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI))

    if dt.tzinfo:
        dt = dt.astimezone(datetime.timezone.utc)

    jd = swe.julday(
        dt.year, dt.month, dt.day,
        dt.hour + dt.minute / 60 + dt.second / 3600
    )

    ayan = swe.get_ayanamsa_ut(jd)
    _, ascmc = swe.houses(jd, birth["latitude"], birth["longitude"])
    return normalize(ascmc[0] - ayan)

def _planetary_part_index(planet, weekday, is_day):
    # Night: Starts from 5th Lord (BPHS Standard)
    start = weekday if is_day else (weekday + 4) % 7
    lord = start
    for part in range(1, 8):
        if lord == planet:
            return part
        lord = (lord + 1) % 7
    raise RuntimeError("Invalid planetary cycle")

def _portion_time(start, interval, part, position="middle"):
    base = interval / 8.0
    if position == "beginning":
        offset = base * (part - 1)
    elif position == "middle":
        offset = base * (part - 0.5)
    else:
        # End or other
        offset = base * (part - 0.000001)
    return start + datetime.timedelta(seconds=offset)

def gulikadi_upagrahas(birth):
    interval, start, is_day = get_interval_and_start(birth)
    birth_dt = get_birth_datetime(birth)

    weekday = (birth_dt.weekday() + 1) % 7  # Sun=0

    result = {}

    result["Gulika"] = _ascendant_at_time(
        _portion_time(start, interval,
            _planetary_part_index(SATURN, weekday, is_day),
            "beginning"),
        birth
    )

    result["Kaala"] = _ascendant_at_time(
        _portion_time(start, interval,
            _planetary_part_index(SUN, weekday, is_day)),
        birth
    )

    result["Mrityu"] = _ascendant_at_time(
        _portion_time(start, interval,
            _planetary_part_index(MARS, weekday, is_day)),
        birth
    )

    result["Artha Prahara"] = _ascendant_at_time(
        _portion_time(start, interval,
            _planetary_part_index(MERCURY, weekday, is_day)),
        birth
    )

    result["Yama Ghantaka"] = _ascendant_at_time(
        _portion_time(start, interval,
            _planetary_part_index(JUPITER, weekday, is_day)),
        birth
    )

    ghati = (
        MANDI_GHATI_DAY[weekday] if is_day
        else MANDI_GHATI_NIGHT[weekday]
    )
    mandi_time = start + datetime.timedelta(seconds=interval * (ghati / 30))
    result["Mandi"] = _ascendant_at_time(mandi_time, birth)

    return result

# =============================================================================
# MASTER WRAPPER — ALL 11
# =============================================================================

def compute_all_upagrahas(sun_longitude, birth):
    """
    Returns all 11 classical Parāśarī upagrahas.
    """
    out = {}
    out.update(dhumadi_upagrahas(sun_longitude))
    out.update(gulikadi_upagrahas(birth))
    return out
