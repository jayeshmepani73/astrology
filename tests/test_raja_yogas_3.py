"""Branch tests for the remaining raja yoga items (code verdict
'unconfirmed' where no source was found; tests pin the coded tree)."""

from tests.test_raja_yogas_branches import V, ctx


def test_shakra():
    formed = {
        "Sun": 0,
        "Jupiter": 3,
        "Venus": 11,
        "Mercury": 11,
        "Moon": 0,
    }
    assert V._check_shakra_yoga(ctx(2, formed))
    assert not V._check_shakra_yoga(ctx(0, {"Moon": 0, "Venus": 8, "Jupiter": 11}))
    assert not V._check_shakra_yoga(ctx(2, dict(formed, Mercury=0)))
    assert not V._check_shakra_yoga(ctx(0, formed))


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
    r = V._check_venus_node_raja(ctx(0, {"Venus": 0, "Rahu": 5, "Ketu": 11}))
    assert (
        r
        and r["node"] == "Rahu"
        and r["node_house"] == 6
        and r["variant"] == "6th"
        and r["venus_house"] == 1
    )
    r8 = V._check_venus_node_raja(ctx(0, {"Venus": 0, "Ketu": 7, "Rahu": 1}))
    assert (
        r8 and r8["node"] == "Ketu" and r8["node_house"] == 8 and r8["variant"] == "8th"
    )
    assert not V._check_venus_node_raja(ctx(0, {"Venus": 0, "Rahu": 0}))
    assert not V._check_venus_node_raja(ctx(0, {"Venus": 0}))
    assert not V._check_venus_node_raja(ctx(0, {"Venus": 1, "Rahu": 5}))
    assert not V._check_venus_node_raja(ctx(0, {"Venus": 4, "Ketu": 4}))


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
    # Scorpio: 9L Moon, 11L Mercury, 1L Mars, 10L Sun. None is the planet measured from it.
    full = {
        "Moon": 3,
        "Jupiter": 0,
        "Mercury": 4,
        "Venus": 7,
        "Mars": 7,
        "Sun": 4,
        "Saturn": 6,
    }
    assert V._check_brahma_specific(ctx(7, full))["formation"] == "full"
    # Gemini: the ascendant lord is Mercury, so only the 10th-lord branch can carry Mercury.
    gemini = {
        "Saturn": 9,
        "Jupiter": 0,
        "Mars": 0,
        "Mercury": 3,
        "Venus": 3,
        "Sun": 4,
        "Moon": 4,
    }
    assert V._check_brahma_specific(ctx(2, gemini))["formation"] == "full"
    assert not V._check_brahma_specific(ctx(2, dict(gemini, Mercury=1)))
    # Aries and Cancer cannot form the full yoga: the measured planet is the lord.
    aries = {"Jupiter": 2, "Saturn": 0, "Venus": 3, "Mars": 0, "Mercury": 6}
    assert not V._check_brahma_specific(ctx(0, aries))
    assert not V._check_brahma_specific(
        ctx(
            3,
            {
                "Jupiter": 11,
                "Venus": 1,
                "Mercury": 4,
                "Moon": 3,
                "Mars": 7,
                "Sun": 4,
                "Saturn": 9,
            },
        )
    )
    # Virgo: Mercury is both the ascendant lord and the 10th lord.
    virgo = {
        "Venus": 1,
        "Jupiter": 1,
        "Moon": 1,
        "Mercury": 2,
        "Mars": 0,
        "Sun": 4,
        "Saturn": 9,
    }
    assert not V._check_brahma_specific(ctx(5, virgo))
    # Sagittarius: Venus is the 11th lord.
    sag = {
        "Sun": 4,
        "Jupiter": 4,
        "Venus": 6,
        "Mercury": 8,
        "Mars": 0,
        "Moon": 1,
        "Saturn": 9,
    }
    assert not V._check_brahma_specific(ctx(8, sag))
    partial_chart = ctx(
        0,
        {
            "Jupiter": 8,
            "Saturn": 6,
            "Venus": 9,
            "Mars": 0,
            "Mercury": 3,
            "Sun": 4,
            "Moon": 1,
        },
        yoga_options={"brahma_report_partial": True},
    )
    partial = V._check_brahma_specific(partial_chart)
    assert partial["formation"] == "partial" and partial["status"] == "Partial"
    assert partial["limbs"]["Jupiter"] == "self" and partial["limbs"]["Venus"] == "held"


def test_parama_raja_delegates():
    c = ctx(0, {"Jupiter": 4}, special_lagnas={"HL": 6 * 30 + 15, "GL": 9 * 30 + 15})
    assert V._check_parama_raja(c)
    assert not V._check_parama_raja(ctx(0, {"Jupiter": 4}))


def test_jaimini_kemadruma_co_lord_changes_arudha():
    from astrology.yogas.engine import _gh_arudha_sign

    # Scorpio. Mars is alone in Aries. Ketu is in Leo with four planets, so Ketu is the stronger lord.
    # That arudha is Aquarius: one malefic in Pisces and one in Virgo.
    # The Mars-only arudha is Virgo, and those two signs are not an equal pair from Virgo.
    signs = {
        "Mars": 0,
        "Ketu": 4,
        "Moon": 4,
        "Mercury": 4,
        "Jupiter": 4,
        "Venus": 4,
        "Sun": 11,
        "Saturn": 5,
        "Rahu": 3,
    }
    chart = ctx(7, signs)
    assert V._get_arudha_lagna(chart) == _gh_arudha_sign(chart, 1) == 10
    formed = V._check_jaimini_kemadruma(chart)
    assert formed["reference"] == "arudha" and formed["co_lord_mode"] == "stronger"
    assert formed["arudha_sign"] == 10
    primary = ctx(7, signs, yoga_options={"co_lord_mode": "primary"})
    assert V._get_arudha_lagna(primary) == 5
    assert not V._check_jaimini_kemadruma(primary)


def test_trimurti_name_is_not_a_yoga():
    c = ctx(0, {"Jupiter": 1, "Venus": 8, "Mercury": 10})
    assert not V.check_library("trimurti yoga", c)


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
