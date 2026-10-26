"""Upapada, Saraswati, Pushkala, Sun-9th-Leo, GH21 strength,
0-degree / missing-planet bugs.  Aries lagna unless stated (house h = sign h-1)."""

from astrology.constants import SIGN_LORDS
from astrology.yogas.engine import YogaVerifier

V = YogaVerifier()
P7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
BEN = ["Jupiter", "Venus", "Mercury", "Moon"]
MAL = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]


def chart(asc=0, deg=15.0, drop=(), **h):
    base = {p: 3 for p in P7}
    base.update({"Rahu": 3, "Ketu": 9})
    base.update(h)
    pl = {}
    for p, v in base.items():
        if p in drop:
            continue
        hh, d = v if isinstance(v, tuple) else (v, deg)
        pl[p] = ((asc + hh - 1) % 12) * 30 + d
    return {
        "asc_sign": asc,
        "asc_lon": asc * 30 + 10.0,
        "planets": pl,
        "benefics_cache": BEN,
        "malefics_cache": MAL,
        "asc_lord": SIGN_LORDS[asc],
    }


def r(n, c):
    return V.check_library(n, c)


# ---------------- Upapada (BPHS 29.1-5, JS 1.4.1-3) ----------------
UP = "upapada yoga"


def test_ul_plain_count_benefic_in_ul():
    # 12th Pisces, lord Jup in Taurus = 3rd from Pisces (inclusive);
    # 3rd from Taurus = Cancer (BPHS 29.1-3 worked example style)
    c = chart(Jupiter=2, Venus=4, Mercury=1, Moon=1)
    res = r(UP, c)
    assert res and res["ul_sign"] == 3


def test_ul_same_house_exception_10th():
    # Jup in Pisces -> pada falls in Pisces -> 10th from it = Sagittarius
    res = r(UP, chart(Jupiter=12, Venus=9, Mercury=1, Moon=1))
    assert res and res["ul_sign"] == 8


def test_ul_seventh_exception_4th():
    # Jup in Cancer (5th from Pisces) -> 5th from Cancer = Scorpio? no:
    # use Jup in Gemini (4th) -> 4th from Gemini = Virgo = 7th from Pisces
    # -> BPHS 29.4-5: take 4th from Pisces = Gemini (= sign occupied, 29.5).
    res = r(UP, chart(Jupiter=3, Venus=3, Mercury=1, Moon=1))
    assert res and res["ul_sign"] == 2


def test_ul_lord_missing_returns_false():
    assert r(UP, chart(drop=("Jupiter",), Venus=3)) is False


def test_ul_no_benefic_not_formed():
    # Jup in Aries -> UL Taurus (aspected by Cancer/Libra/Capricorn only)
    assert not r(UP, chart(Jupiter=1, Venus=3, Mercury=1, Moon=1))


def test_ul_malefic_affliction_and_protection():
    res = r(UP, chart(Jupiter=2, Venus=4, Saturn=4, Mercury=1, Moon=1))
    assert "Saturn" in res["malefic_affliction"] and res["benefic_protection"]


def test_ul_sun_not_malefic_js142():
    res = r(
        UP,
        chart(
            Jupiter=2,
            Venus=4,
            Sun=4,
            Mercury=1,
            Moon=7,
            Saturn=1,
            Mars=1,
            Rahu=1,
            Ketu=7,
        ),
    )
    assert res["malefic_affliction"] == []


def test_ul_moon_pluggable():
    # Jup in Aries -> UL Taurus; only the Moon (in Taurus) touches it
    c = chart(Jupiter=1, Venus=1, Mercury=1, Moon=2)
    c["moon_is_benefic"] = False
    assert not r(UP, c)
    c["moon_is_benefic"] = lambda ctx: True
    assert r(UP, c)


# ---------------- Saraswati (Phaladeepika 6.26) ----------------
SA = "saraswati yoga (nadi)"


def test_saraswati_formed_jup_exalted():
    assert r(SA, chart(Jupiter=4, Venus=1, Mercury=2))


def test_saraswati_jup_debilitated_fails():
    assert not r(SA, chart(Jupiter=10, Venus=1, Mercury=2))


def test_saraswati_house_fails():
    assert not r(SA, chart(Jupiter=4, Venus=3, Mercury=2))


def test_saraswati_venus_debilitated_allowed_by_text():
    # Virgo lagna: Venus in 1 (Virgo, debil), Jup Sag 4th own, Mer Libra 2nd
    c = chart(asc=5, Jupiter=4, Venus=1, Mercury=2)
    assert r(SA, c)


def test_saraswati_missing_planet():
    assert r(SA, chart(drop=("Mercury",), Jupiter=4, Venus=1)) is False


# ---------------- Pushkala (PD 6.19 / Raman #26 / Hora Sara 21.12) --------
PU = "pushkala yoga (bharadvaja)"


def test_pushkala_pd_formed():
    # Moon Cancer(4) dispositor Moon; LL Mars with it in kendra; Jup Leo(5) aspects lagna (9th)
    assert r(PU, chart(Moon=4, Mars=4, Jupiter=5))


def test_pushkala_pd_no_aspect():
    assert not r(PU, chart(Moon=4, Mars=4, Jupiter=3))


def test_pushkala_pd_not_conjunct():
    assert not r(PU, chart(Moon=4, Mars=3, Jupiter=5))


def test_pushkala_raman_branches():
    c = chart(
        Moon=7, Mars=7, Venus=7, Sun=1
    )  # Venus disp. in 7th aspects lagna; Sun exalted in lagna
    c["pushkala_reading"] = "raman"
    assert r(PU, c)
    c2 = chart(Moon=7, Mars=7, Venus=7, Sun=3)
    c2["pushkala_reading"] = "raman"
    assert not r(PU, c2)
    c2["pushkala_reading"] = "raman_optional"
    assert r(PU, c2)


# ---------------- Sun 9th Leo (GH 27: alternate reading only) ----------------
def test_sun9_leo_conditional():
    assert not r("rajayoga (garga - sun in 9th leo)", chart(asc=8, Sun=9))
    c = chart(asc=8, Sun=9)
    c["yoga_options"] = {"garga_sun9_leo_rajayoga": True}
    res = r("rajayoga (garga - sun in 9th leo)", c)
    assert res["status"] == "Conditional"
    assert not r("rajayoga (garga - sun in 9th leo)", chart(asc=7, Sun=10))


# ---------------- GH 21 strength mode ----------------
def test_gh21_strength_modes():
    import astrology.yogas.engine as e

    c = chart(Jupiter=4)
    assert e._gh_is_strong(c, "Jupiter")
    c2 = chart(Jupiter=4)
    c2["strength_mode"] = "dignity_proxy"
    assert e._gh_is_strong(c2, "Jupiter")
    c3 = chart(Jupiter=10)
    c3["strength_mode"] = "dignity_proxy"
    assert not e._gh_is_strong(c3, "Jupiter")


# ---------------- 0-degree / missing planet ----------------
def test_deva_mani_missing_l11():
    assert r("deva mani yoga", chart(drop=("Saturn",))) is False


def test_vishesha_venus_at_zero_degrees():
    # Venus exactly 0.0 Aries (lagna), Mercury 12th, Mars 2nd
    c = chart(Venus=(1, 0.0), Mercury=12, Mars=2, Sun=3)
    assert r("vishesha raja yoga (garga)", c)


# ---------------- Moon nature, Pushkala janmesa, Chatra nodes ----
def test_moon_nature_modes():
    import astrology.yogas.engine as e

    c = chart(Sun=1, Moon=(2, 15.0))  # elongation 30 -> Shukla
    assert e._moon_benefic(c)
    c = chart(Sun=1, Moon=8)  # 210 -> Krishna
    assert not e._moon_benefic(c)
    c["moon_nature_mode"] = "ashtami"
    assert e._moon_benefic(c)  # 90..270
    c = chart(Sun=1, Moon=2)
    c["moon_nature_mode"] = "ashtami"
    assert not e._moon_benefic(c)


def test_pushkala_janmesa_not_moon():
    # Aries lagna: Moon in Leo (5th) -> janmesa Sun; Sun with LL Mars in 10th (kendra);
    # Saturn in 4th? use Jupiter exalted in Cancer(4th): aspects 4->? 5/7/9 from Cancer
    # = Scorpio/Cap/Pisces, not Aries. Mars in 10th aspects 4th(1st? 10->1 = 4th aspect) yes.
    c = chart(Moon=5, Sun=10, Mars=10)
    res = r(PU, c)
    assert res and res["dispositor"] == "Sun" and "Mars" in res["aspectors"]
    # Moon itself with LL but janmesa elsewhere -> NOT Pushkala
    assert not r(PU, chart(Moon=10, Mars=10, Saturn=3))


def test_pushkala_benefic_aspector_alt():
    c = chart(Moon=5, Sun=10, Mars=10)
    c["pushkala_aspector"] = "benefic"
    assert not r(PU, c)


def test_chatra_nodes_option():
    c = chart(
        Sun=1, Moon=2, Mars=7, Mercury=12, Jupiter=1, Venus=2, Saturn=7, Rahu=4, Ketu=10
    )
    assert r("chatra yoga (garga)", c)
    c["chatra_include_nodes"] = True
    assert not r("chatra yoga (garga)", c)


# ---------------- BPHS 29.7 stronger co-lord; BPHS 30.2 Upapada house ----------
def test_arudha_scorpio_stronger_co_lord_default():
    from astrology.yogas.engine import _gh_arudha_sign

    # Aries lagna; 8th = Scorpio. Mars alone in Taurus, Ketu in Leo with five planets.
    c = chart(Mars=2, Ketu=5, Sun=5, Moon=5, Mercury=5, Jupiter=5, Venus=5)
    assert _gh_arudha_sign(c, 8) == 10  # stronger lord Ketu
    c["yoga_options"] = {"co_lord_mode": "primary"}
    assert _gh_arudha_sign(c, 8) == 4  # fixed Mars: Leo


def test_upapada_second_house_option():
    from astrology.yogas.engine import _gh_arudha_sign

    c = chart(Jupiter=2, Venus=4, Mercury=1, Moon=1)
    assert r(UP, c)["ul_sign"] == _gh_arudha_sign(c, 12)
    c["yoga_options"] = {"upapada_house": 2}
    res = r(UP, c)
    assert (res and res["ul_sign"]) == _gh_arudha_sign(c, 2) or res is False
