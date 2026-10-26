"""Defaults: Amala reference/occupants, Neechabhanga PD 7.27 lagna_or_moon,
Shashta-varsha Garga 1.7, Pitra dosha JP putra ch. v.34."""

from astrology.doshas import check_pitra_dosha
from astrology.yogas.engine import YogaVerifier
from tests.test_batch_a import AQ, AR, CN, CP, GE, LE, LI, PI, SC, SG, TA, VI, ctx, lib


def test_amala_reference_options():
    # Moon in AR, Jupiter in CP = 10th from Moon; Lagna LE (10th = TA empty)
    c = ctx(LE, Moon=AR, Jupiter=CP, Sun=VI, Mercury=VI)
    assert lib("amala", c)
    c["yoga_options"] = {"amala_reference": "lagna"}
    assert not lib("amala", c)
    c["yoga_options"] = {"amala_reference": "moon"}
    assert lib("amala", c)


def test_amala_nodes_break_by_default_seven_grahas_option():
    c = ctx(AR, Jupiter=CP, Rahu=CP, Ketu=CN, Moon=GE, Sun=PI, Mercury=PI)
    assert not lib("amala", c)
    c["yoga_options"] = {"amala_occupants": "seven_grahas"}
    assert lib("amala", c)


def test_neechabhanga_pd727_default_lagna_or_moon():
    import inspect

    sig = inspect.signature(YogaVerifier._neechabhanga_rules)
    assert sig.parameters["pd727_reference"].default == "lagna_or_moon"


def test_shashta_default_garga():
    assert YogaVerifier._ARISHTA_DEFAULT_OPTIONS["shashta_mode"] == "garga_1_7"
    assert tuple(YogaVerifier._ARISHTA_DEFAULT_OPTIONS["shashta_garga_houses"]) == (
        2,
        6,
        8,
    )


def _deg(s, d=10.0):
    return s * 30 + d


def test_pitra_jp_default():
    # Aries Lagna: 5th = Leo, lord Sun; Sun with Saturn in GE; Mars in 9th (SG); Mandi in 5th
    pl = {
        "Sun": _deg(GE),
        "Saturn": _deg(GE, 15),
        "Mars": _deg(SG),
        "Moon": _deg(TA),
        "Rahu": _deg(VI),
        "Ketu": _deg(PI),
        "Venus": _deg(TA),
        "Jupiter": _deg(CN),
        "Mercury": _deg(TA),
    }
    assert check_pitra_dosha(pl, 0.0, mandi=_deg(LE))["Has_Dosha"]
    assert not check_pitra_dosha(pl, 0.0, mandi=_deg(GE))["Has_Dosha"]
    r = check_pitra_dosha(pl, 0.0)
    assert not r["Has_Dosha"] and "Mandi" in r["Description"]


def test_pitra_db_is_unsourced():
    pl = {"Sun": 10.0, "Moon": 50.0, "Rahu": 10.0, "Ketu": 190.0}
    assert not check_pitra_dosha(pl, 0.0, options={"pitra_dosha_mode": "db"})[
        "Has_Dosha"
    ]
    assert check_pitra_dosha(
        pl, 0.0, options={"pitra_dosha_mode": "db", "allow_unsourced_rules": True}
    )["Has_Dosha"]
