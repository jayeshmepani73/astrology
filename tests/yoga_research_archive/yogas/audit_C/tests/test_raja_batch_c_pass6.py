"""Pass-6: PD 7.27 reference (q20), PD 7.30, neechabhanga formation vs
cancellation and the lift option; q17 enemy sign; q19 node graha drishti."""
import pytest
from test_raja_batch_c_branches import V, ctx
from astrology.horoscope import aspects as A

N = V._check_neechabhanga
# Sun debilitated in Libra: debilitation lord Venus, exaltation lord Mars.

def test_pd727_lagna_default_both_lords():
    c = ctx(0, {"Sun": 6, "Venus": 3, "Mars": 9})
    r = N(c, mode="cancellation")["Sun"]
    assert "PD7.27[lagna]" in r and "PD7.26/7.29=JP7.13" in r
    one = ctx(0, {"Sun": 6, "Venus": 3, "Mars": 1})
    assert "PD7.27[lagna]" not in N(one, mode="cancellation")["Sun"]

def test_pd727_mutual_option():
    c = ctx(0, {"Sun": 6, "Venus": 1, "Mars": 4})   # Leo is 4th from Taurus
    assert not N(c) and N(c, mode="cancellation") == {}
    assert N(c, pd727_reference="mutual")
    assert N(c, mode="cancellation", pd727_reference="mutual") == {"Sun": ["PD7.27[mutual]"]}

def test_pd727_lagna_or_moon_option():
    c = ctx(0, {"Sun": 6, "Venus": 1, "Mars": 4, "Moon": 1})
    assert "PD7.27[lagna_or_moon]" in N(c, mode="cancellation", pd727_reference="lagna_or_moon")["Sun"]
    assert not any(x.startswith("PD7.27") for x in N(c, mode="cancellation")["Sun"])

def test_pd727_bad_reference():
    with pytest.raises(ValueError):
        N(ctx(0, {"Sun": 6, "Venus": 3, "Mars": 9}), pd727_reference="moon")

def test_pd730_option():
    c = ctx(0, {"Sun": 6, "Venus": 3, "Mars": 1})
    assert "PD7.30" not in N(c, mode="cancellation")["Sun"]
    assert "PD7.30" in N(c, mode="cancellation", include_pd_7_30=True)["Sun"]
    none = ctx(0, {"Sun": 6, "Venus": 1, "Mars": 2})
    assert N(none, mode="cancellation", include_pd_7_30=True) == {}

def test_formation_vs_cancellation_modes():
    c = ctx(0, {"Sun": 6, "Venus": 3, "Mars": 1})
    assert N(c) is True and N(c, mode="formation") is True
    assert set(N(c, mode="cancellation")) == {"Sun"}
    assert N(ctx(0, {"Sun": 5}), mode="cancellation") == {}       # not debilitated
    with pytest.raises(ValueError):
        N(c, mode="both")

def test_lift_option_gaja_kesari():
    # Jupiter debilitated in Capricorn; Moon in Cancer (kendra from Lagna) cancels
    # it (exaltation lord of Jupiter = Moon). Jupiter is 7th from Moon.
    c = ctx(0, {"Jupiter": 9, "Moon": 3})
    assert V._is_neecha_bhanga(c, "Jupiter")
    assert not V._check_gaja_kesari(c)
    assert V._check_gaja_kesari(dict(c, neechabhanga_lifts_debility=True))
    assert V._is_debilitated(c, "Jupiter") and not V._is_debilitated(dict(c, neechabhanga_lifts_debility=True), "Jupiter")

def test_lift_respects_neechabhanga_opts():
    # Sun in Libra, Venus Taurus, Mars Leo: cancelled only under the "mutual" reading
    c = ctx(0, {"Sun": 6, "Venus": 1, "Mars": 4}, neechabhanga_lifts_debility=True)
    assert V._is_debilitated(c, "Sun")
    assert not V._is_debilitated(dict(c, neechabhanga_opts={"pd727_reference": "mutual"}), "Sun")

# ---- q17 enemy sign ----
def test_enemy_sign_compound_default_vs_natural():
    c = ctx(0, {"Sun": 10, "Saturn": 11})       # Saturn natural enemy, temporal friend
    assert not V._enemy_sign(c, "Sun")
    assert V._enemy_sign(dict(c, friendship_basis="natural"), "Sun")
    m = ctx(0, {"Sun": 2, "Mercury": 2})        # Mercury natural neutral, temporal enemy
    assert V._enemy_sign(m, "Sun") and not V._enemy_sign(dict(m, friendship_basis="natural"), "Sun")

def test_enemy_sign_exclusions():
    assert not V._enemy_sign(ctx(0, {"Mars": 0}), "Mars")          # own sign
    assert not V._enemy_sign(ctx(0, {"Rahu": 10, "Saturn": 0}), "Rahu")
    with pytest.raises(ValueError):
        V._enemy_sign(ctx(0, {"Sun": 10}, friendship_basis="x"), "Sun")

def test_gaja_kesari_bphs_36_3_option():
    c = ctx(0, {"Jupiter": 1, "Moon": 1, "Venus": 1})   # Jupiter in Venus's sign, Venus conjunct
    assert V._check_gaja_kesari(c)
    assert not V._check_gaja_kesari(c, bphs_36_3_gates=True)
    comb = ctx(0, {"Jupiter": 3, "Moon": 3}, planetary_states={"Jupiter": {"is_combust": True}})
    assert V._check_gaja_kesari(comb) and not V._check_gaja_kesari(comb, bphs_36_3_gates=True)

# ---- q19 node graha drishti ----
def test_nodes_no_graha_drishti_by_default():
    assert A.get_graha_drishti_houses("Rahu") == [] and A.get_graha_drishti_houses("Ketu") == []
    pl = {"Rahu": 0.0, "Ketu": 240.0, "Sun": 120.0}  # Sun 5th from Rahu, 9th from Ketu
    assert A.get_aspects_to_planet("Sun", pl) == []
    assert set(A.get_aspects_to_planet("Sun", pl, node_mode="5_7_9")) == {"Rahu", "Ketu"}
    assert A.get_aspects_to_planet("Sun", pl, node_mode="7_only") == []
    assert A.get_aspects_to_house(5, 0, pl) == []
    assert A.get_aspects_to_house(5, 0, pl, node_mode="5_7_9") == ["Rahu", "Ketu"]

def test_node_modes_and_ketu_option():
    assert A.get_graha_drishti_houses("Rahu", "jyotistattva_full") == [5, 7, 9, 12]
    assert A.get_graha_drishti_houses("Ketu", "5_7_9", ketu_aspects=False) == []
    assert A.get_graha_drishti_houses("Mars") == [4, 7, 8]
    with pytest.raises(ValueError):
        A.get_graha_drishti_houses("Rahu", "bogus")

def test_node_module_default_switch(monkeypatch):
    monkeypatch.setattr(A, "NODE_GRAHA_DRISHTI", "5_7_9")
    assert A.get_graha_drishti_houses("Rahu") == [5, 7, 9]
