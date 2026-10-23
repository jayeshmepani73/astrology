"""Classical-rule checks for Shadbala components (BPHS ch.27, Raman GBB)."""

import pytest

from astrology.constants import (
    EXALTATION_SIGNS,
    SIGN_LORDS,
    STHANA_BALA_POINTS,
    STHANA_BALA_POINTS_SRIPATI,
)
from astrology.horoscope.divisional import divisional
from astrology.horoscope.relationships import compound_relation, own_signs_of
from astrology.strengths.shadbala import ShadbalaCalculator
from astrology.utils import get_moolatrikona_status

PLANETS = {
    "Sun": 200.25,
    "Moon": 3.5,
    "Mars": 95.0,
    "Mercury": 185.75,
    "Jupiter": 128.0,
    "Venus": 47.3,
    "Saturn": 301.6,
    "Rahu": 15.0,
    "Ketu": 195.0,
}


def _calc(scheme=None, planets=PLANETS):
    kw = {} if scheme is None else {"saptavargaja_scheme": scheme}
    return ShadbalaCalculator(planets, 10.0, 2451545.0, {}, **kw)


def _reference(planets, scores):
    """Independent scoring: Moolatrikona in Rasi only, relations from Rasi."""
    out = {}
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        total = 0.0
        for v in [1, 2, 3, 7, 9, 12, 30]:
            s = int(divisional(planets[p], v)[0])
            if v == 1 and get_moolatrikona_status(p, planets[p]):
                total += scores["Moolatrikona"]
            elif s == (EXALTATION_SIGNS[p] + 6) % 12:
                total += scores["Debilitated"]
            elif s in own_signs_of(p):
                total += scores["Own"]
            else:
                total += scores[compound_relation(p, SIGN_LORDS[s], planets)]
        out[p] = total
    return out


def test_bphs_points_are_default():
    assert STHANA_BALA_POINTS["GreatFriend"] == 20.0
    assert STHANA_BALA_POINTS["Neutral"] == 10.0
    assert STHANA_BALA_POINTS["Enemy"] == 4.0
    assert STHANA_BALA_POINTS["GreatEnemy"] == 2.0
    assert _calc().saptavargaja_bala() == _calc("BPHS").saptavargaja_bala()
    assert _calc().saptavargaja_bala() == _reference(PLANETS, STHANA_BALA_POINTS)


def test_sripati_scheme_option():
    pts = STHANA_BALA_POINTS_SRIPATI
    assert [
        pts[k]
        for k in [
            "Moolatrikona",
            "Own",
            "GreatFriend",
            "Friend",
            "Neutral",
            "Enemy",
            "GreatEnemy",
        ]
    ] == [45.0, 30.0, 22.5, 15.0, 7.5, 3.75, 1.875]
    assert _calc("Sripati").saptavargaja_bala() == _reference(PLANETS, pts)


def test_unknown_scheme_rejected():
    with pytest.raises(ValueError):
        _calc("Other")


def test_moolatrikona_only_in_rasi():
    # Moon at Aries 3.5 deg: Navamsa is Taurus (Moon's Moolatrikona sign),
    # which must be scored by the Moon-Venus relationship, not as 45.
    assert int(divisional(3.5, 9)[0]) == 1
    rel = compound_relation("Moon", "Venus", PLANETS)
    assert rel != "Moolatrikona"
    got = _calc().saptavargaja_bala()["Moon"]
    assert got == _reference(PLANETS, STHANA_BALA_POINTS)["Moon"]
    assert STHANA_BALA_POINTS[rel] < 45.0
