from astronomy.ephemeris import get_planets, get_julian_day
from astrology.divisional import divisional
from astrology.shadbala import ShadbalaCalculator
from astrology.constants import SIGN_LORDS
from tests.scripts.debug.config import BIRTH
from astronomy import jme_compat as swe

planets = get_planets(BIRTH)
asc = planets.get("Ascendant", 0.0)
jd = get_julian_day(BIRTH)
calc = ShadbalaCalculator(planets, asc, jd, BIRTH)

vargas = [1, 2, 3, 7, 9, 12, 30]
planet_names = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

print("Saptavargaja Breakdown:")
for p in planet_names:
    total = 0.0
    row = []
    for v in vargas:
        sign, deg = divisional(planets[p], v)
        score = calc.get_varga_score(p, sign, deg, is_d1=(v==1))
        row.append(f"D{v}:{score}")
        total += score
    print(f"{p}: {total} | {' '.join(row)}")

print("\nAyana & Naisargika:")
for p in planet_names:
    ayana = calc.calculate_ayana_bala(p)
    nais = calc.calculate_naisargika_bala(p)
    print(f"{p}: Ayana={ayana} | Naisargika={nais}")
