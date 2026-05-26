from astronomy.time_utils import to_jd_utc

from astrology.divisional import divisional
from astrology.shadbala import ShadbalaCalculator
from astronomy.ephemeris import get_ascendant, get_planets
from tests.scripts.debug.config import BIRTH

jd, _ = to_jd_utc(BIRTH)
planets = get_planets(BIRTH)
asc = get_ascendant(BIRTH)

shad = ShadbalaCalculator(planets, asc, jd, BIRTH)
p_lon = planets["Sun"]

print(f"Sun Longitude: {p_lon}")
vargas = [1, 2, 3, 7, 9, 12, 30]
total_perm = 0
total_comp = 0

from astrology.constants import PARASHARA_RELATIONSHIPS, SIGN_LORDS


def get_rel_score(p, lord, compound=True):
    if p == lord:
        return 30.0

    if compound:
        rel = shad.get_compound_relationship(p, lord)
    else:
        # Permanent only
        rel = "Neutral"
        if lord in PARASHARA_RELATIONSHIPS[p]["friends"]:
            rel = "Friend"
        elif lord in PARASHARA_RELATIONSHIPS[p]["enemies"]:
            rel = "Enemy"

    scores = {
        "GreatFriend": 22.5,
        "Friend": 15.0,
        "Neutral": 7.5,
        "Enemy": 3.75,
        "GreatEnemy": 1.875,
    }
    return scores.get(rel, 7.5)


for d in vargas:
    sign, deg = divisional(p_lon, d)
    lord = SIGN_LORDS[sign]
    s_perm = get_rel_score("Sun", lord, False)
    s_comp = get_rel_score("Sun", lord, True)
    print(
        f"D{d}: Sign {sign} (Lord {lord}) | Perm Score: {s_perm} | Comp Score: {s_comp}"
    )
    total_perm += s_perm
    total_comp += s_comp

print(f"Total Saptavargaja (Permanent): {total_perm}")
print(f"Total Saptavargaja (Compound): {total_comp}")
