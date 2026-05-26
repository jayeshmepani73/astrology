from astrology.constants import SIGN_LORDS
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

print(f"Sun Lon: {sun_lon}")

total = 0
for v in vargas:
    sign, deg = divisional(sun_lon, v)
    lord = SIGN_LORDS[sign]
    rel = calc.get_compound_relationship("Sun", lord)
    score = calc.get_varga_score("Sun", sign, deg, is_d1=(v == 1))
    print(f"D{v}: Sign={sign} (Lord={lord}) | Rel={rel} | Score={score}")
    total += score

print(f"Total: {total}")
