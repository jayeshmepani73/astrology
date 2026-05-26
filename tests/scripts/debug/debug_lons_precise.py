from astronomy.time_utils import to_jd_utc

from astronomy import jme_compat as jme

BIRTH = {
    "year": 2002,
    "month": 9,
    "day": 16,
    "hour": 23,
    "minute": 37,
    "second": 0,
    "timezone": "Asia/Kolkata",
}

jd_utc, _ = to_jd_utc(BIRTH)
jme.set_sid_mode(jme.SIDM_LAHIRI)

PLANETS = {
    "Sun": jme.SUN,
    "Moon": jme.MOON,
    "Mars": jme.MARS,
    "Mercury": jme.MERCURY,
    "Jupiter": jme.JUPITER,
    "Venus": jme.VENUS,
    "Saturn": jme.SATURN,
}

print(f"JD UTC: {jd_utc}")
ayan = jme.get_ayanamsa_ut(jd_utc)
print(f"Ayanamsa: {ayan}")

for name, pid in PLANETS.items():
    res = jme.calc_ut(jd_utc, pid, jme.FLG_SIDEREAL)
    lon = res[0][0]
    print(f"{name}: {lon}")
