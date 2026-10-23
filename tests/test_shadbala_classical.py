"""Classical-rule checks for Shadbala components (BPHS ch.27, Raman GBB)."""

from fractions import Fraction

import pytest

from astrology.constants import (
    EXALTATION_SIGNS,
    SIGN_LORDS,
    STHANA_BALA_POINTS,
    STHANA_BALA_POINTS_SRIPATI,
)
from astrology.horoscope.bhava_chalit import (
    calculate_bhava_drishti_bala,
    drishti_kendra,
    drishti_value,
    total_drishti,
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


# ----------------------------- Drik Bala -----------------------------


def test_drishti_kendra_is_directional():
    assert drishti_kendra(10.0, 100.0) == 270
    assert drishti_kendra(100.0, 10.0) == 90


@pytest.mark.parametrize(
    ("dk", "val"),
    [
        (0, 0),
        (30, 0),
        (45, Fraction(15, 2)),
        (60, 15),
        (90, 45),
        (105, Fraction(75, 2)),
        (120, 30),
        (150, 0),
        (165, 30),
        (180, 60),
        (240, 30),
        (299, Fraction(1, 2)),
        (300, 0),
        (330, 0),
    ],
)
def test_drishti_value_curve(dk, val):
    assert drishti_value(Fraction(dk)) == val


def test_special_aspects_flat_bonus():
    # Full special aspects reach 60.
    assert total_drishti("Mars", 90.0, 0.0) == 60
    assert total_drishti("Mars", 210.0, 0.0) == 60
    assert total_drishti("Jupiter", 120.0, 0.0) == 60
    assert total_drishti("Jupiter", 240.0, 0.0) == 60
    assert total_drishti("Saturn", 60.0, 0.0) == 60
    assert total_drishti("Saturn", 270.0, 0.0) == 60
    # Flat across the range, not peaked.
    assert total_drishti("Saturn", 285.0, 0.0) == Fraction(15, 2) + 45
    # 4th (90) is not a special aspect of Saturn; 10th (270) is.
    assert total_drishti("Saturn", 90.0, 0.0) == 45
    assert total_drishti("Saturn", 300.0, 0.0) == 0


DRIK_PLANETS = {
    "Sun": 0.0,
    "Moon": 180.0,
    "Mars": 90.0,
    "Mercury": 40.0,
    "Jupiter": 300.0,
    "Venus": 250.0,
    "Saturn": 150.0,
}


def _drik_reference(method):
    m = DRIK_PLANETS
    ben = {"Jupiter", "Venus", "Moon"}  # Mercury not with Jupiter/Venus
    out = {}
    for t in m:
        net = Fraction(0)
        for a in m:
            if a == t:
                continue
            v = total_drishti(a, m[t], m[a])
            if method == "BPHS" and a in {"Jupiter", "Mercury"}:
                net += v
            else:
                net += v / 4 if a in ben else -v / 4
        out[t] = float(net)
    return out


def test_drik_bala_bphs_default_and_raman_option():
    bphs = ShadbalaCalculator(DRIK_PLANETS, 0.0, 2451545.0, {}).drik_bala()
    raman = ShadbalaCalculator(
        DRIK_PLANETS, 0.0, 2451545.0, {}, drik_bala_method="Raman"
    ).drik_bala()
    assert bphs == _drik_reference("BPHS")
    assert raman == _drik_reference("Raman")
    # Sun at 0: Jupiter (DK 60) 15 full; Saturn (DK 210) -45/4;
    # Venus (DK 110) +35/4; Moon (DK 180) +60/4; Mars (DK 270) -15/4;
    # Mercury (DK 320) 0.
    assert bphs["Sun"] == float(
        Fraction(15) - Fraction(45, 4) + Fraction(35, 4) + 15 - Fraction(15, 4)
    )
    with pytest.raises(ValueError):
        ShadbalaCalculator(DRIK_PLANETS, 0.0, 2451545.0, {}, drik_bala_method="X")


def test_bhava_drishti_uses_directional_kendra():
    mids = [i * 30.0 for i in range(12)]
    got = calculate_bhava_drishti_bala(mids, {"Saturn": 0.0})
    # Saturn: 10th bhava madhya at 270 gets full 60 (quarter, malefic).
    assert got[10] == -15.0
    # 4th bhava madhya at 90: plain curve 45, no special addition.
    assert got[4] == -45 / 4
    assert got[3] == -15.0
