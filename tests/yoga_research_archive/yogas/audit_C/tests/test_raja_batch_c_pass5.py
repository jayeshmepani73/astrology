"""Pass-5 branch tests for the remaining batch C items (code verdict
'unconfirmed' where no source was found; tests pin the coded tree)."""

from test_raja_batch_c_branches import V, ctx


def test_shakra():
    assert V._check_shakra_yoga(ctx(0, {"Moon": 0, "Venus": 8, "Jupiter": 11}))
    assert not V._check_shakra_yoga(ctx(0, {"Moon": 0, "Venus": 8, "Jupiter": 10}))
    assert not V._check_shakra_yoga(ctx(0, {"Moon": 0, "Venus": 7, "Jupiter": 10}))
    assert not V._check_shakra_yoga(ctx(0, {"Venus": 8}))


def test_narayana_angular():
    assert V._check_narayana_angular(ctx(0, {"Mercury": 0, "Jupiter": 3, "Venus": 6}))
    assert not V._check_narayana_angular(
        ctx(0, {"Mercury": 0, "Jupiter": 3, "Venus": 1})
    )
    assert not V._check_narayana_angular(ctx(0, {"Mercury": 0, "Jupiter": 3}))


def test_karmadhipati():
    assert V._check_karmadhipati(ctx(0, {"Saturn": 3}))
    assert not V._check_karmadhipati(ctx(0, {"Saturn": 1}))
    assert not V._check_karmadhipati(ctx(0, {"Sun": 3}))


def test_subhapada():
    ok = {"Mars": 0, "Moon": 1, "Jupiter": 8}
    assert V._check_subhapada(ctx(0, ok))
    assert not V._check_subhapada(ctx(0, dict(ok, Jupiter=9)))
    assert not V._check_subhapada(ctx(0, {"Mars": 0, "Moon": 1}))


def test_venus_node():
    r = V._check_venus_node_raja(ctx(0, {"Venus": 0, "Rahu": 0}))
    assert r and r["node"] == "Rahu" and r["venus_house"] == 1
    assert V._check_venus_node_raja(ctx(0, {"Venus": 4, "Ketu": 4}))["node"] == "Ketu"
    assert not V._check_venus_node_raja(ctx(0, {"Venus": 0}))
    assert not V._check_venus_node_raja(ctx(0, {"Venus": 1, "Rahu": 1}))


def test_sthira_rashi_garga():
    ok = {"Saturn": 5, "Moon": 5, "Mars": 9, "Rahu": 10, "Jupiter": 4}
    assert V._check_sthira_rashi_raja(ctx(0, ok))
    assert not V._check_sthira_rashi_raja(ctx(0, dict(ok, Jupiter=3)))
    assert not V._check_sthira_rashi_raja(
        ctx(0, {k: v for k, v in ok.items() if k != "Rahu"})
    )


def test_indra():
    ok = {"Sun": 10, "Saturn": 4, "Moon": 4}
    assert V._check_indra_yoga(ctx(0, ok))
    assert not V._check_indra_yoga(ctx(0, dict(ok, Moon=3)))
    assert not V._check_indra_yoga(ctx(0, dict(ok, Saturn=5)))


def test_shiva():
    ok = {"Sun": 8, "Jupiter": 9, "Saturn": 4}
    assert V._check_shiva_yoga_raj(ctx(0, ok))
    assert not V._check_shiva_yoga_raj(ctx(0, dict(ok, Saturn=5)))


def test_brahma_specific():
    ok = {"Jupiter": 2, "Saturn": 0, "Venus": 3, "Mars": 0, "Mercury": 6}
    assert V._check_brahma_specific(ctx(0, ok))
    assert V._check_brahma_specific(
        ctx(0, dict(ok, Mars=5, Mercury=9))
    )  # Mercury via L10 branch
    assert not V._check_brahma_specific(ctx(0, dict(ok, Mercury=1)))
    assert not V._check_brahma_specific(ctx(0, dict(ok, Venus=1)))


def test_parama_raja_delegates():
    c = ctx(0, {"Jupiter": 4}, special_lagnas={"HL": 6 * 30 + 15, "GL": 9 * 30 + 15})
    assert V._check_parama_raja(c)
    assert not V._check_parama_raja(ctx(0, {"Jupiter": 4}))


def test_trimurti_2_9_11():
    assert V._check_trimurti_yoga(ctx(0, {"Jupiter": 1, "Venus": 8, "Mercury": 10}))
    assert not V._check_trimurti_yoga(ctx(0, {"Jupiter": 1, "Venus": 8, "Mercury": 9}))


def test_karaka_pairs():
    for fn, a, b in (
        (V._check_jaimini_ak_amk, "Atmakaraka", "Amatyakaraka"),
        (V._check_jaimini_ak_dk, "Atmakaraka", "Darakaraka"),
        (V._check_jaimini_amk_pk, "Amatyakaraka", "Putrakaraka"),
    ):
        k = {a: "Sun", b: "Mars"}
        assert fn(ctx(0, {"Sun": 0, "Mars": 0}, karakas=k))
        assert not fn(ctx(0, {"Sun": 0, "Mars": 1}, karakas=k))
        assert not fn(ctx(0, {"Sun": 0}, karakas=k))


def test_parivartana_dead():
    assert V._check_parivartana("Maha Parivartana", ctx(0, {"Mars": 1, "Venus": 0}))
    d = ctx(0, {"Mars": 5, "Mercury": 0})
    assert V._check_parivartana("Dainya", d) and not V._check_parivartana("Maha", d)
    k = ctx(0, {"Mercury": 0, "Mars": 2})
    assert V._check_parivartana("Khala", k)
    assert not V._check_parivartana("Parivartana", ctx(0, {"Mars": 0, "Venus": 1}))


def test_manipravala_dead():
    assert V._check_manipravala(ctx(0, {"Sun": 1, "Moon": 2, "Mars": 3}))
    assert not V._check_manipravala(ctx(0, {"Sun": 1, "Mars": 3}))


def test_prasiddhi_dead():
    assert V._check_prasiddhi(ctx(0, {"Jupiter": 3, "Sun": 3}))
    assert not V._check_prasiddhi(ctx(0, {"Jupiter": 3, "Sun": 4}))


def test_rajabhanga_dead():
    assert V._check_rajabhanga(ctx(0, {"Saturn": 0}))  # L10/L11 debilitated
    assert V._check_rajabhanga(ctx(0, {"Saturn": 5}))  # L11 in 6th
    assert not V._check_rajabhanga(ctx(0, {"Saturn": 9}))


def test_agni_marutha_dead_zero_longitude():
    assert V._check_agni_marutha(ctx(0, {"Mars": 0, "Saturn": 0}, deg={"Mars": 0.0}))
    assert not V._check_agni_marutha(ctx(0, {"Mars": 0, "Saturn": 1}))
    assert not V._check_agni_marutha(ctx(0, {"Mars": 0}))
