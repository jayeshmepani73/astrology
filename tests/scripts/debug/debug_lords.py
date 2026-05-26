from astrology.bhava_chalit import get_house_lords

from astronomy.ephemeris import get_ascendant
from tests.scripts.debug.config import BIRTH

asc = get_ascendant(BIRTH)
print(f"Ascendant: {asc}")
lords = get_house_lords(asc)
for i, lord in enumerate(lords):
    print(f"House {i + 1}: Lord={lord}")
