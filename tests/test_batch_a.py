"""Constructed-chart tests for the Pancha Mahapurusha and Chandra/Surya yogas.
Signs 0-based (0=Aries). Longitude = sign*30 + deg (deg default 15.0).
Run from repo root: PYTHONPATH=. pytest tests/test_batch_a.py
"""

import pytest

from astrology.yogas.engine import YogaVerifier

V = YogaVerifier()
AR, TA, GE, CN, LE, VI, LI, SC, SG, CP, AQ, PI = range(12)


def ctx(asc, opts=None, states=None, d9=None, **pl):
    planets = {}
    for k, v in pl.items():
        s, d = v if isinstance(v, tuple) else (v, 15.0)
        planets[k] = s * 30 + d
    return {
        "planets": planets,
        "asc_sign": asc,
        "asc_lon": asc * 30 + 1.0,
        "charts": {"D9": d9 or {}},
        "planetary_states": states or {},
        "yoga_options": opts or {},
    }


def lib(name, c):
    return bool(V.check_library(name, c))


# ---- systemic: 0.0 deg Aries must not read as "missing" -------------------
def test_moon_at_zero_aries_is_present_for_kemadruma():
    # Moon 0.0 Aries, Mars in Taurus (2nd from Moon) -> Sunapha, never Kemadruma
    c = ctx(CN, Moon=(AR, 0.0), Mars=TA)
    assert lib("sunapha yoga", c)
    assert not lib("kemadruma yoga", c)


def test_adhi_moon_zero_aries():
    c = ctx(CN, Moon=(AR, 0.0), Jupiter=LI)  # 7th from Moon
    assert lib("adhi yoga", c)


# ---- Amala ----------------------------------------------------------------
def test_amala_two_benefics_only_in_10th():
    c = ctx(AR, Jupiter=CP, Venus=CP, Moon=LE, Sun=GE)  # 10th from Lagna = CP
    assert lib("amala", c)


def test_amala_benefic_plus_malefic_fails():
    c = ctx(AR, Jupiter=CP, Saturn=CP, Moon=GE, Sun=GE)  # 10th from Moon=PI empty
    assert not lib("amala", c)


# ---- Asubha ---------------------------------------------------------------
def test_asubha_malefic_in_lagna_alone():
    assert lib("asubha yoga", ctx(AR, Saturn=AR, Jupiter=CN))


def test_asubha_malefics_2_and_12():
    assert lib("asubha yoga", ctx(AR, Mars=TA, Saturn=PI))


def test_asubha_only_2nd_fails():
    assert not lib("asubha yoga", ctx(AR, Mars=TA, Jupiter=CN))


# ---- Pancha Mahapurusha ---------------------------------------------------
def test_hamsa_basic_and_combust():
    assert lib("hamsa yoga", ctx(AR, Jupiter=CN, Sun=LE))
    # BPHS 75.1 / PD 6.1 state no combustion gate: formed by default
    assert lib("hamsa yoga", ctx(AR, Jupiter=(CN, 15.0), Sun=(CN, 20.0)))
    assert not lib(
        "hamsa yoga",
        ctx(AR, {"mahapurusha_combust_gate": True}, Jupiter=(CN, 15.0), Sun=(CN, 20.0)),
    )


def test_malavya_retro_orb():
    # Venus 9 deg from Sun: combust direct (orb 10), not combust retro (orb 8)
    G = {"mahapurusha_combust_gate": True}
    c = ctx(LI, G, Venus=(LI, 10.0), Sun=(LI, 19.0))
    assert not lib("malavya yoga", c)
    c = ctx(
        LI,
        G,
        states={"Venus": {"is_retrograde": True}},
        Venus=(LI, 10.0),
        Sun=(LI, 19.0),
    )
    assert lib("malavya yoga", c)


def test_planetary_states_override():
    c = ctx(
        AR,
        {"mahapurusha_combust_gate": True},
        states={"Mars": {"is_combust": True}},
        Mars=CP,
        Sun=PI,
    )
    assert not lib("ruchaka yoga", c)
    assert lib("ruchaka yoga", ctx(AR, Mars=CP, Sun=PI))


def test_sasa_from_moon_option():
    c = ctx(
        AR, Saturn=LI if False else AQ, Moon=SC
    )  # AQ = 11th from Lagna, 4th from Moon
    assert not lib("sasa yoga", c)
    c["yoga_options"] = {"mahapurusha_from_moon": True}
    assert lib("sasa yoga", c)


def test_bhadra():
    assert lib("bhadra yoga", ctx(GE, Mercury=VI, Sun=LE))


# ---- Budhaditya / Chandra Mangala -----------------------------------------
def test_budhaditya_separation_option():
    c = ctx(AR, Sun=(LE, 10.0), Mercury=(LE, 15.0))
    assert lib("budhaditya", c)
    c["yoga_options"] = {"budhaditya_min_separation": 10.0}
    assert not lib("budhaditya", c)


def test_chandra_mangala_aspect_option():
    c = ctx(AR, Moon=AR, Mars=LI)
    assert not lib("chandra mangala yoga", c)
    c["yoga_options"] = {"chandra_mangala_mutual_aspect": True}
    assert lib("chandra mangala yoga", c)


# ---- Gaja-Kesari ----------------------------------------------------------
def test_gk_kendra_from_lagna_only_with_benefic_aspect():
    # Jupiter in Cancer (4th from Aries Lagna), Moon in Taurus (3rd from Moon -> not kendra)
    # Venus in Capricorn aspects Jupiter (7th).
    assert lib("gaja-kesari", ctx(AR, Jupiter=CN, Moon=TA, Venus=CP, Sun=SC))


def test_gk_needs_benefic_link():
    assert not lib(
        "gaja-kesari", ctx(AR, Jupiter=CN, Moon=AR, Sun=SC, Venus=SC, Mercury=SG)
    )


def test_gk_moon_aspect_counts():
    assert lib("gaja-kesari", ctx(AR, Jupiter=CN, Moon=CP, Sun=SC))


def test_gk_enemy_sign():
    # Jupiter in Gemini (Mercury's sign): inimical -> no GK; PD mode -> Kesari
    c = ctx(VI, Jupiter=GE, Moon=SG, Sun=AR)
    assert not lib("gaja-kesari", c)
    c["yoga_options"] = {"gaja_kesari_mode": "phaladeepika"}
    assert lib("gaja-kesari", c)


def test_gk_combust():
    assert not lib("gaja-kesari", ctx(AR, Jupiter=(CN, 15.0), Sun=(CN, 18.0), Moon=CP))


# ---- Hara -----------------------------------------------------------------
def test_hara_bphs():
    # Aries Lagna: 7th lord Venus in Aries; 4th=CN Jupiter, 8th=SC Moon, 9th=SG Mercury
    c = ctx(AR, Venus=AR, Jupiter=CN, Moon=SC, Mercury=SG, Sun=CP)
    assert lib("hara yoga", c)
    c2 = ctx(AR, Venus=AR, Jupiter=CN, Moon=SC, Sun=SG, Mercury=CP)
    assert not lib("hara yoga", c2)


# ---- Kalanidhi ------------------------------------------------------------
def test_kalanidhi_sign_branch_default_and_strict():
    # BPHS 36.31 "kshetre tayor va": Jupiter in Taurus (2nd, Venus sign) forms
    c = ctx(AR, Jupiter=TA, Mercury=GE, Venus=GE, Sun=GE)
    assert lib("kalanidhi yoga", c)
    c["yoga_options"] = {"kalanidhi_link": "strict"}
    assert not lib("kalanidhi yoga", c)
    c["yoga_options"] = {"kalanidhi_sign_branch": False}
    assert not lib("kalanidhi yoga", c)


def test_kalanidhi_aspect_and_conj():
    # Jupiter in Leo (5th); Venus conjunct; Mercury in Aquarius aspects (7th)
    assert lib("kalanidhi yoga", ctx(AR, Jupiter=LE, Venus=LE, Mercury=AQ, Sun=AQ))


# ---- Kalpadruma -----------------------------------------------------------
def test_kalpadruma_own_sign_needs_option():
    # Aries Lagna; Mars (A) in Scorpio 8th (own, not kendra/kona) -> B=Mars, C=Mars
    d9 = {"Mars": AR * 30 + 5.0}  # D=Mars
    c = ctx(AR, d9=d9, Mars=SC)
    assert not lib("kalpadruma yoga", c)
    c["yoga_options"] = {"kalpadruma_accept_own": True}
    assert lib("kalpadruma yoga", c)


def test_kalpadruma_exalted_outside_kendra():
    # Taurus Lagna; Venus (A) in Pisces 11th exalted; B=Jupiter in Cancer 3rd exalted;
    # C=Moon in Taurus 1st; D9 of Moon in Leo -> D=Sun in Leo 4th
    d9 = {"Moon": LE * 30 + 5.0}
    assert lib("kalpadruma yoga", ctx(TA, d9=d9, Venus=PI, Jupiter=CN, Moon=TA, Sun=LE))


# ---- Kemadruma ------------------------------------------------------------
def test_kemadruma_bphs_formed():
    # Moon in Aries, Lagna Aries? -> use Lagna Taurus. Planets in 3,5,6,9,11-from-Lagna-free spots
    # Lagna TA; kendras TA,LE,SC,AQ. Moon AR (12th), others must avoid TA/PI (2/12 from Moon), AR, kendras.
    c = ctx(
        TA,
        dict(_KOFF),
        Moon=AR,
        Sun=TA,
        Mars=GE,
        Mercury=CN,
        Jupiter=VI,
        Venus=LI,
        Saturn=CP,
    )
    assert lib("kemadruma yoga", c)


def test_kemadruma_conjunct_moon_cancels():
    c = ctx(TA, Moon=AR, Sun=TA, Mars=AR, Mercury=CN, Jupiter=VI, Venus=LI, Saturn=CP)
    assert not lib("kemadruma yoga", c)


def test_kemadruma_sun_in_kendra_does_not_cancel():
    c = ctx(
        TA,
        dict(_KOFF),
        Moon=AR,
        Sun=LE,
        Mars=GE,
        Mercury=CN,
        Jupiter=VI,
        Venus=LI,
        Saturn=CP,
    )
    assert lib("kemadruma yoga", c)


def test_kemadruma_options():
    # Venus in LI = 7th from Moon: cancels only under PD option
    c = ctx(TA, Moon=AR, Sun=TA, Mars=GE, Mercury=CN, Jupiter=VI, Venus=LI, Saturn=CP)
    c["yoga_options"] = {"kema_kendra_from_moon_cancels": True}
    assert not lib("kemadruma yoga", c)
    c2 = ctx(
        CN,
        {"kema_moon_in_kendra_cancels": False, "kema_jp_bhanga": False},
        Moon=AR,
        Sun=TA,
        Mars=GE,
        Mercury=LE,
        Jupiter=VI,
        Venus=SG,
        Saturn=AQ,
    )
    assert lib("kemadruma yoga", c2)  # Moon 10th from CN Lagna; Arsha: no cancel
    c2["yoga_options"] = {"kema_moon_in_kendra_cancels": True}
    assert not lib("kemadruma yoga", c2)


# ---- Lagnadhi -------------------------------------------------------------
def test_lagnadhi_6th_only_fails_and_aspect_breaks():
    assert not lib("lagnadhi yoga", ctx(AR, Jupiter=VI, Sun=LE))
    assert lib("lagnadhi yoga", ctx(AR, Jupiter=LI, Sun=LE))
    # Mars in Cancer aspects Libra (4th) -> broken
    assert not lib("lagnadhi yoga", ctx(AR, Jupiter=LI, Mars=CN, Sun=LE))


# ---- Shakata --------------------------------------------------------------
def test_shakata_and_cancellation():
    assert lib(
        "shakata yoga", ctx(AR, Jupiter=AR, Moon=VI)
    )  # 6th from Jup, 6th from Lagna
    assert not lib(
        "shakata yoga", ctx(SG, Jupiter=AR, Moon=VI)
    )  # Moon 10th from SG Lagna


# ---- Vasumati -------------------------------------------------------------
def test_vasumati_from_moon():
    # Moon Leo; Mer LI (3rd), Jup CP (6th), Ven TA (10th) from Moon; Lagna AR -> 7,10,2
    assert lib("vasumati yoga", ctx(AR, Moon=LE, Mercury=LI, Jupiter=CP, Venus=TA))


def test_vasumati_count_option():
    c = ctx(AR, Moon=CN, Mercury=GE, Jupiter=CN, Venus=AQ)  # only Ven 11th from Lagna
    assert not lib("vasumati yoga", c)
    c["yoga_options"] = {"vasumati_min_benefics": 1}
    assert lib("vasumati yoga", c)


# ---- Subhakartari ---------------------------------------------------------
def test_subhakartari_mixed():
    c = ctx(AR, Jupiter=TA, Saturn=TA, Venus=PI)
    assert lib("subhakartari yoga", c)
    c["yoga_options"] = {"subhakartari_pure": True}
    assert not lib("subhakartari yoga", c)


# ---- Vesi/Vasi/Ubhayachari & lunar adjacency (regression) -----------------
def test_solar_lunar_adjacency():
    c = ctx(AR, Sun=LE, Mars=VI, Saturn=CN, Moon=VI)
    assert lib("vesi yoga", c) and lib("vasi", c) and lib("ubhayachari", c)
    c = ctx(AR, Sun=LE, Moon=VI, Rahu=CN)
    assert not lib("vesi yoga", c) and not lib("vasi", c)
    c = ctx(AR, Moon=LE, Venus=VI, Saturn=CN, Sun=VI)
    assert lib("sunapha yoga", c) and lib("anapha yoga", c) and lib("durudhara", c)


# ---- dead method fix ------------------------------------------------------


# ======================= passes 1-3: alternate branches =====================
def _o(**kw):
    return kw


# Kemadruma without the default cancellations (PD 6.5 / BJ 13.3, JP 7.80)
_KOFF = {
    "kema_kendra_from_moon_cancels": False,
    "kema_moon_in_kendra_cancels": False,
    "kema_jp_bhanga": False,
}


# ---- engine-wide 0.0 deg ---------------------------------------------------
def test_no_truthiness_tests_on_planet_longitudes_engine_wide():
    import ast
    import pathlib

    bad = []
    for f in pathlib.Path("astrology").rglob("*.py"):
        tree = ast.parse(f.read_text())
        for fn in ast.walk(tree):
            if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            vs = set()
            for n in ast.walk(fn):
                if (
                    isinstance(n, ast.Assign)
                    and isinstance(n.value, ast.Call)
                    and isinstance(n.value.func, ast.Attribute)
                    and n.value.func.attr == "get"
                    and any(
                        k in ast.unparse(n.value.func.value)
                        for k in (
                            "planets",
                            "all_bodies",
                            "lons",
                            "positions",
                            "bodies",
                        )
                    )
                ):
                    vs |= {t.id for t in n.targets if isinstance(t, ast.Name)}

            def tr(e, vs=vs):
                if isinstance(e, ast.Name):
                    return e.id in vs
                if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.Not):
                    return tr(e.operand)
                if isinstance(e, ast.BoolOp):
                    return any(tr(v) for v in e.values)
                return False

            for n in ast.walk(fn):
                if isinstance(n, (ast.If, ast.While, ast.IfExp)) and tr(n.test):
                    bad.append(f"{f}:{n.lineno}")
    assert bad == []


def test_gulika_at_zero_aries_in_lagna():
    c = ctx(AR, Sun=LE)
    c["all_bodies"] = {"Gulika": 0.0}
    assert V._check_gulika_dosha(c)


# ---- Lagnadhi: JP 7.114 ------------------------------------------------------
def test_lagnadhi_jp_6th_house_counts():
    c = ctx(AR, Jupiter=VI)
    assert not lib("lagnadhi yoga", c)
    c["yoga_options"] = _o(lagnadhi_mode="jp")
    assert lib("lagnadhi yoga", c)


def test_lagnadhi_jp_malefic_in_4th_denies():
    c = ctx(AR, _o(lagnadhi_mode="jp"), Jupiter=VI, Mars=CN)
    assert not lib("lagnadhi yoga", c)


# ---- Adhi: Hora Sara 19.1 / Uttara Kalamrita ---------------------------------
def test_adhi_reference_lagna_and_either():
    c = ctx(AR, Moon=LE, Jupiter=LI)
    assert not lib("adhi yoga", c)
    c["yoga_options"] = _o(adhi_reference="lagna")
    assert lib("adhi yoga", c)
    c["yoga_options"] = _o(adhi_reference="either")
    assert lib("adhi yoga", c)


def test_adhi_no_malefics_and_min_benefics():
    c = ctx(AR, Moon=AR, Jupiter=LI, Saturn=SC)
    assert lib("adhi yoga", c)
    c["yoga_options"] = _o(adhi_no_malefics=True)
    assert not lib("adhi yoga", c)
    c["yoga_options"] = _o(adhi_min_benefics=2)
    assert not lib("adhi yoga", c)


# ---- Kemadruma alternates ------------------------------------------------------
def test_kema_saravali_aspect_and_hora_sara_kendra_from_moon():
    c = ctx(
        AR, dict(_KOFF), Moon=TA, Mars=VI, Jupiter=SC
    )  # Jupiter 7th from Moon, 8th from Lagna
    assert lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_aspect_on_moon_cancels=True)
    assert not lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_kendra_from_moon_cancels=True)
    assert not lib("kemadruma yoga", c)


def test_kema_moon_in_kendra_bj_and_jp80():
    c = ctx(AR, dict(_KOFF), Moon=CN, Jupiter=SC)  # Jupiter aspects Cancer by its 9th
    assert lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_moon_in_kendra_cancels=True)
    assert not lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_jp_bhanga=True)
    assert not lib("kemadruma yoga", c)


def test_kema_jp80_needs_jupiter_aspect():
    c = ctx(AR, dict(_KOFF, kema_jp_bhanga=True), Moon=CN, Mars=SC)
    assert lib("kemadruma yoga", c)


def test_kema_manasagari_aspected_by_all():
    c = ctx(
        TA, dict(_KOFF), Moon=AR, Mars=LI, Mercury=LI, Jupiter=LI, Venus=LI, Saturn=LI
    )
    assert lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_aspected_by_all_cancels=True)
    assert not lib("kemadruma yoga", c)


def test_kema_jp71_formation():
    c = ctx(AR, Moon=AR, Mars=TA)
    assert not lib("kemadruma yoga", c)
    c["yoga_options"] = _o(kema_jp71_formation=True)
    assert lib("kemadruma yoga", c)
    c = ctx(AR, _o(kema_jp71_formation=True), Moon=AR, Mars=TA, Jupiter=LE)
    assert not lib("kemadruma yoga", c)


def test_kema_jaimini_mode():
    c = ctx(AR, _o(kema_mode="jaimini"), Moon=GE, Saturn=TA, Mars=SC)
    c["arudhas"] = {"AL": LE * 30 + 5.0}
    assert lib("kemadruma yoga", c)
    c = ctx(AR, _o(kema_mode="jaimini"), Moon=GE, Saturn=TA)
    c["arudhas"] = {"AL": LE * 30 + 5.0}
    assert not lib("kemadruma yoga", c)


# ---- Amala: JP 7.118 -------------------------------------------------------------
def test_amala_non_exclusive_jp():
    c = ctx(AR, Jupiter=CP, Saturn=CP)
    assert not lib("amala", c)
    c["yoga_options"] = _o(amala_exclusive=False)
    assert lib("amala", c)


# ---- Asubha: JP 7.125 -------------------------------------------------------------
def test_asubha_jp_lagna_only():
    c = ctx(AR, Saturn=PI, Mars=TA)
    assert lib("asubha yoga", c)
    c["yoga_options"] = _o(asubha_mode="jp")
    assert not lib("asubha yoga", c)
    c = ctx(AR, _o(asubha_mode="jp"), Saturn=AR)
    assert lib("asubha yoga", c)


# ---- Gaja-Kesari: JP 7.116 ---------------------------------------------------------
def test_gk_jp_branch_a_and_combust():
    c = ctx(AR, Moon=AR, Jupiter=CN)
    assert not lib("gaja-kesari", c)
    c["yoga_options"] = _o(gaja_kesari_mode="jp")
    assert lib("gaja-kesari", c)
    c = ctx(AR, _o(gaja_kesari_mode="jp"), Moon=AR, Jupiter=CN, Sun=CN)
    assert not lib("gaja-kesari", c)


def test_gk_jp_branch_b_trio_aspect():
    c = ctx(AR, _o(gaja_kesari_mode="jp"), Moon=AR, Jupiter=LE, Venus=LI, Mercury=LI)
    assert lib("gaja-kesari", c)
    c = ctx(AR, _o(gaja_kesari_mode="jp"), Moon=AR, Jupiter=LE, Venus=LI)
    assert not lib("gaja-kesari", c)
    c["yoga_options"] = _o(gaja_kesari_mode="phaladeepika")
    assert not lib("gaja-kesari", c)


# ---- Kalanidhi: JP 7.158 ------------------------------------------------------------
def test_kalanidhi_jp_sign_of_venus():
    c = ctx(AR, Jupiter=TA)
    c["yoga_options"] = _o(kalanidhi_link="strict")
    assert not lib("kalanidhi yoga", c)
    c["yoga_options"] = _o(kalanidhi_link="jp")
    assert lib("kalanidhi yoga", c)


# ---- Mahapurusha: Manasagari 4.7.4, Brihat Samhita 69.6 --------------------------------
def test_ruchaka_luminary_conjunction_option():
    c = ctx(AR, Mars=CP, Moon=CP)
    assert lib("ruchaka yoga", c)
    c["yoga_options"] = _o(mahapurusha_luminary_conjunction_denies=True)
    assert not lib("ruchaka yoga", c)


def test_ruchaka_malefic_aspect_option():
    c = ctx(AR, Mars=CP, Saturn=CN)
    assert lib("ruchaka yoga", c)
    c["yoga_options"] = _o(mahapurusha_malefic_aspect_denies=True)
    assert not lib("ruchaka yoga", c)


# ---- conjunction orb: Uttara Kalamrita 4.32 -------------------------------------------
def test_yuti_orb_budhaditya_and_chandra_mangala():
    c = ctx(AR, Sun=(AR, 1.0), Mercury=(AR, 20.0))
    assert lib("budhaditya", c)
    c["yoga_options"] = _o(yuti_max_orb=12.0)
    assert not lib("budhaditya", c)
    c = ctx(AR, Moon=(AR, 0.0), Mars=(AR, 13.0))
    assert lib("chandra mangala yoga", c)
    c["yoga_options"] = _o(yuti_max_orb=12.0)
    assert not lib("chandra mangala yoga", c)
    c["planets"]["Mars"] = 11.5
    assert lib("chandra mangala yoga", c)


# ---- alternate-reading options + Moon nature hook ----------------------


def test_moon_nature_paksha_default():
    # elongation 100 -> Shukla benefic; 200 -> Krishna malefic
    assert V._moon_is_benefic(ctx(AR, Sun=(AR, 0.0), Moon=(CN, 10.0)))
    assert not V._moon_is_benefic(ctx(AR, Sun=(AR, 0.0), Moon=(LI, 20.0)))
    # exactly 0.0 deg elongation = Shukla start, 180.0 = Krishna
    assert V._moon_is_benefic(ctx(AR, Sun=(AR, 0.0), Moon=(AR, 0.0)))
    assert not V._moon_is_benefic(ctx(AR, Sun=(AR, 0.0), Moon=(LI, 0.0)))


def test_moon_nature_ashtami_and_edges():
    o = {"moon_nature_mode": "ashtami"}
    assert not V._moon_is_benefic(ctx(AR, o, Sun=(AR, 0.0), Moon=(GE, 0.0)))  # 60
    assert V._moon_is_benefic(ctx(AR, o, Sun=(AR, 0.0), Moon=(LI, 20.0)))  # 200
    assert not V._moon_is_benefic(ctx(AR, o, Sun=(AR, 0.0), Moon=(GE, 27.0)))  # 87 < 90
    o2 = {"moon_nature_mode": "ashtami", "moon_ashtami_edge": "tithi_start"}
    assert V._moon_is_benefic(ctx(AR, o2, Sun=(AR, 0.0), Moon=(GE, 27.0)))  # 87 >= 84
    assert not V._moon_is_benefic(
        ctx(AR, o2, Sun=(AR, 0.0), Moon=(SG, 25.0))
    )  # 265 >= 264


def test_moon_nature_always_override_and_callable():
    c = ctx(AR, {"moon_nature_mode": "always"}, Sun=(AR, 0.0), Moon=(LI, 20.0))
    assert V._moon_is_benefic(c)
    c["yoga_options"] = {"moon_is_benefic": lambda cc: False}
    assert not V._moon_is_benefic(c)
    c["yoga_options"] = {"moon_is_benefic": True}
    assert V._moon_is_benefic(c)


def test_moon_benefic_aspect_override():
    # waning Moon (200) in Libra; Jupiter in Aries aspects it (7th)
    c = ctx(AR, Sun=(AR, 0.0), Moon=(LI, 20.0), Jupiter=AR)
    assert not V._moon_is_benefic(c)
    c["yoga_options"] = {"moon_benefic_aspect_override": True}
    assert V._moon_is_benefic(c)


def test_gk_uses_moon_nature():
    # Jupiter in Cancer (4th from Aries), Moon conjunct Jupiter is the only benefic link
    base = dict(Jupiter=CN, Sun=(LI, 0.0))
    waxing = ctx(AR, Moon=(CN, 5.0), **base)  # elong 275 -> waning
    assert not lib("gaja-kesari", waxing)
    waxing["yoga_options"] = {"moon_nature_mode": "always"}
    assert lib("gaja-kesari", waxing)


def test_lagnadhi_fixed_lagna_only_ckn():
    c = ctx(AR, Jupiter=LI)  # benefic in 7th, movable Lagna
    assert lib("lagnadhi yoga", c)
    c["yoga_options"] = {"lagnadhi_fixed_lagna_only": True}
    assert not lib("lagnadhi yoga", c)
    c2 = ctx(TA, {"lagnadhi_fixed_lagna_only": True}, Jupiter=SC)
    assert lib("lagnadhi yoga", c2)


def _kema_base(**extra):
    # Moon Aries, Lagna Taurus; Mars in Virgo (6th from Moon, 5th from Lagna)
    pl = dict(Moon=AR, Mars=VI)
    pl.update(extra)
    return pl


def test_kema_lagna_kendra_switch_bj_jb():
    # Saturn in Leo = 4th from Taurus Lagna (kendra) -> BPHS cancels
    c = ctx(TA, **_kema_base(Saturn=LE))
    assert not lib("kemadruma yoga", c)
    c["yoga_options"] = {"kema_lagna_kendra_cancels": False}
    assert lib("kemadruma yoga", c)


def test_kema_conjunction_switch_jb13_7():
    c = ctx(TA, dict(_KOFF), **_kema_base(Saturn=AR))
    assert not lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_conjunction_cancels=False)
    assert lib("kemadruma yoga", c)


def test_kema_all_four_kendras_jb13_14():
    # Aries Moon, Libra Lagna: kendras LI,CP,AR,CN. Planets: Mars LI, Saturn CP,
    # Jupiter CN, Moon itself in AR but not counted -> not all four
    o = {
        "kema_lagna_kendra_cancels": False,
        "kema_conjunction_cancels": False,
        "kema_all_four_kendras_cancels": True,
        **_KOFF,
    }
    c = ctx(LI, o, Moon=AR, Mars=LI, Saturn=CP, Jupiter=CN)
    assert lib("kemadruma yoga", c)
    c = ctx(LI, o, Moon=AR, Mars=LI, Saturn=CP, Jupiter=CN, Venus=AR)
    assert not lib("kemadruma yoga", c)


def test_kema_jb13_15_chart():
    o = {"kema_lagna_kendra_cancels": False, **_KOFF}
    pl = dict(Moon=AR, Jupiter=LI, Mars=LI, Sun=VI, Mercury=VI, Venus=LE, Saturn=CP)
    c = ctx(CP, o, **pl)
    assert lib("kemadruma yoga", c)
    c["yoga_options"] = dict(o, kema_jb_13_15=True)
    assert not lib("kemadruma yoga", c)


def test_kema_moon_in_kendra_pd65():
    c = ctx(
        AR, dict(_KOFF), **_kema_base()
    )  # Moon in Lagna (kendra); Mars 6th from Moon & Lagna
    assert lib("kemadruma yoga", c)
    c["yoga_options"] = dict(_KOFF, kema_moon_in_kendra_cancels=True)
    assert not lib("kemadruma yoga", c)


def test_kalanidhi_ckn_mode():
    # Cancer Lagna (movable); Moon (lord) in Libra (4th) with Venus; Sun in 9th (day)
    o = {"kalanidhi_link": "ckn"}
    c = ctx(CN, o, Moon=LI, Venus=LI, Sun=PI)
    assert lib("kalanidhi yoga", c)
    c["is_day_birth"] = False
    assert not lib("kalanidhi yoga", c)
    assert not lib("kalanidhi yoga", ctx(TA, o, Venus=LE, Jupiter=LE, Sun=PI))


# ---- Mahapurusha weak-luminary "mixed" option (Brihat Samhita 68.4/68.6) ----
def test_mahapurusha_weak_luminary_mixed():
    # Saturn exalted in Libra (7th from Aries) joined by debilitated Sun
    c = ctx(AR, Saturn=(LI, 20.0), Sun=(LI, 5.0))
    assert V.check_library("sasa yoga", c) is True
    c["yoga_options"] = {"mahapurusha_weak_luminary_mixed": True}
    r = V.check_library("sasa yoga", c)
    assert r["status"] == "Mixed" and r["weak_luminaries"] == ["Sun"]
    assert r["provisional"] is True
    # Shadbala supplied: Sun above the 390-virupa minimum -> not weak
    c["yoga_options"]["shadbala_virupas"] = {"Sun": 400.0}
    assert V.check_library("sasa yoga", c) is True
    c["yoga_options"]["shadbala_virupas"] = {"Sun": 300.0}
    r = V.check_library("sasa yoga", c)
    assert r["status"] == "Mixed" and "provisional" not in r


# ---- Gaja-Kesari enemy sign: BPHS 3.55-58 compound relationship ------------
def test_gk_enemy_sign_compound_default():
    # Jupiter in Gemini; Mercury 2nd from Jupiter = temporary friend:
    # natural enemy + temporary friend = Neutral -> not inimical (compound)
    c = ctx(AR, Jupiter=GE, Mercury=CN, Moon=SG, Sun=LE)
    assert lib("gaja-kesari", c)
    c["yoga_options"] = {"gk_enemy_sign_basis": "guest"}
    assert not lib("gaja-kesari", c)
    # Mercury 7th from Jupiter: enemy + temporary enemy = Great Enemy
    c = ctx(AR, Jupiter=GE, Mercury=SG, Moon=SG, Sun=LE)
    c["yoga_options"] = {"gk_enemy_sign_basis": "off"}
    assert lib("gaja-kesari", c)
    c["yoga_options"] = {}
    assert not lib("gaja-kesari", c)


def test_compound_relation_table():
    P = {
        "Jupiter": GE * 30 + 15,
        "Mercury": CN * 30 + 15,
        "Sun": LE * 30 + 15,
        "Saturn": SG * 30 + 15,
    }
    assert V._compound_relation("Jupiter", "Mercury", P) == "Neutral"
    assert V._compound_relation("Jupiter", "Sun", P) == "Great Friend"  # friend + 3rd
    assert V._compound_relation("Jupiter", "Saturn", P) == "Enemy"  # neutral + 7th
