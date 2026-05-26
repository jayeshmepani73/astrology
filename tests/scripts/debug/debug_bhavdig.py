from astrology.bhava_chalit import calculate_bhav_dig_bala, calculate_bhava_midpoints

from astronomy.ephemeris import get_ascendant
from tests.scripts.debug.config import BIRTH

asc = get_ascendant(BIRTH)
print(f"Ascendant: {asc}")
midpoints = calculate_bhava_midpoints(asc)
print(f"Midpoints: {midpoints}")

dig_bala = calculate_bhav_dig_bala(midpoints)
for h, val in dig_bala.items():
    mid = midpoints[h - 1]
    sign_idx = int(mid / 30) + 1
    print(f"House {h}: Mid={mid} (Sign={sign_idx}) | Dig Bala={val}")
