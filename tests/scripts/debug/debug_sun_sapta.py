from astrology.divisional import divisional
from astrology.shadbala import ShadbalaCalculator
from astronomy.ephemeris import get_julian_day, get_planets
from tests.scripts.debug.config import BIRTH

planets = get_planets(BIRTH)
asc = planets.get("Ascendant", 0.0)
jd = get_julian_day(BIRTH)

calc = ShadbalaCalculator(planets, asc, jd, BIRTH)
sun_lon = planets["Sun"]

vargas = [1, 2, 3, 7, 9, 12, 30]
print(f"Sun Longitude: {sun_lon}")

for v in vargas:
    sign_idx, deg_in_sign = divisional(sun_lon, v)
    score = calc.get_varga_score(
        "Sun", sign_idx, deg_in_sign=deg_in_sign, is_d1=(v == 1)
    )
    # Check relationship
    from astrology.constants import SIGN_LORDS

    lord = SIGN_LORDS[sign_idx]
    rel = calc.get_compound_relationship("Sun", lord)
    print(f"D{v}: Sign={sign_idx} (Lord={lord}) | Rel={rel} | Score={score}")
