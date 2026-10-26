"""Pass-4 branch tests: Moon paksha, Neechabhanga JP 7.14, Trimurti JP option,
argala family (Rangacharya), Jaimini rajayoga varga/same-planet options,
AK-PK BPHS 39.6, Hari/Hara specific guards."""

from test_raja_batch_c_branches import V, ctx


# ---- pluggable benefic / Moon paksha ----
def test_moon_paksha_default_and_options():
    w = ctx(0, {"Sun": 0, "Moon": 3}, deg={"Sun": 0.0, "Moon": 10.0})  # e=100
    k = ctx(0, {"Sun": 0, "Moon": 6}, deg={"Sun": 0.0, "Moon": 20.0})  # e=200
    a = ctx(0, {"Sun": 0, "Moon": 2}, deg={"Sun": 0.0, "Moon": 0.0})  # e=60
    assert V._is_benefic(w, "Moon") and not V._is_benefic(k, "Moon")
    assert V._is_benefic(a, "Moon") and not V._is_benefic(
        dict(a, moon_nature="ashtami"), "Moon"
    )
    assert V._is_benefic(dict(k, moon_nature="ashtami"), "Moon")
    assert V._is_benefic(dict(k, moon_nature="always"), "Moon")
    assert V._is_benefic(dict(k, benefic_fn=lambda p, c: True), "Saturn")
    assert V._is_malefic_graha(k, "Moon") and not V._is_malefic_graha(k, "Rahu")


def test_moon_paksha_boundaries():
    e0 = ctx(0, {"Sun": 0, "Moon": 0}, deg={"Sun": 5.0, "Moon": 5.0})
    e180 = ctx(0, {"Sun": 0, "Moon": 6}, deg={"Sun": 5.0, "Moon": 5.0})
    assert V._is_benefic(e0, "Moon") and not V._is_benefic(e180, "Moon")


# ---- Neechabhanga JP 7.14 option ----
def test_nb_jp714_option():
    c = ctx(0, {"Sun": 6, "Venus": 1, "Mars": 2, "Saturn": 4})
    assert not V._check_neechabhanga(c) and V._check_neechabhanga(
        c, include_jp_7_14=True
    )
    n = ctx(1, {"Sun": 6, "Venus": 2, "Mars": 3, "Saturn": 5})
    assert not V._check_neechabhanga(n, include_jp_7_14=True)


# ---- Trimurti ----
def test_brahma_trimurti_bphs():
    base = {"Mars": 0, "Jupiter": 3, "Venus": 9, "Mercury": 10}
    assert V._check_brahma_trimurti(ctx(0, base))
    assert not V._check_brahma_trimurti(ctx(0, dict(base, Mercury=11)))


def test_trimurti_waning_moon_not_benefic():
    good = {"Mars": 0, "Jupiter": 3, "Venus": 9, "Moon": 10, "Sun": 0}
    assert V._check_brahma_trimurti(ctx(0, dict(good, Sun=5)))  # e=150 waxing
    assert not V._check_brahma_trimurti(ctx(0, dict(good, Sun=2)))  # e=240 waning


def test_brahma_trimurti_jp():
    c = ctx(2, {"Mercury": 0, "Sun": 3, "Venus": 9, "Mars": 10})
    assert V._check_brahma_trimurti(c, school="jataka_parijata")
    assert not V._check_brahma_trimurti(
        ctx(2, {"Mercury": 0, "Sun": 3, "Venus": 9, "Mars": 11}),
        school="jataka_parijata",
    )


def test_hara_jp_and_bphs():
    c = ctx(0, {"Venus": 0, "Jupiter": 3, "Moon": 8, "Mercury": 7})
    assert V._check_hara(c, school="jataka_parijata")
    assert not V._check_hara(
        ctx(0, {"Venus": 0, "Jupiter": 3, "Moon": 8, "Mercury": 6}),
        school="jataka_parijata",
    )


def test_hari_trimurti():
    # Aries: L2 Venus in Aries; benefics in 2 (Taurus), 12 (Pisces), 8 (Scorpio)
    c = ctx(0, {"Venus": 0, "Jupiter": 1, "Mercury": 11, "Moon": 7, "Sun": 4})
    assert V._check_hari_trimurti(c) and V._check_hari_trimurti(
        c, school="jataka_parijata"
    )
    assert not V._check_hari_trimurti(ctx(0, {"Venus": 0, "Jupiter": 1, "Mercury": 11}))


# ---- Argala ----
def test_argala_formed_primary_obstruction():
    c = ctx(
        0, {"Jupiter": 0, "Mars": 1, "Saturn": 11, "Sun": 3, "Venus": 9, "Mercury": 2}
    )
    f = V._argala_formed(c, "Jupiter")
    assert 2 not in f["primary"]  # 1 vs 1 -> obstructed
    assert 4 not in f["primary"]  # Sun(4th) vs Venus(10th) equal
    c2 = ctx(0, {"Jupiter": 0, "Mars": 1, "Sun": 1, "Saturn": 11})
    assert 2 in V._argala_formed(c2, "Jupiter")["primary"]
    assert 2 not in V._argala_formed(c2, "Jupiter", strict_vacant=True)["primary"]


def test_argala_third_and_trikona():
    c = ctx(0, {"Jupiter": 0, "Sun": 2, "Mars": 2, "Saturn": 2, "Venus": 4})
    f = V._argala_formed(c, "Jupiter")
    assert f["third"] == [3] and f["trikona"] == [5]
    c2 = ctx(0, {"Jupiter": 0, "Venus": 4, "Mercury": 8})
    assert V._argala_formed(c2, "Jupiter")["trikona"] == []
    c3 = ctx(0, {"Jupiter": 0, "Saturn": 4})  # unexalted malefic
    assert V._argala_formed(c3, "Jupiter")["trikona"] == []
    c4 = ctx(6, {"Jupiter": 2, "Saturn": 6}, deg={"Saturn": 20.0})
    assert V._argala_formed(c4, "Jupiter")["trikona"] == [5]


def test_argala_nodes_ignored_and_reverse():
    c = ctx(0, {"Jupiter": 1, "Rahu": 2})
    assert V._argala_formed(c, "Jupiter")["primary"] == []
    c2 = ctx(0, {"Jupiter": 1, "Mars": 0})  # Taurus even; 12th fwd = Aries
    assert 2 in V._argala_formed(c2, "Jupiter", direction=-1)["primary"]


def test_argala_ap_order():
    c = ctx(0, {"Jupiter": 4})  # Leo aspects Aries & Libra
    c["asc_lon"] = None
    assert V._argala_ap_order(c, "Jupiter") == 2
    assert V._argala_ap_order(c, "Rahu") == 0
    c2 = ctx(0, {"Jupiter": 2})  # Gemini aspects dual only
    c2["asc_lon"] = None
    assert V._argala_ap_order(c2, "Jupiter") == 0
    c3 = ctx(0, {"Sun": 4, "Moon": 4})
    c3["asc_lon"] = None  # Moon's dispositor
    assert V._argala_ap_order(c3, "Sun") == 3
    c6 = ctx(0, {"Sun": 7, "Moon": 4})
    c6["asc_lon"] = None
    assert V._argala_ap_order(c6, "Sun") in (3, 4)


def _with_order(monkeypatch, order):
    monkeypatch.setattr(
        type(V), "_argala_ap_order", lambda self, c, p: order if p == "Jupiter" else 0
    )


def test_named_argalas(monkeypatch):
    _with_order(monkeypatch, 4)
    # Jupiter in Aries (movable) with 2,4,11 occupied, 12/10/3 empty
    full = ctx(0, {"Jupiter": 0, "Mercury": 1, "Venus": 3, "Moon": 10})
    assert V._check_poornargala(full)
    assert not V._check_poornargala(ctx(0, {"Jupiter": 0, "Mercury": 1, "Venus": 3}))
    assert V._check_subhargala(full)
    # fixed sign, two primaries
    fx = ctx(0, {"Jupiter": 4, "Mercury": 5, "Venus": 7})
    assert V._check_tripadargala(fx) and not V._check_poornargala(fx)
    # dual sign, one primary
    du = ctx(0, {"Jupiter": 2, "Mercury": 3})
    assert V._check_ardhargala(du) and not V._check_tripadargala(du)
    # Padargala: trikona benefic
    pa = ctx(0, {"Jupiter": 0, "Venus": 4})
    assert V._check_padargala(pa)
    _with_order(monkeypatch, 3)
    assert not V._check_poornargala(full) and V._check_poornargala(full, min_order=3)


def test_argala_rahu_spoils_and_reverse_modes(monkeypatch):
    _with_order(monkeypatch, 4)
    c = ctx(0, {"Jupiter": 0, "Rahu": 0, "Mercury": 1, "Venus": 3, "Moon": 10})
    assert not V._check_poornargala(c) and V._check_poornargala(c, rahu_spoils=False)
    ev = ctx(
        0, {"Jupiter": 1, "Mercury": 0}
    )  # Taurus: forward 2nd empty, reverse 2nd = Aries
    assert (
        V._check_ardhargala(ctx(0, {"Jupiter": 2, "Mercury": 1}), reverse_even="only")
        is False
    )
    assert V._check_subhargala(ev) and not V._check_subhargala(ev, reverse_even="never")


def test_argala_legacy_options():
    bc = {"benefics_cache": ["Jupiter"]}
    assert V._check_subhargala(ctx(0, {"Jupiter": 1}, **bc), school="legacy_lagna")
    assert not V._check_subhargala(ctx(0, {"Jupiter": 5}, **bc), school="legacy_lagna")
    c = ctx(0, {"Sun": 0, "Moon": 1}, deg={"Sun": 29.0, "Moon": 1.0})
    assert V._check_padargala(c, school="legacy_ak")


# ---- Jaimini rajayoga options ----
def test_jaimini_rajayoga_same_planet_and_vargas():
    # Aries lagna; HL in Libra, GL in Capricorn: Leo aspects Aries, Libra, Capricorn? (fixed->movable non-adjacent)
    base = ctx(0, {"Jupiter": 4}, special_lagnas={"HL": 6 * 30 + 15, "GL": 9 * 30 + 15})
    assert V._check_jaimini_rajayoga(base)
    split = ctx(
        0,
        {"Jupiter": 1, "Saturn": 5},
        special_lagnas={"HL": 6 * 30 + 15, "GL": 9 * 30 + 15},
    )
    # Taurus aspects Cancer, Libra, Capricorn; Virgo aspects dual only -> Aries uncovered
    assert not V._check_jaimini_rajayoga(split, same_planet=False)
    split2 = ctx(
        0,
        {"Mars": 7, "Saturn": 1},
        special_lagnas={"HL": 6 * 30 + 15, "GL": 9 * 30 + 15},
    )
    assert V._check_jaimini_rajayoga(split2, same_planet=False)
    assert not V._check_jaimini_rajayoga(split2)
    # BPHS 39.25 vargas: at 15 deg the D9 lagnas are Leo/Aquarius/Taurus, Jupiter D9 Leo -> fails
    assert not V._check_jaimini_rajayoga(base, vargas=("D1", "D9"))
    v = ctx(0, {"Jupiter": 4}, special_lagnas={"HL": 6 * 30 + 1, "GL": 9 * 30 + 1})
    v["asc_lon"] = 1.0  # D9 lagnas Aries/Libra/Capricorn; Jupiter D9 Leo
    assert V._check_jaimini_rajayoga(v, vargas=("D1", "D9"))
    assert not V._check_jaimini_rajayoga(
        v, vargas=("D1", "D9", "D3")
    )  # Jupiter D3 Sagittarius


def test_jaimini_rajayoga_any_mode():
    c = ctx(0, {"Jupiter": 4}, special_lagnas={"HL": 2 * 30 + 15, "GL": 2 * 30 + 15})
    assert not V._check_jaimini_rajayoga(c) and V._check_jaimini_rajayoga(c, mode="any")


# ---- AK-PK BPHS 39.6 ----
def test_akpk_bphs_39_6():
    k = {"Atmakaraka": "Sun", "Putrakaraka": "Mars"}
    c = ctx(0, {"Sun": 0, "Mars": 4, "Jupiter": 6, "Venus": 4}, karakas=k)
    assert V._check_jaimini_ak_pk(c, school="bphs_39_6")
    assert not V._check_jaimini_ak_pk(
        ctx(0, {"Sun": 0, "Mars": 4, "Jupiter": 6}, karakas=k), school="bphs_39_6"
    )
    assert not V._check_jaimini_ak_pk(
        ctx(
            0,
            {"Sun": 0, "Mars": 4},
            karakas={"Atmakaraka": "Sun", "Putrakaraka": "Ghost"},
        )
    )


# ---- Hari / Hara specific guards ----
def test_hari_hara_specific_missing_planets():
    assert not V._check_hari_specific(ctx(0, {"Jupiter": 0}))
    assert not V._check_hara_specific(ctx(0, {"Jupiter": 0}))
    # Aries: L2 Venus in Aries, Venus kendra (1) from itself, L11 Saturn conj Venus
    assert V._check_hari_specific(
        ctx(0, {"Venus": 0, "Saturn": 0}, deg={"Saturn": 15.5})
    )
    # L10 Saturn Aries; L7 Venus Cancer(4th); L9 Jupiter Leo(5th)
    assert V._check_hara_specific(ctx(0, {"Saturn": 0, "Venus": 3, "Jupiter": 4}))
