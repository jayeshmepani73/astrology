"""Constructed-chart tests for Nabhasa and Subha yogas.

Charts use Aries Lagna (asc_sign=0); house h == sign h-1. Longitudes are the
middle of the sign (15 deg) so no boundary effects apply.
"""

import pytest

from astrology.yogas.engine import YogaVerifier

P = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def chart(**houses):
    planets = {p: (houses[p] - 1) * 30 + 15.0 for p in P}
    planets.update({k: v for k, v in houses.items() if k in ("Rahu", "Ketu")})
    return {"asc_sign": 0, "planets": planets}


def from_houses(*hs):
    return chart(**dict(zip(P, hs, strict=False)))


V = YogaVerifier()


def y(name, c):
    return bool(V.check_library(name, c))


# --- Dispatch fixes (were always False) -------------------------------------
def test_kuta_dispatch():
    assert y("kuta yoga", from_houses(4, 5, 6, 7, 8, 9, 10))


def test_veena_dispatch():
    # 7 signs, no prior Nabhasa: houses 1,2,3,5,6,8,9 (not 7 consecutive, not 6-alternate)
    assert y("veena yoga", from_houses(1, 2, 3, 5, 6, 8, 9))


def test_shoola_nabhasa_dispatch():
    # 3 signs 1,2,6 -> no Ashraya/Dala/Akriti
    assert y("shoola yoga (nabhasa)", from_houses(1, 1, 2, 2, 6, 6, 6))


def test_vajra_parashara_dispatch_matches_vajra():
    c = from_houses(10, 1, 4, 7, 1, 7, 4)  # malefics 4/10, benefics 1/7 (Moon waxing)
    assert y("vajra", c) and y("vajra yoga (parashara)", c)


# --- Akriti: all houses of the pattern must be occupied ----------------------
def test_gada_needs_both_kendras():
    assert y("gada", from_houses(1, 1, 1, 4, 4, 4, 4))
    assert not y("gada", from_houses(1, 1, 1, 1, 1, 1, 1))  # that is Gola


def test_gola_reachable():
    # Vapi needs all four Apoklimas (BJ 12.5), so all seven in one Apoklima is Gola
    assert y("gola", from_houses(3, 3, 3, 3, 3, 3, 3)) and not y(
        "vapi", from_houses(3, 3, 3, 3, 3, 3, 3)
    )
    # all in Lagna used to fire Sakata/Gada as well; Gola must now be the only one
    c = from_houses(1, 1, 1, 1, 1, 1, 1)
    assert not y("sakata", c) and not y("gada", c) and y("gola", c)


def test_kamala_all_four_kendras():
    assert y("kamala", from_houses(1, 4, 7, 10, 1, 4, 7))
    assert not y("kamala", from_houses(1, 4, 7, 1, 1, 4, 7))  # 10th empty


def test_yupa_all_four_houses():
    assert y("yupa", from_houses(1, 2, 3, 4, 1, 2, 3))
    assert not y("yupa", from_houses(1, 1, 4, 4, 1, 4, 1))  # that is Gada


def test_nauka_all_seven():
    assert y("nauka", from_houses(1, 2, 3, 4, 5, 6, 7))
    assert not y("nauka", from_houses(1, 2, 3, 4, 5, 6, 6))


def test_ardhachandra_all_eight_starts():
    for start in (2, 3, 5, 6, 8, 9, 11, 12):
        hs = [((start - 1 + i) % 12) + 1 for i in range(7)]
        assert y("ardhachandra", from_houses(*hs)), start
    assert not y("ardhachandra", from_houses(1, 2, 3, 4, 5, 6, 7))


def test_chakra_not_samudra():
    assert y("chakra", from_houses(1, 3, 5, 7, 9, 11, 1))
    assert not y("chakra", from_houses(2, 4, 6, 8, 10, 12, 2))
    assert y("samudra", from_houses(2, 4, 6, 8, 10, 12, 2))
    assert not y("samudra", from_houses(2, 4, 6, 8, 10, 10, 2))


def test_sringataka_hala_vihaga_sakata_equality():
    assert y("sringataka", from_houses(1, 5, 9, 1, 5, 9, 1))
    assert not y("sringataka", from_houses(1, 5, 1, 1, 5, 5, 1))
    assert y("hala", from_houses(2, 6, 10, 2, 6, 10, 2))
    assert not y("hala", from_houses(2, 6, 2, 2, 6, 6, 2))
    assert y("vihaga", from_houses(4, 10, 4, 10, 4, 10, 4))
    assert not y("vihaga", from_houses(4, 4, 4, 4, 4, 4, 4))
    assert y("sakata", from_houses(1, 7, 1, 7, 1, 7, 1))


# --- Vajra / Yava: all planets in place --------------------------------------
def test_vajra_requires_all_planets():
    # Moon (benefic) in 5th used to be ignored
    assert not y("vajra", from_houses(4, 5, 10, 7, 1, 7, 4))


def test_yava_counts_moon():
    assert y("yava", from_houses(1, 4, 7, 10, 4, 10, 1))
    assert not y("yava", from_houses(1, 5, 7, 10, 4, 10, 1))  # Moon outside


# --- Mala / Sarpa ------------------------------------------------------------
def test_maala_three_distinct_kendras():
    # 3 benefics in one Kendra is not Mala
    assert not y("maala", from_houses(2, 1, 3, 1, 1, 6, 9))
    assert y(
        "maala", from_houses(12, 2, 3, 1, 4, 7, 9)
    )  # Mercury 1, Jupiter 4, Venus 7
    assert not y("maala", from_houses(12, 1, 3, 4, 7, 6, 9))  # Moon left out (q05)


def test_sarpa_three_kendras_no_nodes():
    c = from_houses(1, 2, 4, 3, 5, 6, 7)
    assert y("sarpa", c)
    c1 = from_houses(1, 2, 3, 3, 5, 6, 8)  # one malefic in kendra only
    c1["planets"]["Rahu"] = 105.0
    c1["planets"]["Ketu"] = 285.0
    assert not y("sarpa", c1)


# --- Sankhya precedence ------------------------------------------------------
def test_sankhya_suppressed_by_prior():
    c = from_houses(1, 2, 3, 4, 1, 2, 3)  # Yupa, 4 signs
    assert y("yupa", c) and not y("kedara yoga", c)
    c = from_houses(1, 4, 7, 10, 1, 4, 7)  # Kamala + Rajju, 4 signs
    assert not y("kedara yoga", c)


def test_kedara_pasha_yuga_when_free():
    assert y("kedara yoga", from_houses(1, 3, 6, 8, 1, 3, 6))
    assert y("pasha yoga", from_houses(1, 3, 6, 8, 9, 3, 6))
    assert y("yuga yoga", from_houses(1, 2, 1, 2, 1, 2, 1))  # 2 signs, no Akriti


# --- Subha -------------------------------------------------------------------
def test_subha_bphs_36_1():
    assert y("subha yoga", from_houses(12, 1, 3, 3, 3, 3, 3))  # waxing Moon in Lagna
    assert y("subha yoga", from_houses(3, 3, 3, 12, 3, 2, 3))  # Venus 2, Mercury 12
    assert not y("subha yoga", from_houses(3, 2, 3, 3, 3, 3, 3))  # only 2nd


def test_vapi_all_four_of_one_group():
    assert y("vapi", from_houses(2, 5, 8, 11, 2, 5, 8))
    assert y("vapi", from_houses(3, 6, 9, 12, 3, 6, 9))
    assert not y("vapi", from_houses(2, 3, 6, 8, 2, 3, 6))  # mixed groups
    assert not y(
        "vapi", from_houses(2, 5, 2, 5, 2, 5, 2)
    )  # default: all four needed (BJ 12.5)


# --- BPHS 3.11 benefic classification branches -------------------------------
import astrology.yogas.engine as eng


def test_subha_waning_moon_is_krura():
    # Moon in Lagna, Sun in 3rd: elongation 300 deg -> waning -> krura
    assert not y("subha yoga", from_houses(3, 1, 3, 3, 3, 3, 3))


def test_subha_mercury_with_malefic_is_krura():
    assert not y("subha yoga", from_houses(1, 3, 3, 1, 3, 3, 3))  # Mercury with Sun
    assert y("subha yoga", from_houses(3, 3, 3, 1, 3, 3, 3))  # Mercury alone


def test_subha_mercury_with_node_is_krura():
    c = from_houses(3, 3, 3, 1, 3, 3, 3)
    c["planets"]["Rahu"] = 20.0
    assert not y("subha yoga", c)


def test_static_mode_restores_fixed_lists(monkeypatch):
    monkeypatch.setattr(eng, "BENEFIC_CLASSIFICATION", "static")
    assert y("subha yoga", from_houses(3, 1, 3, 3, 3, 3, 3))


def test_maala_waning_moon_not_benefic():
    # same as Mala chart but Sun in 2nd -> Moon waning -> Moon is krura in a kendra
    assert not y("maala", from_houses(2, 1, 3, 4, 7, 6, 9))


def test_states_do_not_change_nabhasa_or_subha():
    # No text qualifies Nabhasa/Subha by retrograde, combustion or debility.
    c = from_houses(12, 2, 3, 1, 4, 7, 9)
    c["planets"]["Moon"] = 15.0  # waxing Moon in Lagna for Subha
    c["planetary_states"] = {p: {"is_retrograde": True, "is_combust": True} for p in P}
    assert y("maala", c) and y("subha yoga", c)


# --- Moon nature options (research/moon_paksha/report.md) --------------------
def _moon_chart(elong):
    """Moon alone in Lagna (Aries 15); Sun placed at Moon - elong."""
    c = from_houses(3, 1, 3, 3, 3, 3, 3)
    c["planets"]["Sun"] = (15.0 - elong) % 360
    return c


@pytest.mark.parametrize(
    "e,exp", [(0.0, True), (179.9, True), (180.0, False), (359.9, False)]
)
def test_paksha_default_edges(e, exp):
    assert y("subha yoga", _moon_chart(e)) is exp


@pytest.mark.parametrize(
    "edge,e,exp",
    [
        ("half_moon", 89.9, False),
        ("half_moon", 90.0, True),
        ("half_moon", 269.9, True),
        ("half_moon", 270.0, False),
        ("tithi_start", 84.0, True),
        ("tithi_start", 83.9, False),
        ("tithi_start", 263.9, True),
        ("tithi_start", 264.0, False),
    ],
)
def test_ashtami_option(monkeypatch, edge, e, exp):
    monkeypatch.setattr(eng, "MOON_NATURE_RULE", "ashtami")
    monkeypatch.setattr(eng, "MOON_ASHTAMI_EDGE", edge)
    assert y("subha yoga", _moon_chart(e)) is exp


def test_benefic_association_override(monkeypatch):
    c = _moon_chart(300.0)  # waning
    c["planets"]["Jupiter"] = 255.0  # Sagittarius: Moon (Aries) is Jupiter's 5th
    assert not y("subha yoga", c)
    monkeypatch.setattr(eng, "MOON_BENEFIC_ASSOCIATION_OVERRIDE", True)
    assert y("subha yoga", c)


def test_raman_no_moon_dala_only(monkeypatch):
    monkeypatch.setattr(eng, "BENEFIC_CLASSIFICATION", "raman_no_moon")
    # Mala with Moon as one of three benefic kendras fails without the Moon
    assert not y("maala", from_houses(12, 1, 3, 4, 7, 6, 9))
    # Subha still counts a waxing Moon
    assert y("subha yoga", from_houses(12, 1, 3, 3, 3, 3, 3))


def test_akriti_subset_option(monkeypatch):
    c = from_houses(1, 1, 1, 1, 1, 1, 4)  # only 2 of 4 kendras
    assert not y("kamala", c)
    monkeypatch.setattr(eng, "AKRITI_OCCUPANCY", "subset")
    assert y("kamala", c)


# --- Ashraya suppression (BJ 12.12, Saravali 21.7), off by default -----------
def test_ashraya_suppression_default_bj_12_12():
    c = from_houses(1, 1, 7, 7, 1, 7, 1)  # movable signs only, also Sakata (1/7)
    assert y("sakata", c) and not y("rajju", c)


def test_ashraya_precedence_none(monkeypatch):
    monkeypatch.setattr(eng, "NABHASA_PRECEDENCE", "none")
    assert y("rajju", from_houses(1, 1, 7, 7, 1, 7, 1))


def test_ashraya_suppression_on(monkeypatch):
    monkeypatch.setattr(eng, "ASHRAYA_SUPPRESSED_BY_DALA_AKRITI", True)
    assert not y("rajju", from_houses(1, 1, 7, 7, 1, 7, 1))  # Sakata coexists
    assert y("rajju", from_houses(1, 4, 1, 4, 1, 4, 10))  # 1/4/10: no Dala/Akriti
    assert y(
        "musala", from_houses(2, 2, 8, 8, 2, 8, 2)
    )  # 2/8 only: not Vapi (all four needed)


# --- q01 Bhattotpala precedence ---------------------------------------------
def test_bhattotpala_gola_over_ashraya(monkeypatch):
    c = from_houses(1, 1, 1, 1, 1, 1, 1)  # Aries only: Rajju + Gola
    assert y("rajju", c) and y("gola", c)
    monkeypatch.setattr(eng, "NABHASA_PRECEDENCE", "bhattotpala")
    assert not y("rajju", c) and y("gola", c)


def test_bhattotpala_ashraya_over_kedara(monkeypatch):
    c = from_houses(1, 4, 1, 4, 1, 4, 10)  # movable 1/4/10 only; 3 signs (Sula)
    assert y("rajju", c) and y("shoola yoga (nabhasa)", c)
    monkeypatch.setattr(eng, "NABHASA_PRECEDENCE", "bhattotpala")
    assert y("rajju", c) and not y("shoola yoga (nabhasa)", c)


# --- q03 mixed Subha/Asubha ----------------------------------------------------
def test_subha_asubha_mixed_flag(monkeypatch):
    c = from_houses(1, 3, 3, 3, 1, 3, 3)  # Sun and Jupiter in Lagna
    assert y("subha yoga", c) and y("asubha yoga", c)
    assert c.get("yoga_flags", {}).get("subha yoga", {}).get("mixed") is True
    monkeypatch.setattr(eng, "SUBHA_EXCLUSIVE", True)
    assert not y("subha yoga", c)


def test_asubha_bphs_36_1():
    assert y("asubha yoga", from_houses(3, 3, 1, 3, 3, 3, 3))  # Mars in Lagna alone
    assert y("asubha yoga", from_houses(2, 3, 12, 3, 3, 3, 3))  # Sun 2nd, Mars 12th
    assert not y("asubha yoga", from_houses(2, 3, 3, 3, 3, 3, 3))
    c = from_houses(3, 3, 3, 3, 3, 3, 3)
    c["planets"]["Rahu"] = 15.0  # node in Lagna
    assert y("asubha yoga", c)


# --- Vapi options -----------------------------------------------------------
def test_vapi_options(monkeypatch):
    c = from_houses(2, 5, 2, 5, 2, 5, 2)
    monkeypatch.setattr(eng, "VAPI_REQUIRE_ALL_FOUR", True)
    assert not y("vapi", c)
    monkeypatch.setattr(eng, "VAPI_REQUIRE_ALL_FOUR", False)
    monkeypatch.setattr(eng, "VAPI_RULE", "literal_bphs")
    assert y("vapi", from_houses(2, 3, 6, 8, 2, 3, 6))
    assert not y("vapi", from_houses(1, 3, 6, 8, 2, 3, 6))


# --- Dala options -----------------------------------------------------------
def test_dala_moon_paksha_option(monkeypatch):
    monkeypatch.setattr(eng, "DALA_MOON", "paksha")
    assert y("maala", from_houses(12, 1, 3, 4, 7, 6, 9))


def test_dala_four_kendras_option(monkeypatch):
    c = from_houses(12, 2, 3, 1, 4, 7, 9)  # benefics in 3 kendras
    monkeypatch.setattr(eng, "DALA_KENDRAS", 4)
    assert not y("maala", c)
    # Saravali 21.18 four-kendra option counts the (waxing) Moon as a benefic
    assert y("maala", from_houses(9, 10, 3, 1, 4, 7, 6))
    # waning Moon is a malefic in a kendra: no Maala
    assert not y("maala", from_houses(11, 10, 3, 1, 4, 7, 6))


def test_dala_three_kendras_default_still_excludes_moon():
    assert eng.DALA_KENDRAS == 3 and eng.DALA_MOON == "exclude"
    # Moon alone in the 4th kendra does not count; three benefic kendras suffice
    assert y("maala", from_houses(9, 10, 3, 1, 4, 7, 6))


def test_vapi_default_requires_all_four():
    assert eng.VAPI_REQUIRE_ALL_FOUR is True
    assert not y("vapi", from_houses(2, 5, 2, 5, 2, 5, 2))  # only 2 of 4 panapharas
    assert y("vapi", from_houses(2, 5, 8, 11, 2, 5, 8))  # all four panapharas
    assert y("vapi", from_houses(3, 6, 9, 12, 3, 6, 9))  # all four apoklimas


def test_vapi_saravali_subset_option(monkeypatch):
    monkeypatch.setattr(eng, "VAPI_REQUIRE_ALL_FOUR", False)
    assert y("vapi", from_houses(2, 5, 2, 5, 2, 5, 2))
