# config.py

BIRTH = {
    "year": 2002,
    "month": 9,
    "day": 16,
    "hour": 23,
    "minute": 37,
    "second": 0,
    "timezone": "Asia/Kolkata",
    "latitude": 23.250000,
    "longitude": 69.666667,
}

NAME = "Jayesh Mepani"

from astronomy import jme_compat as jme
from astronomy.ephemeris import to_jd_utc

# Calculate Exact Ayanamsa (Standard Lahiri / Chitrapaksha)
# Matches AstroSage and official Indian Ephemeris (IAU 2000/2006 models).
# Target: ~23° 53' 40" for Sept 16, 2002.
jd_birth, _ = to_jd_utc(BIRTH)
jme.set_sid_mode(jme.SIDM_LAHIRI)  # Standard Lahiri (matches AstroSage)
AYANAMSA_DEG = jme.get_ayanamsa_ut(jd_birth)
AYANAMSA = "LAHIRI"

# Prints moved to debug only to avoid noise in normal runs
# import logging
# logging.getLogger(__name__).debug("AYANAMSA_DEG: %s", AYANAMSA_DEG)
# logging.getLogger(__name__).debug("AYANAMSA: %s", AYANAMSA)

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
