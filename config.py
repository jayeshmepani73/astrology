# config.py
from astrology.constants import SIDM_MAP
from astronomy import jme_compat as jme
from astronomy.ephemeris import to_jd_utc

BIRTH = {
    "year": 2002,
    "month": 9,
    "day": 16,
    "hour": 23,
    "minute": 55,
    "second": 40,
    # Time input modes:
    # - Modern recorded birth time: use a normal IANA timezone only, e.g. "Asia/Kolkata".
    # - Historical Local Mean Time: keep timezone as a fallback label, set
    #   time_system="LMT", and set utc_offset_seconds to longitude-derived UTC offset.
    # - If utc_offset_seconds is present, it overrides timezone for natal JD/sun timing.
    "timezone": "Asia/Kolkata",
    # "time_system": "LMT",
    # "utc_offset_seconds": 19773,
    "latitude": 23.250000,
    "longitude": 69.666667,
    "altitude": 110.0,
    "place": "Bhuj, Gujarat, India",
}

NAME = "Jayesh Mepani"
AYANAMSA = "TRUE_LAHIRI"

# Calculate Exact Ayanamsa (Standard Lahiri / Chitrapaksha)
# Matches AstroSage and official Indian Ephemeris (IAU 2000/2006 models).
# Target: ~23° 53' 40" for Sept 16, 2002.
jd_birth, _ = to_jd_utc(BIRTH)
jme.set_sid_mode(SIDM_MAP.get(AYANAMSA.upper(), jme.SIDM_LAHIRI))
AYANAMSA_DEG = jme.get_ayanamsa_ut(jd_birth)

# Panchanga-only global calendar mode. Accepted values: "Amanta", "Purnimanta".
PANCHANGA_CALENDAR_TYPE = "Amanta"
PANCHANGA_LOCALE = "en"
# Canonical Ṣaṇṇavati default. Other presentation profiles may be added
# without changing the astronomical/tithi engine.
PANCHANG_SHANNAVATI_PROFILE = "dharma_sindhu"

import logging

logging.getLogger("config").debug("AYANAMSA_DEG: %s", AYANAMSA_DEG)
logging.getLogger("config").debug("AYANAMSA: %s", AYANAMSA)

DIVISIONS = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    16,
    20,
    24,
    27,
    30,
    40,
    45,
    60,
    72,
    81,
    108,
    144,
    150,
    300,
]
