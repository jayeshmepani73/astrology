"""Arishta, Pravrajya and related yogas: constructed-chart tests."""

import os
import sys

sys.path.insert(0, os.getcwd())
from astrology.yogas.engine import YogaVerifier


def lon(sign, deg=10.0):
    return sign * 30 + deg


def run(name, planets, asc, options=None, **kw):
    try:
        v = YogaVerifier(options=options)
    except TypeError:
        v = YogaVerifier()
    v.yogas = [{"name": name}]
    kw.setdefault("yoga_options", {"allow_unsourced_rules": True})  # DB-rule tests
    res = v.verify_chart(planets, asc, **kw)
    return res[0] if res else None


BASE = {
    "Sun": lon(9),
    "Moon": lon(4),
    "Mars": lon(10),
    "Mercury": lon(9, 20),
    "Jupiter": lon(1),
    "Venus": lon(10, 20),
    "Saturn": lon(4, 20),
    "Rahu": lon(2),
    "Ketu": lon(8),
}


def test_mriti_is_3rd_bhava_pd657():
    # Taurus lagna; 3rd = Cancer, lord Moon in 8th (Sagittarius) -> Mriti (PD 6.57)
    p = {
        "Sun": lon(0),
        "Moon": lon(8),
        "Mars": lon(3),
        "Mercury": lon(0, 5),
        "Jupiter": lon(11),
        "Venus": lon(1),
        "Saturn": lon(5),
        "Rahu": lon(4),
        "Ketu": lon(10),
    }
    r = run("mrityu (mṛti) yoga", p, lon(1, 5), options={"pd_bhava_mode": "lord_only"})
    assert r is not None


def test_dur_10th_bhava_dispatch_not_stub():
    # Aries lagna; 10th lord Saturn in 12th (Pisces)
    p = dict(BASE, Saturn=lon(11))
    assert (
        run("dur yoga", p, lon(0, 5), options={"pd_bhava_mode": "lord_only"})
        is not None
    )


def test_kuhu_4th_bhava():
    # Aries lagna; 4th lord Moon in 8th (Scorpio)
    p = dict(BASE, Moon=lon(7))
    assert (
        run("kuhu yoga", p, lon(0, 5), options={"pd_bhava_mode": "lord_only"})
        is not None
    )


def test_nihsva_uses_sign_not_longitude():
    # Aries lagna; 2nd lord Venus in Virgo (6th) -> formed
    p = dict(BASE, Venus=lon(5, 29))
    assert (
        run(
            "nīhśva (nissva) yoga", p, lon(0, 5), options={"pd_bhava_mode": "lord_only"}
        )
        is not None
    )


def test_pd_malefic_clause_literal():
    # Aries lagna; 5th lord Sun in 10th (not dusthana) but Saturn in 5th (Leo) -> literal PD forms Pamara
    p = dict(BASE, Sun=lon(9), Saturn=lon(4, 20))
    assert run("pamara yoga", p, lon(0, 5)) is not None
    assert (
        run("pamara yoga", p, lon(0, 5), options={"pd_bhava_mode": "lord_only"}) is None
    )


def test_daridra_bphs_42_2():
    # Aries lagna; L1 Mars in 12th (Pisces); L12 Jupiter in 1st (Aries); maraka L2 Venus joins Mars
    p = {
        "Sun": lon(4),
        "Moon": lon(3),
        "Mars": lon(11),
        "Mercury": lon(4, 5),
        "Jupiter": lon(0),
        "Venus": lon(11, 20),
        "Saturn": lon(6),
        "Rahu": lon(2),
        "Ketu": lon(8),
    }
    r = run("daridra yoga", p, lon(0, 5))
    assert r is not None and "42.2" in str(r)


def test_daridra_11th_lord_alone_not_bphs():
    # Aries lagna; 11th lord Saturn in 6th only; nothing else -> old code fired, BPHS 42 does not
    p = {
        "Sun": lon(9),
        "Moon": lon(3),
        "Mars": lon(9, 2),
        "Mercury": lon(9, 5),
        "Jupiter": lon(8),
        "Venus": lon(10),
        "Saturn": lon(5),
        "Rahu": lon(2),
        "Ketu": lon(8, 20),
    }
    r = run("daridra yoga", p, lon(0, 5))
    assert r is None or "42" in str(r)


def _sb(**v):
    return {k: {"shadbala": x} for k, x in v.items()}


def test_pravrajya_strongest_only():
    # 4 grahas in Cancer: Moon, Jupiter, Mars, Mercury; Jupiter strongest
    p = {
        "Sun": lon(0),
        "Moon": lon(3, 1),
        "Mars": lon(3, 2),
        "Mercury": lon(3, 3),
        "Jupiter": lon(3, 4),
        "Venus": lon(1),
        "Saturn": lon(6),
        "Rahu": lon(5),
        "Ketu": lon(11),
    }
    ps = _sb(Moon=6.5, Mars=6.0, Mercury=7.5, Jupiter=9.0)
    assert run("hamsa pravrajya yoga", p, lon(0), planetary_states=ps) is not None
    assert run("goluka pravrajya yoga", p, lon(0), planetary_states=ps) is None
    assert run("shakti pravrajya yoga", p, lon(0), planetary_states=ps) is None


def test_pravrajya_nodes_not_counted():
    # Only 3 grahas + Rahu in one sign -> no pravrajya (BPHS 79.2 counts grahas)
    p = {
        "Sun": lon(0),
        "Moon": lon(3, 1),
        "Mars": lon(3, 2),
        "Mercury": lon(1),
        "Jupiter": lon(3, 4),
        "Venus": lon(1, 5),
        "Saturn": lon(6),
        "Rahu": lon(3, 8),
        "Ketu": lon(9, 8),
    }
    ps = _sb(Moon=5.0, Mars=6.0, Jupiter=9.0)
    assert run("hamsa pravrajya yoga", p, lon(0), planetary_states=ps) is None


def test_vibhuka_not_brihat_dhana():
    # Venus+Jupiter conjunct (old dispatch fired) but no 4-planet group -> not formed
    p = dict(BASE, Venus=lon(1, 5), Jupiter=lon(1))
    assert run("vibhuka pravrajya yoga", p, lon(0)) is None


def test_jaimini_ayu_uses_saturn_moon_and_hora_lagna_key():
    # Aries lagna; L1 Mars Aries(mov) & L8 Mars -> mov+mov Long; Saturn Cancer & Moon Libra -> Long;
    # HL Capricorn (mov) with Aries lagna -> Long
    p = {
        "Sun": lon(4),
        "Moon": lon(6),
        "Mars": lon(0, 20),
        "Mercury": lon(4, 5),
        "Jupiter": lon(8),
        "Venus": lon(5),
        "Saturn": lon(3),
        "Rahu": lon(2),
        "Ketu": lon(8, 20),
    }
    assert (
        run("jaimini ayu yoga", p, lon(0, 5), special_lagnas={"Hora Lagna": lon(9)})
        is not None
    )
    # Saturn Taurus, Moon Leo (fixed+fixed Short); HL Leo (mov+fixed Medium); pair1 Long -> no majority -> HL -> Medium
    p2 = dict(p, Saturn=lon(1), Moon=lon(4))
    assert (
        run("jaimini ayu yoga", p2, lon(0, 5), special_lagnas={"Hora Lagna": lon(4)})
        is None
    )


def test_bhadra_no_jupiter_cancellation():
    # Moon-Sun = 45 deg -> karana #8 = Vishti; Jupiter in lagna must NOT cancel (BPHS 85.1-2)
    p = dict(BASE, Sun=lon(0, 0), Moon=lon(1, 15), Jupiter=lon(4))
    assert run("bhadra dosha", p, lon(4, 5)) is not None


def test_gulika_zero_longitude():
    p = dict(BASE)
    allb = dict(p, Gulika=0.0)
    assert run("gulika dosha", p, lon(0, 5), all_bodies=allb) is not None


def test_shashta_varsha_implemented():
    # Taurus lagna, Jupiter in Scorpio? -> 7th; use Aries lagna, Jupiter in Scorpio = 8th
    p = dict(BASE, Jupiter=lon(7))
    assert (
        run(
            "shashta-varsha mrityu yoga",
            p,
            lon(0, 5),
            options={"shashta_mode": "db_garga"},
        )
        is not None
    )
    assert (
        run("shashta-varsha mrityu yoga", p, lon(0, 5)) is not None
    )  # default Garga Hora 1.7
    assert (
        run(
            "shashta-varsha mrityu yoga",
            p,
            lon(0, 5),
            options={"shashta_mode": "saravali_10_8"},
        )
        is None
    )


def test_kaalsarp_implemented():
    p = {
        "Sun": lon(1),
        "Moon": lon(2),
        "Mars": lon(3),
        "Mercury": lon(1, 20),
        "Jupiter": lon(4),
        "Venus": lon(2, 20),
        "Saturn": lon(5),
        "Rahu": lon(0, 15),
        "Ketu": lon(6, 15),
    }
    assert run("kaal sarp yoga", p, lon(0)) is not None


def test_parajata_bj56_default():
    # Sun+Moon+Saturn conjunct in Aries, Jupiter in Taurus (no aspect) -> BJ 5.6
    p = dict(BASE, Sun=lon(0, 1), Moon=lon(0, 5), Saturn=lon(0, 9), Jupiter=lon(1))
    assert run("parajata yoga", p, lon(3)) is not None


def test_muni_ayu_not_lagna_lord_rule():
    # Old rule: L1 & D9-L1 in lagna. New BPHS 43.58 needs Jupiter in lagna -> Jupiter elsewhere => None
    p = dict(BASE, Mars=lon(0, 1), Jupiter=lon(5))
    assert run("muni ayu yoga", p, lon(0, 5)) is None


# ---- branch coverage: arishta-bhanga (BPHS 10) ----
_AB_DEFAULT_ASC = lon(0, 5)


def _ab(p, asc=_AB_DEFAULT_ASC, **o):
    return run("arishta bhanga (kendra-shubha)", p, asc, options=o or None)


def test_ab_10_2_single_benefic_in_kendra():
    # Aries lagna; only Venus in a kendra (Cancer, 4th); Moon in kendra would not count
    p = {
        "Sun": lon(1),
        "Moon": lon(6),
        "Mars": lon(2),
        "Mercury": lon(1, 5),
        "Jupiter": lon(11),
        "Venus": lon(3),
        "Saturn": lon(5),
        "Rahu": lon(2, 20),
        "Ketu": lon(8, 20),
    }
    r = _ab(p)
    assert r and "BPHS 10.2" in str(r)


def test_ab_moon_alone_in_kendra_not_bphs():
    p = {
        "Sun": lon(1),
        "Moon": lon(6),
        "Mars": lon(2),
        "Mercury": lon(1, 5),
        "Jupiter": lon(11),
        "Venus": lon(1, 9),
        "Saturn": lon(5),
        "Rahu": lon(2, 20),
        "Ketu": lon(8, 20),
    }
    assert _ab(p) is None
    assert _ab(p, arishta_bhanga_mode="db_garga") is not None


def test_ab_10_4_strong_lagna_lord_in_kendra():
    # Aries lagna, Mars in Capricorn (exalted, 10th); no Me/Ju/Ve in kendra; Jupiter not aspecting Mars
    p = {
        "Sun": lon(1),
        "Moon": lon(2),
        "Mars": lon(9),
        "Mercury": lon(1, 5),
        "Jupiter": lon(4),
        "Venus": lon(1, 9),
        "Saturn": lon(5),
        "Rahu": lon(2, 20),
        "Ketu": lon(8, 20),
    }
    # BPHS 27.32-33: Mars strong at >= 300 virupas (5 rupas)
    r = run(
        "arishta bhanga (kendra-shubha)",
        p,
        lon(0, 5),
        options={"arishta_bhanga_10_5": False},
        planetary_states={"Mars": {"shadbala": 5.0}},
    )
    assert r and "BPHS 10.4" in str(r) and "10.2" not in str(r)
    r = run(
        "arishta bhanga (kendra-shubha)",
        p,
        lon(0, 5),
        options={"arishta_bhanga_10_5": False},
        planetary_states={"Mars": {"shadbala": 4.9}},
    )
    assert r is None
    r = _ab(p, strength_mode="dignity", arishta_bhanga_10_5=False)
    assert r and "BPHS 10.4" in str(r)


def test_ab_10_7_jupiter_aspects_mars():
    # Jupiter Pisces aspects Cancer (5th from Pisces) where Mars sits; nothing else
    p = {
        "Sun": lon(1),
        "Moon": lon(2),
        "Mars": lon(3),
        "Mercury": lon(1, 5),
        "Jupiter": lon(11),
        "Venus": lon(1, 9),
        "Saturn": lon(5),
        "Rahu": lon(2, 20),
        "Ketu": lon(8, 20),
    }
    r = _ab(p)
    assert r and "BPHS 10.7" in str(r)


# ---- branch coverage: pravrajya qualifiers ----
P4 = {
    "Sun": lon(0),
    "Moon": lon(2, 1),
    "Mars": lon(2, 2),
    "Mercury": lon(2, 3),
    "Jupiter": lon(2, 4),
    "Venus": lon(1),
    "Saturn": lon(6),
    "Rahu": lon(5),
    "Ketu": lon(11),
}


def test_pravrajya_combust_strongest_not_initiated():
    ps = _sb(Moon=6.5, Mars=6.0, Mercury=7.5, Jupiter=9.0)
    ps["Jupiter"]["is_combust"] = True
    assert run("hamsa pravrajya yoga", P4, lon(0), planetary_states=ps) is None


def test_pravrajya_war_defeated():
    ps = _sb(Moon=6.5, Mars=6.0, Mercury=7.5, Jupiter=9.0)
    ps["Jupiter"]["war_defeated"] = True
    assert run("hamsa pravrajya yoga", P4, lon(0), planetary_states=ps) is None


def test_pravrajya_no_shadbala_undecidable():
    assert run("hamsa pravrajya yoga", P4, lon(0)) is None


def test_pravrajya_jp_kendra_trikona_option():
    ps = _sb(Moon=6.5, Mars=6.0, Mercury=7.5, Jupiter=9.0)
    # group in Gemini = 3rd from Aries: BPHS forms, JP 15.15 option blocks
    assert run("hamsa pravrajya yoga", P4, lon(0), planetary_states=ps) is not None
    assert (
        run(
            "hamsa pravrajya yoga",
            P4,
            lon(0),
            options={"pravrajya_kendra_trikona": True},
            planetary_states=ps,
        )
        is None
    )


# ---- muni ayu positive (constructed vargas) ----
def test_muni_ayu_exact_counts():
    p = dict(
        BASE, Jupiter=lon(3, 5), Mars=lon(9, 5), Saturn=lon(6, 5)
    )  # Aries? use Cancer lagna, Jupiter exalted in lagna
    own = {
        "Jupiter": [lon(3), lon(8), lon(11), lon(3), lon(1)],
        "Mars": [lon(9), lon(0), lon(7), lon(9), lon(0), lon(7)],
        "Saturn": [lon(6), lon(9), lon(10), lon(6), lon(9), lon(10), lon(6)],
    }
    bad = {"Jupiter": lon(5), "Mars": lon(2), "Saturn": lon(0, 25)}
    vs = ["D2", "D3", "D7", "D9", "D10", "D12", "D16", "D30", "D60"]
    charts = {v: {} for v in vs}
    for pl, goods in own.items():
        n_d1 = 1  # all three dignified in D1 (Ju exalted Cancer, Ma exalted Cap, Sa exalted Libra)
        need = len(goods) - n_d1
        for i, v in enumerate(vs):
            charts[v][pl] = goods[i] if i < need else bad[pl]
    r = run("muni ayu yoga", p, lon(3, 1), external_charts=charts)
    assert r is not None


def test_pravrajya_order_table_bphs_79_2_3():
    """BPHS 79.2-3: strongest Venus -> chakradhara (BJ 15.1 caraka); strongest
    Saturn -> nirgranthika (BJ 15.1 nirgrantha)."""
    v = YogaVerifier()
    assert v._PRAVRAJYA_ORDER["Venus"] == "chakradhara"
    assert v._PRAVRAJYA_ORDER["Saturn"] == "nirgranthika"
    by_text_ve = v._pravrajya_orders_by_text("Venus")
    by_text_sa = v._pravrajya_orders_by_text("Saturn")
    assert by_text_ve["bphs_79"] == "chakradhara" and by_text_ve["bj_15_1"] == "charaka"
    assert (
        by_text_sa["bphs_79"] == "nirgranthika"
        and by_text_sa["bj_15_1"] == "nirgrantha"
    )


def _pravrajya_ctx(strongest):
    # four planets in Aries, each above its BPHS 27.32-33 minimum; `strongest` highest
    pl = {
        "Sun": 100.0,
        "Moon": 200.0,
        "Mars": 10.0,
        "Mercury": 12.0,
        "Jupiter": 300.0,
        "Venus": 14.0,
        "Saturn": 16.0,
    }
    sb = {
        "Mars": 400.0,
        "Mercury": 450.0,
        "Venus": 400.0,
        "Saturn": 400.0,
        "Sun": 400.0,
        "Moon": 400.0,
        "Jupiter": 400.0,
    }
    sb[strongest] = 600.0
    return {
        "planets": pl,
        "asc_sign": 0,
        "planetary_states": {},
        "yoga_options": {"shadbala_virupas": sb},
        "all_bodies": pl,
    }


def test_pravrajya_strongest_venus_and_saturn_orders():
    v = YogaVerifier()
    r = v._pravrajya(_pravrajya_ctx("Venus"), "Venus")
    assert r and r["order"] == v._pravrajya_order("Venus")
    assert r["orders_by_text"]["bphs_79"] == "chakradhara"
    assert r["orders_by_text"]["bj_15_1"] == "charaka"
    r = v._pravrajya(_pravrajya_ctx("Saturn"), "Saturn")
    assert r and r["orders_by_text"]["bphs_79"] == "nirgranthika"
    assert r["orders_by_text"]["bj_15_1"] == "nirgrantha"
    assert not v._pravrajya(_pravrajya_ctx("Saturn"), "Venus")
