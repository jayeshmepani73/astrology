"""Branch tests for batch C decision trees (one test per branch/option)."""

import ast
import pathlib

import pytest

from astrology.jaimini import chara_karakas
from astrology.utils import get_sign_lord
from astrology.yogas.engine import YogaVerifier

V = YogaVerifier()


def ctx(asc, signs, deg=None, **extra):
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


# ---------- Viparita (Harsha) ----------
def test_harsha_malefic_option():
    base = {"Mercury": 7, "Mars": 1, "Sun": 0, "Moon": 3, "Jupiter": 4, "Venus": 10}
    assert V._check_viparita_named(
        6, ctx(0, dict(base, Saturn=5)), require_malefic_on_bhava=True
    )
    c = ctx(0, dict(base, Saturn=2))
    assert V._check_viparita_named(6, c)
    assert not V._check_viparita_named(6, c, require_malefic_on_bhava=True)


# ---------- Neechabhanga branches (Sun debilitated in Libra) ----------
N = V._check_neechabhanga


def test_nb_r1_from_moon():
    assert N(ctx(1, {"Sun": 6, "Venus": 2, "Moon": 5}))


def test_nb_none():
    assert not N(ctx(1, {"Sun": 6, "Venus": 2}))


def test_nb_r2_exaltation_lord_lagna():
    assert N(ctx(1, {"Sun": 6, "Venus": 2, "Mars": 4}))


def test_nb_r3_mutual_removed():  # red-team C-1: PD 7.27 "kendre", not "mutual"
    assert not N(ctx(0, {"Sun": 6, "Venus": 1, "Mars": 4}))


def test_nb_r4_pd728_option():  # red-team C-2: labelled option, off by default
    c = ctx(1, {"Sun": 6, "Venus": 0})
    assert not N(c) and N(c, include_pd_7_28_aspect=True)


def test_nb_opt_exalted_here():
    c = ctx(1, {"Sun": 6, "Venus": 2, "Saturn": 4})
    assert not N(c) and N(c, include_exalted_here_variant=True)


def test_nb_opt_self_in_kendra():
    c = ctx(3, {"Sun": 6, "Venus": 1})
    assert not N(c) and N(c, include_self_in_kendra=True)


# ---------- Kendra-kona (Aries lagna) ----------
import functools

# pre-C27 relation set; one-sided occupation (BPHS 34.11) tested in pass7
K = functools.partial(V._check_kendra_kona_rajayoga, one_sided_occupation=False)
KB = {
    "Mars": 1,
    "Sun": 2,
    "Moon": 5,
    "Venus": 11,
    "Saturn": 10,
    "Jupiter": 0,
    "Mercury": 0,
}


def test_kk_baseline_false():
    assert not K(ctx(0, KB))


def test_kk_placement_branch_and_option():
    c = ctx(0, dict(KB, Sun=3))
    assert not K(c) and K(c, use_placement=True)  # red-team C-5: option, off


def test_kk_conjunction():
    assert K(ctx(0, dict(KB, Moon=2)), use_placement=False)


def test_kk_exchange():
    assert K(ctx(0, dict(KB, Sun=3, Moon=4)), use_placement=False)


def test_kk_mutual_aspect():
    assert K(ctx(0, dict(KB, Saturn=8)), use_placement=False)


def test_kk_34_15_exclusion_and_option():
    c = ctx(0, dict(KB, Jupiter=5))  # L9/L12 Jupiter with L4 Moon in Virgo
    assert not K(c, use_placement=False)
    assert K(c, evil_houses=(6, 8), use_placement=False)


# ---------- Dharma-karmadhipati ----------
D = V._check_dharma_karmadhipati


def test_dk_same_planet():
    assert D(ctx(1, {"Saturn": 2}))


def test_dk_conjunction():
    assert D(ctx(0, {"Jupiter": 2, "Saturn": 2}))


def test_dk_mutual_aspect():
    assert D(ctx(0, {"Jupiter": 0, "Saturn": 6}))


def test_dk_missing_planet():
    assert not D(ctx(0, {"Jupiter": 0}))


# ---------- Gauri alternate ----------
def test_gauri_alternate():
    assert not V._check_gauri(
        ctx(0, {"Jupiter": 3, "Moon": 1}), school="raman_alternate"
    )
    assert V._check_gauri(ctx(0, {"Jupiter": 3, "Moon": 3}), school="raman_alternate")


# ---------- Parijata (JP 7.156) ----------
P = V._check_parijata_classic


def test_parijata_navamsa_lord_branch():
    c = ctx(
        0,
        {
            "Mars": 2,
            "Mercury": 4,
            "Sun": 5,
            "Saturn": 6,
            "Moon": 1,
            "Jupiter": 1,
            "Venus": 1,
        },
        charts={"D9": {"Mercury": 9 * 30 + 1}},
    )
    assert P(c, navamsa_of="D1") and not P(c)  # JP 7.156 Sastri: navamsa of D2


def test_parijata_navamsa_of_d2_default():
    c = ctx(
        0,
        {
            "Mars": 2,
            "Mercury": 4,
            "Sun": 5,
            "Saturn": 6,
            "Moon": 1,
            "Jupiter": 1,
            "Venus": 1,
        },
        charts={"D9": {"Sun": 9 * 30 + 1}},
    )
    assert P(c)


def test_parijata_exalted_branch():
    c = ctx(
        2,
        {
            "Mercury": 1,
            "Venus": 8,
            "Jupiter": 3,
            "Sun": 4,
            "Moon": 4,
            "Mars": 4,
            "Saturn": 4,
        },
        charts={"D9": {"Venus": 2 * 30 + 1}},
    )
    assert P(c)


def test_parijata_own_sign_option():
    c = ctx(
        2,
        {
            "Mercury": 1,
            "Venus": 9,
            "Saturn": 9,
            "Sun": 4,
            "Moon": 4,
            "Mars": 4,
            "Jupiter": 4,
        },
        charts={"D9": {"Venus": 2 * 30 + 1}},
    )
    assert not P(c) and P(c, allow_own_sign=True)


# ---------- Jaimini rajayoga modes ----------
def test_jaimini_any_mode_and_occupation():
    sl = {"Hora Lagna": 5 * 30 + 1, "Ghati Lagna": 8 * 30 + 1}  # Virgo, Sag
    c = ctx(
        1,
        {
            "Saturn": 9,
            "Sun": 0,
            "Moon": 0,
            "Mars": 0,
            "Mercury": 0,
            "Jupiter": 0,
            "Venus": 0,
        },
        special_lagnas=sl,
    )
    assert not V._check_jaimini_rajayoga(c)  # Cap aspects Ta only
    assert V._check_jaimini_rajayoga(c, mode="any")
    sl2 = {
        "Hora Lagna": 4 * 30 + 1,
        "Ghati Lagna": 9 * 30 + 1,
    }  # Leo, Cap (Saturn sits in GL)
    c2 = ctx(
        1,
        {
            "Saturn": 9,
            "Sun": 0,
            "Moon": 0,
            "Mars": 0,
            "Mercury": 0,
            "Jupiter": 0,
            "Venus": 0,
        },
        special_lagnas=sl2,
    )
    assert not V._check_jaimini_rajayoga(c2)
    # occupation option: Cap planet covers Ta, Le (aspect) + Cap (occupation)
    assert V._check_jaimini_rajayoga(c2, occupation_counts=True)


# ---------- Senadhipa JUS alternate ----------
def test_senadhipa_jus_or():
    c = ctx(
        0,
        {
            "Mars": 0,
            "Venus": 6,
            "Saturn": 2,
            "Sun": 0,
            "Moon": 0,
            "Mercury": 0,
            "Jupiter": 0,
        },
    )
    assert not V._check_senadhipa(c, refs=("Lagna",))
    assert V._check_senadhipa(c, refs=("L1",), need_both=False)


# ---------- Rajalakshana (dead method) ----------
def test_rajalakshana_raman_and_jaimini():
    c = ctx(
        0,
        {
            "Jupiter": 0,
            "Venus": 3,
            "Mercury": 6,
            "Moon": 9,
            "Sun": 1,
            "Mars": 0,
            "Saturn": 1,
        },
    )
    assert V._check_rajalakshana(c)
    c2 = ctx(
        0,
        {
            "Mars": 0,
            "Jupiter": 1,
            "Venus": 3,
            "Mercury": 4,
            "Moon": 4,
            "Sun": 8,
            "Saturn": 8,
        },
    )
    assert not V._check_rajalakshana(c2) and V._check_rajalakshana(c2, school="jaimini")


# ---------- main.py wiring ----------
def test_main_passes_special_lagnas_to_d1():
    tree = ast.parse(pathlib.Path("main.py").read_text())
    ok = False
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "verify_chart":
            kw = {k.arg: k.value for k in n.keywords}
            if (
                isinstance(kw.get("chart_type"), ast.Constant)
                and kw["chart_type"].value == "D1"
            ):
                ok = "special_lagnas" in kw
    assert ok


def test_verify_chart_end_to_end_special_lagnas():
    W = YogaVerifier("tests/data/yogas_merged_comprehensive.json")
    pl = {
        "Saturn": 285.0,
        "Sun": 75.0,
        "Moon": 75.0,
        "Mars": 75.0,
        "Mercury": 75.0,
        "Jupiter": 75.0,
        "Venus": 75.0,
    }

    def f(**k):
        return {y["name"] for y in W.verify_chart(pl, 45.0, **k)}

    with_sl = f(special_lagnas={"Hora Lagna": 125.0, "Ghati Lagna": 215.0})
    assert {"Jaimini Rajayoga", "Parama Raja Yoga (Jaimini)"} <= with_sl
    assert "Jaimini Rajayoga" not in f()


# ---------- Viparita, Uttara Kalamrita 4.22 option ----------
def test_viparita_uk_branches():
    # Aries lagna: L6 Mercury, L8 Mars, L12 Jupiter.
    # Mercury in Sagittarius? need L6 in 8/12: Mercury in Pisces(12th) with Jupiter (L12) conj -> related.
    # Jupiter in Pisces is 12th = own house for L12 -> Jupiter itself not qualifying, but Mercury does.
    base = {
        "Mercury": 11,
        "Jupiter": 11,
        "Mars": 2,
        "Sun": 4,
        "Moon": 4,
        "Venus": 4,
        "Saturn": 4,
    }
    c = ctx(0, base)
    assert V._check_viparita_named(6, c, school="uttara_kalamrita")
    # no relation with another dusthana lord -> False
    assert not V._check_viparita_named(
        6, ctx(0, dict(base, Jupiter=3)), school="uttara_kalamrita"
    )
    # related to an outside planet (Venus joins) -> False
    assert not V._check_viparita_named(
        6, ctx(0, dict(base, Venus=11)), school="uttara_kalamrita"
    )
    # L6 in 6th (own house) excluded under UK, allowed under PD
    c6 = ctx(0, dict(base, Mercury=5, Jupiter=5))
    assert not V._check_viparita_named(
        6, c6, school="uttara_kalamrita"
    ) and V._check_viparita_named(6, c6)
