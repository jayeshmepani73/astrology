"""Constructed-chart tests for BPHS 36, PD 6, varga, Raman and DB-only yogas.
Signs 0-based (0=Aries). Longitude = sign*30 + deg (deg default 15.0).
Run from repo root: PYTHONPATH=. pytest tests/test_batch_d.py
"""

from astrology.yogas.engine import YogaVerifier

V = YogaVerifier()
AR, TA, GE, CN, LE, VI, LI, SC, SG, CP, AQ, PI = range(12)
VARGAS = ["D2", "D3", "D4", "D7", "D9", "D10", "D12", "D16", "D30", "D60"]


def ctx(asc, opts=None, states=None, charts=None, asc_lon=None, **pl):
    planets = {}
    for k, v in pl.items():
        s, d = v if isinstance(v, tuple) else (v, 15.0)
        planets[k] = s * 30 + d
    c = {
        "planets": planets,
        "asc_sign": asc,
        "asc_lon": asc * 30 + 1.0 if asc_lon is None else asc_lon,
        "charts": charts or {},
        "planetary_states": states or {},
        "yoga_options": opts or {},
        "asc_lord": None,
    }
    from astrology.utils import get_sign_lord

    c["asc_lord"] = get_sign_lord(asc)
    return c


def lib(name, c):
    return bool(V.check_library(name, c))


# ---- systemic ----
def test_is_strong_zero_aries():
    assert V._is_strong("Mars", ctx(AR, Mars=(AR, 0.0)))


# ---- Chamara BPHS 36.11 ----
def test_chamara_exalted_l1_aspected_by_jupiter():
    assert lib("chamara", ctx(AR, Mars=CP, Jupiter=CN))


def test_chamara_conjunction_is_not_aspect():
    assert not lib("chamara", ctx(AR, Mars=CP, Jupiter=CP))


def test_chamara_two_benefics_in_9th():
    assert lib("chamara", ctx(AR, Jupiter=SG, Venus=SG))


def test_chamara_two_benefics_split_needs_option():
    c = ctx(AR, Jupiter=SG, Venus=LI)
    assert not lib("chamara", c)
    c["yoga_options"] = {"chamara_two_benefics": "across"}
    assert lib("chamara", c)


# ---- Kahala BPHS 36.9 ----
def test_kahala_4l_jupiter_mutual_kendra():
    assert lib("kahala yoga", ctx(TA, Venus=TA, Sun=LE, Jupiter=SC, Saturn=GE))


def test_kahala_jp_option_uses_9th_lord():
    c = ctx(
        TA,
        {"kahala_school": "jataka_parijata"},
        Venus=TA,
        Sun=LE,
        Jupiter=SC,
        Saturn=CN,
        Moon=PI,
    )
    # 4L Sun own sign but 10L Saturn not with/aspecting; 9L Saturn not in kendra from Sun
    assert not lib("kahala yoga", c)


def test_kahala_4l_own_with_10l():
    assert lib("kahala yoga", ctx(TA, Sun=LE, Saturn=LE))


# ---- Parvata BPHS 36.7 ----
def test_parvata_7_8_clean_6th_malefic_ok():
    c = ctx(AR, Jupiter=CN, Mars=VI)
    assert lib("parvata yoga", c)
    c["yoga_options"] = {"parvata_houses": [6, 8]}
    assert not lib("parvata yoga", c)


def test_parvata_malefic_in_7th_breaks():
    assert not lib("parvata yoga", ctx(AR, Jupiter=CN, Saturn=LI))


# ---- Shankha BPHS 36.13 ----
def test_shankha_l1_l10_together_movable_strong_l9():
    assert lib("shankha yoga", ctx(AR, Mars=CN, Saturn=CN, Jupiter=SG))


def test_shankha_l1_l10_apart_not_formed_by_default():
    c = ctx(AR, Mars=CN, Saturn=LI, Jupiter=SG)
    assert not lib("shankha yoga", c)
    c["yoga_options"] = {"shankha_lords_together": False}
    assert lib("shankha yoga", c)


# ---- Bheri BPHS 36.15 ----
def test_bheri_occupied_2_12_1_7():
    assert lib("bheri yoga", ctx(AR, Jupiter=SG, Venus=TA, Saturn=PI, Sun=AR, Moon=LI))


def test_bheri_venus_jupiter_l1_kendras():
    assert lib("bheri yoga", ctx(AR, Jupiter=CN, Venus=LI, Mars=AR))


def test_bheri_needs_strong_9l():
    assert not lib("bheri yoga", ctx(AR, Jupiter=CP, Venus=LI, Mars=AR))


# ---- Sarada BPHS 36.19 ----
def test_sarada_conjunctive():
    assert lib("sarada yoga", ctx(AR, Saturn=LE, Sun=LE, Mercury=CN, Moon=SC, Mars=AQ))


def test_sarada_split_option():
    c = ctx(AR, Saturn=LE, Sun=LE, Mercury=CN, Moon=SC, Mars=GE)
    assert not lib("sarada yoga", c)
    c["yoga_options"] = {"sarada_split": True}
    assert lib("sarada yoga", c)


# ---- Matsya BPHS 36.21 ----
def test_matsya_benefics_1_9():
    c = ctx(AR, Jupiter=AR, Venus=SG, Moon=LE, Sun=LE, Saturn=CN, Mars=SC)
    assert lib("matsya yoga", c)
    c["yoga_options"] = {"matsya_school": "malefics_1_9"}
    assert not lib("matsya yoga", c)


# ---- Kurma BPHS 36.23 ----
def test_kurma_collective_navamsa():
    c = ctx(AR, Jupiter=LE, Mars=AR, charts={"D9": {"Jupiter": SG * 30 + 5.0}})
    assert lib("kurma yoga", c)


def test_kurma_benefic_bad_navamsa():
    c = ctx(AR, Jupiter=LE, Mars=AR, charts={"D9": {"Jupiter": CP * 30 + 5.0}})
    assert not lib("kurma yoga", c)


# ---- Khadga BPHS 36.25 ----
def test_khadga_l1_in_trine():
    assert lib("khadga", ctx(AR, Venus=SG, Jupiter=TA, Mars=LE))


# ---- Kusuma BPHS 36.29 ----
def test_kusuma_fixed_lagna():
    assert lib("kusuma yoga", ctx(LE, Venus=SC, Moon=SG, Jupiter=SG, Saturn=TA))


def test_kusuma_movable_lagna_fails():
    assert not lib("kusuma yoga", ctx(AR, Venus=CN, Moon=LE, Jupiter=LE, Saturn=CP))


# ---- Hari / Hara / Brahma BPHS 36.35 ----
def test_hari():
    r = V.check_library(
        "harihara brahma yoga",
        ctx(AR, Venus=AR, Moon=TA, Jupiter=PI, Mercury=SC, Sun=AR),
    )
    assert r and "Hari" in r["formed"]


def test_brahma():
    r = V.check_library(
        "harihara brahma yoga", ctx(AR, Mars=AR, Jupiter=CN, Venus=CP, Mercury=AQ)
    )
    assert r and "Brahma" in r["formed"]


# ---- Srikantha / Virinchi PD 6.28 ----
def test_srikantha():
    assert lib("srikantha yoga", ctx(AR, Mars=AR, Sun=LE, Moon=CN))


def test_srikantha_enemy_sign_excluded():
    assert not lib("srikantha yoga", ctx(AR, Mars=AR, Sun=CP, Moon=CN))


def test_virinchi():
    assert lib("virinchi yoga", ctx(AR, Jupiter=SG, Sun=LE, Saturn=LI))


# ---- Srinatha (correct already) ----
def test_srinatha_sag():
    assert lib("srinatha yoga", ctx(SG, Mercury=(VI, 10.0), Sun=VI))


# ---- Vishnu Raman #62 ----
def test_vishnu():
    c = ctx(
        AR, Jupiter=TA, Saturn=TA, Mercury=TA, charts={"D9": {"Jupiter": GE * 30 + 3.0}}
    )
    assert lib("vishnu", c)


# ---- Mahabhagya PD 6.14 ----
def test_mahabhagya_male_day():
    c = ctx(AR, Sun=(AQ, 0.0), Moon=LE)
    c["gender"] = "male"
    assert lib("mahabhagya", c)


def test_mahabhagya_sun_in_1st_below_horizon_is_night():
    c = ctx(AR, Sun=(AR, 20.0), Moon=LE)
    c["gender"] = "male"
    assert not lib("mahabhagya", c)


def test_mahabhagya_no_gender_flags():
    r = V.check_library("mahabhagya", ctx(AR, Sun=(AQ, 0.0), Moon=LE))
    assert r and r["requires_gender_confirmation"]


# ---- Sreemanta BPHS Bhava Padas 8-11 ----
def test_sreemanta_11th_from_al_occupied():
    assert lib("sreemanta yoga", ctx(AR, Mars=GE))


# ---- PD 6.44 bhava yogas ----
def test_dhenu_aspect_by_benefic_and_lord_exalted():
    # 2L Venus exalted but in the 12th: fails default conjunctive PD 6.44
    # reading; forms under Sastri's "or" option.
    c = ctx(AR, Jupiter=SC, Venus=PI)
    assert not lib("dhenu yoga", c)
    c["yoga_options"] = {"pd_bhava_conjunctive": False}
    assert lib("dhenu yoga", c)


def test_dhenu_conjunctive_default_forms():
    assert lib("dhenu yoga", ctx(AR, Jupiter=SC, Venus=TA))
    st = {"Venus": {"is_combust": True}}
    assert not lib("dhenu yoga", ctx(AR, states=st, Jupiter=SC, Venus=TA, Sun=TA))


def test_asura_is_bhava_yoga_not_malefic_check():
    assert lib("asura yoga", ctx(AR, Venus=SC, Mars=AR))


def test_kama_lord_in_6th_debilitated_fails():
    assert not lib("kama yoga", ctx(AR, Moon=LI, Venus=VI))


def test_bhagya_default_pd():
    assert lib("bhagya yoga", ctx(AR, Venus=SG, Jupiter=SG))


# ---- varga groups BPHS 6.42-53 ----
def _vc(good, opts=None, states=None):
    # Sun: D1 Leo (own). Each varga in `good` -> Leo, else Libra (debilitated).
    charts = {k: {"Sun": (LE if k in good else LI) * 30 + 1.0} for k in VARGAS}
    o = {"varga_arudha_kendra_lords": False}
    o.update(opts or {})
    return ctx(AR, o, states, charts, Sun=LE)


def test_gopura_exact_4_with_d60_not_d4():
    c = _vc({"D2", "D3", "D60"})
    assert lib("gopura yoga", c)
    assert not lib("simhasana yoga", c)
    assert not lib("parijata yoga (lomasa)", c)


def test_d4_does_not_count():
    assert not lib("gopura yoga", _vc({"D2", "D3", "D4"}))


def test_combust_destroys_varga_yoga():
    assert not lib(
        "gopura yoga", _vc({"D2", "D3", "D60"}, states={"Sun": {"is_combust": True}})
    )


def test_devaloka_7():
    assert lib("devaloka yoga", _vc({"D2", "D3", "D7", "D9", "D10", "D12"}))


# ---- Raman / DB yogas ----
def test_devendra():
    assert lib("devendra yoga", ctx(TA, Venus=PI, Jupiter=TA, Mercury=AQ, Saturn=GE))


def test_devendra_strength_is_separate_from_the_exchange():
    chart = ctx(TA, Venus=PI, Jupiter=TA, Mercury=AQ, Saturn=GE)
    structural = V._check_devendra(chart)
    assert structural["formation"] == "structural"
    assert structural["strength_status"] == "unassessed"
    assert structural["status"] == "Provisional"
    high = {"Venus": 400, "Jupiter": 400, "Mercury": 500, "Saturn": 400}
    qualified = V._check_devendra(
        ctx(TA, {"shadbala_virupas": high}, Venus=PI, Jupiter=TA, Mercury=AQ, Saturn=GE)
    )
    assert (
        qualified["formation"] == "fully_qualified"
        and qualified["strength_status"] == "assessed"
    )
    low = dict(high, Mercury=100)
    weak = V._check_devendra(
        ctx(TA, {"shadbala_virupas": low}, Venus=PI, Jupiter=TA, Mercury=AQ, Saturn=GE)
    )
    assert (
        weak["formation"] == "structural" and weak["strength_status"] == "not_powerful"
    )
    assert (
        V._check_devendra(
            ctx(
                TA,
                {"devendra_require_strong": True},
                Venus=PI,
                Jupiter=TA,
                Mercury=AQ,
                Saturn=GE,
            )
        )
        is False
    )
    assert V._check_devendra(
        ctx(
            TA,
            {"devendra_require_strong": True, "shadbala_virupas": high},
            Venus=PI,
            Jupiter=TA,
            Mercury=AQ,
            Saturn=GE,
        )
    )
    v = YogaVerifier()
    v.yogas = [{"name": "Devendra Yoga"}]
    rows = v.verify_chart(
        {
            "Venus": PI * 30 + 15,
            "Jupiter": TA * 30 + 15,
            "Mercury": AQ * 30 + 15,
            "Saturn": GE * 30 + 15,
        },
        TA * 30 + 1,
    )
    assert (
        len(rows) == 1
        and rows[0]["status"] == "Provisional"
        and rows[0]["provisional"] is True
    )


def test_lakshmi_l1_at_zero_aries():
    assert lib("lakshmi yoga", ctx(AR, Mars=(AR, 0.0), Jupiter=CN))


def test_vidya_same_lord_not_self_conjunct():
    assert not lib("vidya yoga", ctx(TA, Mercury=GE))


def test_lakshmi_narayana_needs_kendra_trikona():
    assert not lib("lakshmi-narayana yoga", ctx(AR, Mercury=GE, Venus=GE))
    assert lib("lakshmi-narayana yoga", ctx(AR, Mercury=CN, Venus=CN))


def test_ashta_lakshmi_rule_120_is_not_this_yoga():
    assert not lib(
        "ashta lakshmi yoga", ctx(TA, Sun=TA, Saturn=TA, Moon=SC, Jupiter=VI)
    )


def test_bhu_dhana_is_venus_rahu_only():
    assert not lib("bhu dhana yoga", ctx(AR, Jupiter=LE, Venus=LE))
    assert lib("bhu dhana yoga", ctx(AR, Rahu=LE, Venus=LE))


def test_brahmanda_buddhi_mercury_rahu():
    assert lib("brahmanda buddhi yoga", ctx(AR, Mercury=VI, Rahu=VI))


def test_guru_gangadhara_triplicity():
    assert lib("guru gangadhara yoga", ctx(AR, Saturn=AR, Moon=LE, Jupiter=SG))
    assert not lib("guru gangadhara yoga", ctx(AR, Saturn=AR, Moon=TA, Jupiter=SG))


def test_makuta():
    assert lib("makuta yoga", ctx(TA, Saturn=AQ, Jupiter=LI, Mercury=GE))


# ---- dead methods (direct) ----


# ---- Pluggable Moon paksha (definition researched in research/moon_paksha) ----
def test_moon_waxing_default_elongation():
    assert V._bd_moon_waxing(ctx(AR, Sun=AR, Moon=CN)) is True
    assert V._bd_moon_waxing(ctx(AR, Sun=LE, Moon=CN)) is False


def test_moon_waxing_pluggable_override():
    c = ctx(AR, Sun=LE, Moon=CN, opts={"moon_paksha_fn": lambda _c: True})
    assert V._bd_moon_waxing(c) is True
    c2 = ctx(AR, Sun=LE, Moon=CN)
    c2["moon_waxing"] = True
    assert V._bd_moon_waxing(c2) is True


def test_waning_moon_not_benefic_by_default_parvata():
    c = ctx(AR, Sun=LE, Moon=CN)  # waning Moon is the only kendra occupant
    assert "Moon" not in V._bd_benefics(c) and "Moon" in V._bd_malefics(c)
    assert not lib("parvata yoga", c)
    c["yoga_options"] = {"moon_benefic_requires_waxing": False}
    assert lib("parvata yoga", c)
    w = ctx(AR, Sun=AR, Moon=CN)  # waxing Moon
    assert lib("parvata yoga", w)


def test_moon_ashtami_mode():
    c = ctx(AR, Sun=AR, Moon=(TA, 15.0), opts={"moon_benefic_mode": "ashtami"})  # el 30
    assert V._bd_moon_benefic(c) is False
    c = ctx(
        AR, Sun=AR, Moon=(SC, 15.0), opts={"moon_benefic_mode": "ashtami"}
    )  # el 210, Krishna
    assert V._bd_moon_benefic(c) is True
    c = ctx(
        AR, Sun=(AR, 0.0), Moon=(CN, 0.0), opts={"moon_benefic_mode": "ashtami"}
    )  # el 90 edge
    assert V._bd_moon_benefic(c) is True
    c = ctx(
        AR,
        Sun=(AR, 0.0),
        Moon=(GE, 25.0),
        opts={"moon_benefic_mode": "ashtami", "moon_ashtami_edge": "tithi_start"},
    )  # 85
    assert V._bd_moon_benefic(c) is True


def test_moon_paksha_edges():
    assert (
        V._bd_moon_waxing(ctx(AR, Sun=(AR, 0.0), Moon=(AR, 0.0))) is True
    )  # 0 = Shukla start
    assert (
        V._bd_moon_waxing(ctx(AR, Sun=(AR, 0.0), Moon=(LI, 0.0))) is False
    )  # 180 = Krishna


def test_moon_benefic_aspect_override():
    c = ctx(AR, Sun=LE, Moon=CN, Jupiter=CP)  # waning; Jupiter 7th aspect on Cancer
    assert V._bd_moon_benefic(c) is False
    c["yoga_options"] = {"moon_benefic_aspect_override": True}
    assert V._bd_moon_benefic(c) is True


# ---- Jataka Parijata Adh.7 alternates (V.S. Sastri tr., JP Vol I) ----
def test_srinatha_default_and_jp():
    # Aries lagna: L7 Venus, L9 Jupiter, L10 Saturn. Venus exalted in Pisces is 12th, so use Cancer lagna:
    # Cancer: L7 Saturn (exalted Libra = 4th, not 10th). Use Leo lagna: L7 Saturn, 10th = Taurus.
    # Capricorn lagna: L7 Moon, exalt Taurus = 5th. Virgo lagna: L7 Jupiter exalt Cancer = 11th.
    # Libra lagna: L7 Mars, exalt Capricorn = 4th. Sagittarius lagna: L7 Mercury exalt Virgo = 10th. L9 Sun, L10 Mercury.
    c = ctx(SG, Mercury=VI, Sun=VI)
    assert lib("srinatha yoga", c)
    c["yoga_options"] = {
        "srinatha_school": "jataka_parijata"
    }  # L10 Mercury exalted + with L9 Sun
    assert lib("srinatha yoga", c)
    c2 = ctx(SG, Mercury=VI, Sun=LE, opts={"srinatha_school": "jataka_parijata"})
    assert not lib("srinatha yoga", c2)


def test_lakshmi_jp_requires_mt_and_exalted_l1():
    # Aries lagna: L9 Jupiter MT Sagittarius is 9th (not kendra). Leo lagna: L9 Mars, MT Aries = 9th.
    # Taurus lagna: L9 Saturn MT Aquarius = 10th (kendra); L1 Venus exalted Pisces.
    c = ctx(TA, Saturn=(AQ, 10.0), Venus=PI)
    assert lib("lakshmi yoga", c)
    c["yoga_options"] = {"lakshmi_school": "jataka_parijata"}
    assert lib("lakshmi yoga", c)
    c2 = ctx(
        TA, Saturn=(AQ, 10.0), Venus=TA, opts={"lakshmi_school": "jataka_parijata"}
    )
    assert not lib("lakshmi yoga", c2)


def test_mridanga_jp_navamsa_lord():
    # Aries lagna, L1 Mars own in Aries (strong). Sun exalted in Aries, its D9 Leo -> lord Sun, in 1st, exalted.
    c = ctx(
        AR,
        Mars=AR,
        Sun=AR,
        charts={"D9": {"Sun": LE * 30 + 1.0}},
        opts={"mridanga_school": "jataka_parijata"},
    )
    r = V.check_library("mridanga", c)
    assert r and r["navamsa_lord"] == "Sun"
    c["charts"] = {"D9": {"Sun": GE * 30 + 1.0}}  # Mercury lord, not placed
    assert not lib("mridanga", c)


def test_harihara_jp_school_alias():
    c = ctx(
        GE,
        Mercury=GE,
        Sun=VI,
        Venus=PI,
        Mars=AR,
        opts={"harihara_school": "jataka_parijata"},
    )
    r = V.check_library("harihara brahma yoga", c)
    assert r and "Brahma" in r["formed"]


def test_sarada_jp_school_mars_trine_from_mercury():
    c = ctx(LE, Venus=SG, Mercury=LE, Sun=LE, Moon=AR, Jupiter=LE, Mars=AR)
    assert not lib("sarada yoga", c)  # BPHS: Mars must be in 11th
    c["yoga_options"] = {"sarada_school": "jataka_parijata"}
    assert lib("sarada yoga", c)
    c["planets"]["Mars"] = CP * 30 + 15.0  # not trine from Mercury
    assert not lib("sarada yoga", c)


# ---- Phaladeepika / Hora Sara alternates ----
def test_kahala_pd_dispositor_chain():
    c = ctx(AR, Mars=SG, Jupiter=CN, Moon=CN, opts={"kahala_school": "phaladeepika"})
    assert lib("kahala yoga", c)
    c["planets"]["Moon"] = VI * 30 + 15.0
    assert not lib("kahala yoga", c)


def test_parvata_pd_lagna_dispositor():
    c = ctx(AR, Mars=LE, Sun=AR, opts={"parvata_school": "phaladeepika"})
    assert lib("parvata yoga", c)
    c["planets"]["Sun"] = GE * 30 + 15.0
    assert not lib("parvata yoga", c)


def test_parvata_hora_sara():
    c = ctx(
        AR,
        Sun=AR,
        Moon=CN,
        Mars=LI,
        Jupiter=CP,
        Venus=SG,
        opts={"parvata_school": "hora_sara"},
    )
    assert lib("parvata yoga", c)
    c["planets"]["Saturn"] = SC * 30 + 15.0
    assert not lib("parvata yoga", c)


def test_shankha_pd_kendra_kona_lords():
    c = ctx(AR, Moon=LE, Sun=LE, opts={"shankha_school": "phaladeepika"})
    assert lib("shankha yoga", c)
    c = ctx(AR, Moon=VI, Sun=VI, opts={"shankha_school": "phaladeepika"})
    assert not lib("shankha yoga", c)


def test_bheri_jp_10th_lord():
    c = ctx(AR, Sun=TA, Moon=PI, Mars=AR, Saturn=LI)
    assert not lib("bheri yoga", c)  # BPHS needs strong 9th lord
    c["yoga_options"] = {"bheri_school": "jataka_parijata"}
    assert lib("bheri yoga", c)


def test_srinatha_pd():
    c = ctx(
        AR, Venus=LI, Jupiter=SG, Mercury=LI, opts={"srinatha_school": "phaladeepika"}
    )
    assert lib("srinatha yoga", c)
    c["planets"]["Mercury"] = GE * 30 + 15.0
    assert not lib("srinatha yoga", c)


def test_lakshmi_pd():
    c = ctx(AR, Jupiter=SG, Venus=LI, opts={"lakshmi_school": "phaladeepika"})
    assert lib("lakshmi yoga", c)
    c["planets"]["Venus"] = SC * 30 + 15.0
    assert not lib("lakshmi yoga", c)


# ---- strength basis, Bheri, Srinatha options ----
def test_strength_shadbala_minimum_bphs_27_32():
    c = ctx(
        AR, {"shadbala_virupas": {"Jupiter": 389.99}}, Jupiter=CN, Venus=LI, Mars=AR
    )
    assert not lib("bheri yoga", c)
    c["yoga_options"] = {"shadbala_virupas": {"Jupiter": 390.0}}
    assert lib("bheri yoga", c)
    assert c["_bd_strength_basis"]["Jupiter"] == "shadbala_bphs_27_32_33"


def test_strength_dignity_option_and_fallback():
    c = ctx(AR, {"shadbala_virupas": {"Jupiter": 500.0}}, Jupiter=CP, Venus=LI, Mars=AR)
    assert lib("bheri yoga", c)  # shadbala default: pinda >= 390
    c["yoga_options"]["strength_mode"] = "dignity"
    assert not lib("bheri yoga", c)  # debilitated
    c = ctx(AR, Jupiter=CN, Venus=LI, Mars=AR)
    assert lib("bheri yoga", c)
    assert c["_bd_strength_basis"]["Jupiter"] == "dignity_fallback"


def test_bheri_nodes_excluded_by_default():
    c = ctx(AR, Jupiter=SG, Rahu=TA, Saturn=PI, Sun=AR, Moon=LI)
    assert not lib("bheri yoga", c)
    c["yoga_options"] = {"bheri_include_nodes": True}
    assert lib("bheri yoga", c)


def test_bheri_exclusive_option():
    c = ctx(AR, Jupiter=PI, Venus=TA, Sun=AR, Moon=LI)
    assert lib("bheri yoga", c)
    c["yoga_options"] = {"bheri_exclusive": True}
    assert lib("bheri yoga", c)
    c = ctx(
        AR, {"bheri_exclusive": True}, Jupiter=PI, Venus=TA, Sun=AR, Moon=LI, Mars=CN
    )
    assert not lib("bheri yoga", c)


def test_srinatha_raman_option():
    # SG lagna: 7L Mercury exalted in VI (10th), 9L Sun with 10L Mercury.
    c = ctx(SG, Mercury=VI, Sun=VI)
    assert lib("srinatha yoga", c)
    c["yoga_options"] = {"srinatha_school": "raman"}
    assert not lib("srinatha yoga", c)  # Raman: 10L in 9th - impossible when 7L=10L


# ---- BPHS 6.53 Dasavarga yoga destroyers; Mridanga count; provisional flag ----
def test_varga_destroyers_bphs_6_53():
    c = ctx(AR, Saturn=(LI, 10.0))
    assert V._varga_yoga_destroyer("Saturn", c) is None
    c = ctx(AR, Saturn=(AR, 10.0))
    assert V._varga_yoga_destroyer("Saturn", c) == "debilitated"
    assert V._count_beneficial_vargas("Saturn", c) == 0
    c = ctx(AR, Jupiter=(CN, 10.0), Sun=(CN, 12.0))
    assert V._varga_yoga_destroyer("Jupiter", c) == "combust"
    c = ctx(AR, {"shadbala_virupas": {"Jupiter": 300.0}}, Jupiter=(CN, 10.0))
    assert V._varga_yoga_destroyer("Jupiter", c) == "weak"
    c = ctx(AR, states={"Jupiter": {"is_defeated": True}}, Jupiter=(CN, 10.0))
    assert V._varga_yoga_destroyer("Jupiter", c) == "defeated_in_war"
    c = ctx(AR, states={"Jupiter": {"avastha": "Sayana"}}, Jupiter=(CN, 10.0))
    assert V._varga_yoga_destroyer("Jupiter", c) == "shayanadi"


def test_mridanga_count_not_in_verse():
    # Aries lagna, Mars (L1) own sign; one other planet exalted in a kendra
    c = ctx(AR, Mars=(AR, 10.0), Jupiter=(CN, 10.0))
    assert V.check_library("mridanga", c)
    c["yoga_options"] = {"mridanga_min_planets": 2}
    assert not V.check_library("mridanga", c)


def test_provisional_flag_without_shadbala():
    import os

    V = YogaVerifier(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "astrology",
            "yogas",
            "yogas_merged_comprehensive.json",
        )
    )
    # Mars own sign in lagna, Jupiter exalted in the 4th: Mridanga (BPHS 36.17)
    r = V.verify_chart(
        {
            "Mars": 10.0,
            "Jupiter": 100.0,
            "Sun": 200.0,
            "Moon": 250.0,
            "Mercury": 190.0,
            "Venus": 220.0,
            "Saturn": 300.0,
        },
        1.0,
    )
    assert any(x["name"].lower() == "mridanga" and x.get("provisional") for x in r)
    prov = [x for x in r if x.get("provisional")]
    full = V.verify_chart(
        {
            "Mars": 10.0,
            "Jupiter": 100.0,
            "Sun": 200.0,
            "Moon": 250.0,
            "Mercury": 190.0,
            "Venus": 220.0,
            "Saturn": 300.0,
        },
        1.0,
        yoga_options={
            "shadbala_virupas": {
                p: 1000.0
                for p in (
                    "Sun",
                    "Moon",
                    "Mars",
                    "Mercury",
                    "Jupiter",
                    "Venus",
                    "Saturn",
                )
            }
        },
    )
    assert prov
    assert not any(x.get("provisional") for x in full)
