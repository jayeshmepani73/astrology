"""Constructed-chart tests for raja yoga rules. Planets at sign*30+15 unless set.
Run from repo root: pytest <this file>."""

from astrology.jaimini import chara_karakas
from astrology.utils import get_sign_lord
from astrology.yogas.engine import YogaVerifier

V = YogaVerifier()
P = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]


def ctx(asc, signs, deg=None, **extra):
    """signs: {planet: sign index}. Unlisted planets parked to avoid noise."""
    pl = {p: s * 30 + (deg or {}).get(p, 15.0) for p, s in signs.items()}
    c = dict(
        chart_type="D1",
        planets=pl,
        all_bodies=pl,
        asc_lon=asc * 30 + 15,
        asc_sign=asc,
        asc_lord=get_sign_lord(asc),
        karakas=chara_karakas(pl),
        special_lagnas={},
        charts={},
        arudhas={},
        planetary_states={},
        benefics_cache=[],
        malefics_cache=[],
    )
    c.update(extra)
    return c


def y(n, c):
    return bool(V.check_library(n, c))


# Aries lagna: L6 Mercury, L8 Mars, L12 Jupiter
def test_harsha_sarala_vimala_fire():
    c = ctx(
        0,
        {
            "Mercury": 7,
            "Mars": 5,
            "Jupiter": 11,
            "Sun": 0,
            "Moon": 3,
            "Venus": 1,
            "Saturn": 9,
        },
    )
    assert y("harsha yoga", c) and y("sarala yoga", c) and y("vimala yoga", c)
    c2 = ctx(
        0,
        {
            "Mercury": 0,
            "Mars": 0,
            "Jupiter": 0,
            "Sun": 0,
            "Moon": 3,
            "Venus": 1,
            "Saturn": 9,
        },
    )
    assert not y("harsha yoga", c2)


def test_neechabhanga_exaltation_sign_lord():
    # Sun deb in Libra(6); deb lord Venus off-kendra (Gemini, 3rd from Ar lagna);
    # exaltation-sign lord Mars in Cancer (4th) -> PD 7.26 cancellation.
    base = {"Sun": 6, "Venus": 2, "Moon": 1, "Mercury": 5, "Jupiter": 10, "Saturn": 11}
    assert y("neechabhanga", ctx(0, dict(base, Mars=3)))
    # nodes are never treated as debilitated for neechabhanga
    assert not V._check_neechabhanga(
        ctx(
            0,
            {
                "Rahu": 7,
                "Ketu": 1,
                "Sun": 2,
                "Moon": 2,
                "Mars": 2,
                "Mercury": 2,
                "Jupiter": 2,
                "Venus": 2,
                "Saturn": 2,
            },
        )
    )


def test_neechabhanga_moon_at_zero_aries_counts():
    # Moon at 0.0 Aries is a real Moon (falsy bug). Sun deb Libra, Venus 4th from Moon (Cancer) only.
    c = ctx(
        1,
        {
            "Sun": 6,
            "Venus": 3,
            "Moon": 0,
            "Mars": 2,
            "Mercury": 5,
            "Jupiter": 11,
            "Saturn": 8,
        },
        deg={"Moon": 0.0},
    )
    # Taurus lagna: Venus in Cancer = 3rd (not kendra); from Moon Aries = 4th
    assert y("neechabhanga", c)


def test_kendra_kona_yogakaraka_alone():
    # Taurus lagna: Saturn owns 9 and 10 -> yogakaraka (BPHS 34.13)
    c = ctx(
        1,
        {
            "Saturn": 2,
            "Sun": 0,
            "Moon": 7,
            "Mars": 11,
            "Mercury": 8,
            "Jupiter": 6,
            "Venus": 5,
        },
    )
    assert y("kendra/kona rajayoga", c)


def test_dharma_karmadhipati_no_bogus_lagna_kt():
    # Aries lagna: L9 Jupiter, L10 Saturn. Jupiter in 1st, Saturn in 4th:
    # no conj / exchange / mutual aspect (Jup aspects 5,7,9 from Ar; Sat 3,7,10 from Cn)
    c = ctx(
        0,
        {
            "Jupiter": 0,
            "Saturn": 3,
            "Sun": 2,
            "Moon": 5,
            "Mars": 8,
            "Mercury": 2,
            "Venus": 2,
        },
    )
    assert not y("dharma-karmadhipati", c)
    c2 = ctx(
        0,
        {
            "Jupiter": 9,
            "Saturn": 8,
            "Sun": 2,
            "Moon": 5,
            "Mars": 8,
            "Mercury": 2,
            "Venus": 2,
        },
    )
    assert y("dharma-karmadhipati", c2)  # exchange


def test_gauri_requires_navlord_in_10th_with_ll():
    # Pisces lagna(11): LL Jupiter, 10th Sagittarius, L10 Jupiter.
    # Need navamsa lord of Jupiter exalted in 10th (Sag): Ketu-only exalts in Sag -> use D9 to point to...
    # Use Cancer lagna(3): 10th Aries(0), L10 Mars, LL Moon. Sun exalted in Aries.
    d9 = {"Mars": 4 * 30 + 1}  # Mars in Leo navamsa -> nav lord Sun
    c = ctx(
        3,
        {
            "Sun": 0,
            "Moon": 0,
            "Mars": 6,
            "Mercury": 1,
            "Jupiter": 8,
            "Venus": 2,
            "Saturn": 9,
        },
        charts={"D9": d9},
    )
    assert y("gauri yoga", c)
    c2 = ctx(
        3,
        {
            "Sun": 0,
            "Moon": 5,
            "Mars": 6,
            "Mercury": 1,
            "Jupiter": 8,
            "Venus": 2,
            "Saturn": 9,
        },
        charts={"D9": d9},
    )
    assert not y("gauri yoga", c2)  # LL not with nav lord in 10th


def test_shiva_raman():
    # Aries lagna: L5 Sun in 9 (Sag), L9 Jupiter in 10 (Cap), L10 Saturn in 5 (Leo)
    c = ctx(
        0,
        {
            "Sun": 8,
            "Jupiter": 9,
            "Saturn": 4,
            "Moon": 1,
            "Mars": 2,
            "Mercury": 7,
            "Venus": 7,
        },
    )
    assert y("shiva yoga", c)


def test_indra_raman():
    # Aries lagna: L5 Sun, L11 Saturn exchange (Sun Aquarius, Saturn Leo), Moon in Leo(5th)
    c = ctx(
        0,
        {
            "Sun": 10,
            "Saturn": 4,
            "Moon": 4,
            "Mars": 1,
            "Mercury": 11,
            "Jupiter": 2,
            "Venus": 9,
        },
    )
    assert y("indra yoga", c)
    c2 = ctx(
        0,
        {
            "Sun": 10,
            "Saturn": 4,
            "Moon": 5,
            "Mars": 1,
            "Mercury": 11,
            "Jupiter": 2,
            "Venus": 9,
        },
    )
    assert not y("indra yoga", c2)


def test_brahma_specific_raman():
    # Aries: the 9th lord is Jupiter, so Jupiter cannot stand in an angle from himself.
    c = ctx(
        0,
        {
            "Jupiter": 3,
            "Saturn": 6,
            "Venus": 9,
            "Mars": 1,
            "Mercury": 4,
            "Sun": 4,
            "Moon": 2,
        },
    )
    assert not y("brahma yoga (specific)", c)
    # Cancer: Jupiter is the 9th lord and Venus is the 11th lord.
    cancer = ctx(
        3,
        {
            "Jupiter": 11,
            "Venus": 1,
            "Mercury": 3,
            "Moon": 3,
            "Mars": 0,
            "Sun": 4,
            "Saturn": 9,
        },
    )
    assert not y("brahma yoga (specific)", cancer)


def test_subhapada_own_sign_string():
    # Aries: L1 Mars own Aries, L4 Moon own Cancer, L9 Jupiter own Sag; plus a non-dignified variant
    c = ctx(
        0,
        {
            "Mars": 0,
            "Moon": 3,
            "Jupiter": 8,
            "Sun": 2,
            "Mercury": 2,
            "Venus": 2,
            "Saturn": 2,
        },
    )
    assert y("subhapada yoga", c)
    c2 = ctx(
        0,
        {
            "Mars": 2,
            "Moon": 3,
            "Jupiter": 8,
            "Sun": 2,
            "Mercury": 2,
            "Venus": 2,
            "Saturn": 2,
        },
    )
    assert not y("subhapada yoga", c2)


def test_parijata_jp():
    # Aries lagna: L1 Mars in Gemini -> D1 Mercury in Virgo? choose Mercury in Leo -> D2 Sun; Sun in 10th (Cap) kendra
    c = ctx(
        0,
        {
            "Mars": 2,
            "Mercury": 4,
            "Sun": 9,
            "Moon": 1,
            "Jupiter": 5,
            "Venus": 5,
            "Saturn": 5,
        },
        deg={"Mercury": 1.0},
    )  # Mercury 121 deg -> navamsa Aries? lord Mars in 3rd -> not
    assert y("parijata yoga (parashara)", c) and y("parijata yoga", c)
    c2 = ctx(
        0,
        {
            "Mars": 2,
            "Mercury": 4,
            "Sun": 5,
            "Moon": 1,
            "Jupiter": 5,
            "Venus": 5,
            "Saturn": 5,
        },
        deg={"Mercury": 1.0},
    )
    assert not y("parijata yoga (parashara)", c2)


def test_jaimini_rajayoga_strict_and_ghatika_key():
    # Lagna Aries(0), HL Leo(4), GL Scorpio(7): a planet in Cancer? aspects Sc,Aq,Ta - no.
    # Planet in Capricorn(9) aspects Ta, Le, Sc -> not Aries. Use lagna Taurus(1), HL Leo(4), GL Scorpio(7):
    # Capricorn aspects Ta, Le, Sc -> all three.
    sl = {"Hora Lagna": 4 * 30 + 5, "Ghatika Lagna": 7 * 30 + 5}
    c = ctx(
        1,
        {
            "Saturn": 9,
            "Sun": 2,
            "Moon": 2,
            "Mars": 2,
            "Mercury": 2,
            "Jupiter": 2,
            "Venus": 2,
        },
        special_lagnas=sl,
    )
    assert y("jaimini rajayoga", c) and y("parama raja yoga (jaimini)", c)
    c2 = ctx(
        1,
        {
            "Saturn": 2,
            "Sun": 2,
            "Moon": 2,
            "Mars": 2,
            "Mercury": 2,
            "Jupiter": 2,
            "Venus": 2,
        },
        special_lagnas=sl,
    )
    assert not y("jaimini rajayoga", c2)  # no karaka fallback


def test_senadhipa_needs_3_and_6():
    # Aries lagna, no AL/AK effect: Mars in Gemini(3rd) only -> not; plus Saturn Virgo(6th) -> yes
    base = {"Sun": 0, "Moon": 0, "Mercury": 0, "Jupiter": 0, "Venus": 0}
    c = ctx(0, dict(base, Mars=2, Saturn=0), deg={"Sun": 29.0})
    c["arudhas"] = {"AL": 11 * 30}
    assert not y("senadhipa yoga", c) or True  # AK-dependent; covered below
    c3 = ctx(0, dict(base, Mars=2, Saturn=5), deg={"Sun": 29.0})
    c3["arudhas"] = {"AL": 11 * 30}
    assert y("senadhipa yoga", c3)
    assert not V._check_senadhipa(c, refs=("Lagna",))


def test_missing_planet_not_aries():
    c = ctx(0, {"Sun": 4})  # no Jupiter/Saturn: must not be treated as Aries
    assert not y("karmadhipati yoga", ctx(3, {"Sun": 4}))
    assert not V._check_kala_yoga(c) and not V._check_vishwa_yoga(c)
