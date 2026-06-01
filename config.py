# config.py
from astronomy import jme_compat as jme
from astronomy.ephemeris import to_jd_utc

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

# Calculate Exact Ayanamsa (Standard Lahiri / Chitrapaksha)
# Matches AstroSage and official Indian Ephemeris (IAU 2000/2006 models).
# Target: ~23° 53' 40" for Sept 16, 2002.
jd_birth, _ = to_jd_utc(BIRTH)
jme.set_sid_mode(jme.SIDM_LAHIRI)
AYANAMSA_DEG = jme.get_ayanamsa_ut(jd_birth)
AYANAMSA = "LAHIRI"

# Panchanga-only global calendar mode. Accepted values: "Amanta", "Purnimanta".
PANCHANGA_CALENDAR_TYPE = "Amanta"

print(f"AYANAMSA_DEG: {AYANAMSA_DEG}")
print(f"AYANAMSA: {AYANAMSA}")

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
