"""Constructed-chart tests for batch G fixes (Garga Hora, Nadi, Jaimini).
Aries lagna (asc_sign=0) unless stated: house h == sign h-1.
"""

from astrology.yogas.engine import YogaVerifier

V = YogaVerifier()


def y(name, c):
    return bool(V.check_library(name, c))


P7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def chart(asc=0, deg=15.0, **h):
    """h: planet -> house (int) or (house, degree)."""
    pl = {}
    base = {p: 3 for p in P7}  # park unspecified planets in 3rd
    base.update({"Rahu": 3, "Ketu": 9})
    base.update(h)
    for p, v in base.items():
        hh, d = v if isinstance(v, tuple) else (v, deg)
        pl[p] = ((asc + hh - 1) % 12) * 30 + d
    return {"asc_sign": asc, "planets": pl}


# Rahu/Moon arishta: GH 8/9/10/18/14, not a bare conjunction
def test_rahu_moon_plain_conjunction_not_arishta():
    assert not y("arishta yoga (garga - rahu/moon)", chart(Rahu=3, Moon=3, Ketu=9))


def test_gh8():
    assert y("arishta yoga (garga - rahu/moon)", chart(Rahu=1, Ketu=7, Moon=9))


def test_gh9_gh10_gh18():
    assert y("arishta yoga (garga - rahu/moon)", chart(Rahu=4, Ketu=10, Moon=7))
    assert y("arishta yoga (garga - rahu/moon)", chart(Rahu=7, Ketu=1, Moon=1))
    assert y("arishta yoga (garga - rahu/moon)", chart(Rahu=8, Ketu=2, Moon=2))


# Chatra: nodes are not counted
def test_chatra_ignores_nodes():
    c = chart(
        Sun=1, Moon=2, Mars=7, Mercury=12, Jupiter=1, Venus=2, Saturn=7, Rahu=4, Ketu=10
    )
    assert y("chatra yoga (garga)", c)


# Dhana GH 52
def test_dhana_gh52():
    # asc Aries: Sat Aqu=11, Mars Cap=10, Moon Aries=1, Sun 2nd
    assert y(
        "dhana yoga (garga - saturn/mars/moon/sun)",
        chart(Saturn=11, Mars=10, Moon=1, Sun=2),
    )
    assert not y(
        "dhana yoga (garga - saturn/mars/moon/sun)",
        chart(Saturn=2, Mars=11, Moon=2, Sun=11),
    )


# GH 55: others between Venus (12th) and Jupiter (1st)
def test_gh55_between():
    ok = chart(
        Venus=(12, 5.0),
        Sun=(12, 10.0),
        Moon=(12, 20.0),
        Mars=(12, 25.0),
        Mercury=(1, 2.0),
        Saturn=(1, 4.0),
        Jupiter=(1, 10.0),
    )
    assert y("rajayoga (garga - jupiter lagna, venus 12th)", ok)
    bad = chart(Venus=12, Jupiter=1)  # others in 3rd
    assert not y("rajayoga (garga - jupiter lagna, venus 12th)", bad)


def test_gh56_between():
    ok = chart(Venus=3, Sun=4, Moon=5, Mars=6, Mercury=7, Saturn=7, Jupiter=8)
    assert y("rajayoga (garga - jupiter in 8th, venus in 3rd)", ok)
    assert not y(
        "rajayoga (garga - jupiter in 8th, venus in 3rd)",
        chart(Venus=3, Jupiter=8, Sun=10),
    )


# GH 57-58 full Libra config
def test_gh57_libra():
    # Libra asc (6): houses -> Sat Lib 1, Jup Tau 8, Moon Gem 9, Mars Cap 4, Ven Leo 11, Mer/Sun Vir 12
    full = chart(
        asc=6, Saturn=1, Jupiter=8, Moon=9, Mars=4, Venus=11, Mercury=12, Sun=12
    )
    assert y("rajayoga (garga - libra lagna specific)", full)
    assert not y("rajayoga (garga - libra lagna specific)", chart(asc=6, Saturn=1))


def test_gh35_needs_rahu_venus_10th():
    base = dict(Moon=2, Saturn=2, Jupiter=1)
    assert not y("rajayoga (garga - moon/saturn 2nd, jupiter aries)", chart(**base))
    assert y(
        "rajayoga (garga - moon/saturn 2nd, jupiter aries)",
        chart(Rahu=10, Ketu=4, Venus=10, **base),
    )


def test_gh64_shubha():
    assert y("shubha yoga (garga - jiva lagna)", chart(Jupiter=1))
    assert not y(
        "shubha yoga (garga - jiva lagna)", chart(Jupiter=1, Mars=7, Venus=8, Sun=9)
    )


def test_gh33_penury():
    assert y(
        "surya-vyaya daridra yoga (garga)", chart(Venus=1, Mercury=12, Sun=12, Mars=2)
    )
    assert not y(
        "surya-vyaya daridra yoga (garga)", chart(Sun=6, Mars=2)
    )  # old invented rule


def test_kantaka_mars_ketu():
    assert y("kantaka yoga (nadi)", chart(Mars=5, Ketu=5, Rahu=11))
    assert not y("kantaka yoga (nadi)", chart(Jupiter=1, Mars=1, Ketu=9))


def test_bhrigu_dharma_karma_jup_sat():
    assert y("dharma-karmadhipati yoga (bhrigu)", chart(Jupiter=5, Saturn=11))


def test_vahan_no_saturn_cancellation():
    # AK placed so karakamsa = Aries -> 4th = Cancer(3). Moon & Venus in Cancer, Saturn too.
    pl = {
        "Sun": 10,
        "Moon": 95,
        "Mars": 50,
        "Mercury": 200,
        "Jupiter": 230,
        "Venus": 100,
        "Saturn": 105,
        "Rahu": 300,
        "Ketu": 120,
    }
    ctx = {
        "planets": pl,
        "karakas": {"Atmakaraka": "Sun"},
        "charts": {"D9": {"Sun": 10.0}},
    }
    assert V._check_vahan(ctx)


# ---- Branch tests: arishta-bhanga GH 20/21/22/24/25 ----
def rahu_moon(c):
    return V.check_library("arishta yoga (garga - rahu/moon)", c)


def _gh8(**kw):  # Rahu lagna, Moon 9th, Jupiter parked in 3rd (no GH20)
    base = dict(Rahu=1, Ketu=7, Moon=9, Jupiter=3)
    base.update(kw)
    return chart(**base)


def test_bhanga_none():
    assert rahu_moon(_gh8(Saturn=2, Sun=2))["bhanga"] == []


def test_bhanga_gh20_jupiter_kendra():
    assert "GH 20" in rahu_moon(_gh8(Jupiter=10, Saturn=2, Sun=2))["bhanga"]


def test_bhanga_gh22_saturn():
    # Aries asc: 3rd = Gemini (not a qualifying sign) -> no; 6th Virgo no; 1st Aries no.
    assert "GH 22" not in rahu_moon(_gh8(Saturn=3, Sun=2))["bhanga"]
    # Libra asc: Saturn in lagna in Libra qualifies; Rahu in 1 Libra
    c = chart(asc=6, Rahu=1, Ketu=7, Moon=9, Jupiter=3, Saturn=1, Sun=2)
    assert "GH 22" in rahu_moon(c)["bhanga"]


def test_bhanga_gh25_rahu_aries_benefic_aspect():
    # Rahu in Aries lagna, Venus in 7th aspects it; but Moon must be 6/9: use Moon 9
    assert "GH 25" in rahu_moon(_gh8(Venus=7, Saturn=2, Sun=2))["bhanga"]
    assert "GH 25" not in rahu_moon(_gh8(Venus=2, Saturn=2, Sun=2))["bhanga"]


def test_bhanga_gh24_sun_leo_6th():
    # Capricorn asc (9): 6th = Gemini, so use Virgo asc (5): 11th = Cancer; Scorpio asc(7): 6th=Aries.
    c = chart(asc=7, Rahu=1, Ketu=7, Moon=9, Jupiter=3, Sun=6, Mars=12, Saturn=2)
    # Mars in 12th (Libra) aspects 12+7-1=6th? 7th from Libra = Aries -> yes
    assert "GH 24" in rahu_moon(c)["bhanga"]


def test_gh9_mother_flag():
    assert rahu_moon(chart(Rahu=4, Ketu=10, Moon=10))["mother_excepted"] is True
    assert rahu_moon(chart(Rahu=4, Ketu=10, Moon=4))["mother_excepted"] is False


def test_mars_jup_exchange_has_bhanga_field():
    # Mars in Sagittarius (9th), Jupiter in Aries (1st) -> exchange; Jupiter in kendra -> GH20
    r = V.check_library(
        "arishta yoga (garga - mars/jupiter exchange)", chart(Mars=9, Jupiter=1)
    )
    assert r and "GH 20" in r["bhanga"]
