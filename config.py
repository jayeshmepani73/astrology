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

# Current-moment features (transits, hora, panchapakshi). Precise Bhuj.
CURRENT = {
    "latitude": 23.2472446,
    "longitude": 69.668339,
    "altitude": 0.0,
    "timezone": "Asia/Kolkata",
}

NAME = "Jayesh Mepani"
AYANAMSA = "TRUE_LAHIRI"

# True Citra (TRUE_LAHIRI): Spica at 180° on the true equinox of date.
# At this birth instant the value is 23.874740° = 23° 52′ 29.06″.
jd_birth, _ = to_jd_utc(BIRTH)
_sidereal_mode = SIDM_MAP.get(AYANAMSA.upper())
if _sidereal_mode is None:
    raise ValueError(f"Unknown ayanamsa: {AYANAMSA}")
jme.set_sid_mode(_sidereal_mode)
AYANAMSA_DEG = jme.get_ayanamsa_ut(jd_birth)

# Panchanga-only global calendar mode. Accepted values: "Amanta", "Purnimanta".
PANCHANGA_CALENDAR_TYPE = "Amanta"
PANCHANGA_LOCALE = "en"
# Canonical Ṣaṇṇavati default. Other presentation profiles may be added
# without changing the astronomical/tithi engine.
PANCHANG_SHANNAVATI_PROFILE = "dharma_sindhu"
# Festival tradition used when a rule has tradition variants (panchang-core
# config('panchang.festivals.default_tradition')).
PANCHANG_DEFAULT_TRADITION = "Vaishnava"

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
