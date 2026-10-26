"""Arishta yogas: further option tests (q14, q25, q27, q28)."""

import os
import sys

sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.dirname(__file__))
import pytest

from astrology.yogas.engine import YogaVerifier
from tests.test_arishta_yogas_options import C109, P4, P, _sb, lon, method, run

F = "_check_arishta_bhanga_kendra_shubha"
br = lambda r: r["branches"] if r else []  # noqa: E731


# --- q28 krura shashtyamsha ---------------------------------------------------
@pytest.mark.parametrize(
    "src,k,exp",
    [
        ("pd_3_5", 39, True),
        ("pd_3_5", 51, True),
        ("pd_3_5", 7, False),
        ("pd_3_5", 55, False),
        ("pd_3_5_etext", 51, False),
        ("pd_3_5_etext", 39, True),
        ("santhanam", 7, True),
        ("santhanam", 39, False),
        ("santhanam", 55, True),
        ("none", 1, False),
    ],
)
def test_krura_sources_odd_sign(src, k, exp):
    v = YogaVerifier(options={"krura_shashtyamsha_source": src})
    assert v._is_krura_shashtyamsha((k - 1) / 2 + 0.1) is exp  # Aries = odd sign


def test_default_source_is_pd_3_5():
    assert YogaVerifier()._cls_opt("krura_shashtyamsha_source") == "pd_3_5"


def test_even_sign_rules_differ():
    lon = 30 + 0.1  # Taurus, raw part 1
    rev = YogaVerifier()  # default reverse_order: nature of odd part 60 (saumya)
    swp = YogaVerifier(options={"shashtyamsha_even_sign_rule": "swap_nature"})
    assert rev._is_krura_shashtyamsha(lon) is False
    assert swp._is_krura_shashtyamsha(lon) is False  # part 1 krura in odd -> saumya
    lon2 = (
        30 + 29.6
    )  # raw part 60: reverse -> odd part 1 (krura); swap -> 60 not krura -> krura
    assert (
        rev._is_krura_shashtyamsha(lon2) is True
        and swp._is_krura_shashtyamsha(lon2) is True
    )
    lon3 = (
        30 + 3.6
    )  # raw part 8: reverse -> 53 (saumya); swap -> 8 krura in odd -> saumya
    lon4 = 30 + 4.1  # raw part 9 -> reverse 52 (krura) vs swap (saumya)
    assert (
        rev._is_krura_shashtyamsha(lon4) is True
        and swp._is_krura_shashtyamsha(lon4) is False
    )
    assert rev._is_krura_shashtyamsha(lon3) is False


# --- BPHS 10.9 modes ----------------------------------------------------------
def test_10_9_modes():
    for mode, exp in (("literal", True), ("pvr", True), ("all_quantified", True)):
        assert (
            "BPHS 10.9"
            in br(method(F, C109, lon(0), options={"arishta_10_9_mode": mode}))
        ) is exp
    o = {"arishta_10_9_nodes": True}
    assert "BPHS 10.9" in br(method(F, C109, lon(0), options=o))
    assert "BPHS 10.9" not in br(
        method(F, C109, lon(0), options=dict(o, arishta_10_9_mode="pvr"))
    )


def test_10_9_needs_a_hemmed_malefic():
    p = dict(C109, Mercury=lon(3), Jupiter=lon(4), Moon=lon(4, 20), Venus=lon(4, 5))
    assert "BPHS 10.9" not in br(method(F, p, lon(0)))


# --- Moon full (JB 16.2) and JB 16.12 ------------------------------------------
def _v(o=None):
    return YogaVerifier(options=o)


def test_moon_full_purnima_default():
    v = _v()
    assert v._moon_full({"planets": {"Sun": 0.0, "Moon": 170.0}})
    assert not v._moon_full({"planets": {"Sun": 0.0, "Moon": 120.0}})
    assert v._moon_full(
        {"planets": {"Sun": 0.0, "Moon": 120.0}, "paksha": "shukla", "tithi": 15}
    )
    assert _v({"moon_full_mode": "shukla_any"})._moon_full(
        {"planets": {"Sun": 0.0, "Moon": 120.0}}
    )


def test_jb_16_2_needs_full_moon():
    # Moon aspected by all six only matters when full; a half Moon no longer qualifies.
    p = dict(P, Sun=lon(0, 0), Moon=lon(3, 0))
    r = br(method(F, p, lon(0), options={"arishta_moon_bhanga": True}))
    assert "JB 16.2a / Saravali 11.3a" not in r


def test_jb_16_12_conjunctive():
    # Pushya pada 2 (98 deg) is Cancer; navamsha of 98 deg = Virgo? use Ashvini 1.0 deg:
    # Aries, navamsha Aries -> vargottama. Sun at 191 -> e = 170 (Purnima).
    p = dict(P, Moon=1.0, Sun=191.0)
    on = br(method(F, p, lon(0), options={"arishta_moon_bhanga": True}))
    assert "JB 16.12" in on
    p2 = dict(p, Sun=300.0)  # not full
    assert "JB 16.12" not in br(
        method(F, p2, lon(0), options={"arishta_moon_bhanga": True})
    )


def test_tripushkara():
    v = _v()
    c = {"planets": {"Moon": 1.0}, "tithi": 7, "weekday": 2}  # pada 1, Bhadra, Tuesday
    assert v._is_tripushkara(c) is True
    assert v._is_tripushkara(dict(c, weekday=1)) is False
    assert v._is_tripushkara(dict(c, tithi=22)) is True  # Krishna saptami
    assert v._is_tripushkara({"planets": {"Moon": 1.0}}) is None
    t = _v({"tripushkara_nakshatra": "tripada_nakshatras"})
    assert t._is_tripushkara(c) is False and t._is_tripushkara(
        dict(c, planets={"Moon": 27.0})
    )


def test_saravali_12_3_moved_to_general():
    p = dict(
        P, Rahu=lon(2), Jupiter=lon(6)
    )  # Rahu 3rd, Jupiter aspects Gemini by 9th? use 7th:
    p["Jupiter"] = lon(8)  # Sagittarius -> 7th aspect on Gemini
    mb = br(method(F, p, lon(0), options={"arishta_moon_bhanga": True}))
    assert "Saravali 12.3" not in mb
    g = br(method(F, p, lon(0), options={"arishta_saravali_12_3": True}))
    assert "Saravali 12.3" in g


def test_jb_16_15():
    p = {
        "Sun": lon(0),
        "Mercury": lon(0, 5),
        "Jupiter": lon(0, 8),
        "Mars": lon(3),
        "Saturn": lon(3, 5),
        "Moon": lon(6),
        "Venus": lon(6, 4),
        "Rahu": lon(9),
        "Ketu": lon(3, 20),
    }
    p["Rahu"] = lon(9)
    p["Ketu"] = lon(3, 20)
    # 10th needs 2 bodies: add none possible beyond 9 -> place Saturn in 10th instead
    p["Saturn"] = lon(9, 5)
    on = br(method(F, p, lon(0), options={"arishta_moon_bhanga": True}))
    assert "JB 16.15" in on


def test_jb_16_6_malefic_sign_lord_aspect():
    p = dict(P, Moon=lon(0, 10), Mars=lon(6))  # Moon in Aries, Mars 7th aspect
    assert "JB 16.6 / Saravali 11.11a" in br(
        method(F, p, lon(0), options={"arishta_moon_bhanga": True})
    )


# --- q14 Pravrajya tables -----------------------------------------------------
def test_pravrajya_tables():
    ps = _sb()
    ps["Jupiter"].pop("war_defeated")
    r = run("hamsa pravrajya yoga", P4, lon(0), planetary_states=ps)
    assert r["order"] == "yati" and r["order_table"] == "bphs_79"
    assert r["orders_by_text"]["bj_15_1"] == "bhikshu"
    assert "Vedantin" in r["orders_by_text"]["pd_27_5"]
    r2 = run(
        "hamsa pravrajya yoga",
        P4,
        lon(0),
        options={"pravrajya_order_table": "bj_15_1"},
        planetary_states=ps,
    )
    assert r2["order"] == "bhikshu" and "label_status" not in r2


def test_pravrajya_combust_strongest_not_initiated():
    ps = _sb()
    ps["Jupiter"].pop("war_defeated")
    ps["Jupiter"]["is_combust"] = True
    assert (
        run("hamsa pravrajya yoga", P4, lon(0), planetary_states=ps) is None
    )  # BJ 15.2 / BPHS 79.4


# --- q27 Maheshwara -----------------------------------------------------------
def test_maheshwara_is_significator():
    v = YogaVerifier()
    ctx = {"planets": {"Sun": 10.0}, "karakas": {"Atmakaraka": "Sun"}}
    assert v.get_maheshwara(ctx) == "Mars"  # 8th from Aries = Scorpio
    assert not hasattr(v, "_check_maheshwara")
    assert v.check_library("maheshwara yoga", ctx) is False


def test_q29_vibhuka_pravrajya_removed():
    import json
    import pathlib

    from astrology.yogas.engine import YogaVerifier

    assert not hasattr(YogaVerifier, "_check_vibhuka_pravrajya")
    db = (
        pathlib.Path(__file__).resolve().parents[1]
        / "astrology/yogas/yogas_merged_comprehensive.json"
    )
    names = (
        [y["name"] for y in json.loads(db.read_text())["yogas"]]
        if isinstance(json.loads(db.read_text()), dict)
        else [y["name"] for y in json.loads(db.read_text())]
    )
    assert "Vibhuka Pravrajya Yoga" not in names
