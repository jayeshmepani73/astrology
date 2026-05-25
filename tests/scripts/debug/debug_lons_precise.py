from astronomy import jme_compat as swe
from astronomy.time_utils import to_jd_utc

BIRTH = {
    "year": 2002, "month": 9, "day": 16,
    "hour": 23, "minute": 37, "second": 0,
    "timezone": "Asia/Kolkata"
}

jd_utc, _ = to_jd_utc(BIRTH)
swe.set_sid_mode(swe.SIDM_LAHIRI)

PLANETS = {
    "Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS,
    "Mercury": swe.MERCURY, "Jupiter": swe.JUPITER,
    "Venus": swe.VENUS, "Saturn": swe.SATURN
}

print(f"JD UTC: {jd_utc}")
ayan = swe.get_ayanamsa_ut(jd_utc)
print(f"Ayanamsa: {ayan}")

for name, pid in PLANETS.items():
    res = swe.calc_ut(jd_utc, pid, swe.FLG_SIDEREAL)
    lon = res[0][0]
    print(f"{name}: {lon}")
