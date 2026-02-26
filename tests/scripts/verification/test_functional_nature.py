import json
from astrology.constants import PLANETS_LIST, ZODIAC_SIGNS
from astrology.yogas.utils import get_functional_nature

results = {}
for i, sign in enumerate(ZODIAC_SIGNS):
    asc_results = {}
    for planet in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        nature = get_functional_nature(planet, i)
        asc_results[planet] = nature
    results[sign] = asc_results

with open('functional_nature_test_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print("Test complete. Results saved.")
