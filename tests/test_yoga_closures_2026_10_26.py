"""Source closures from the 2026-10-26 review of the remaining 45.

Six definitions keep their formation and take a corrected source.
Five take a rewritten formation. The other 34 stay inactive.
"""

import json
from pathlib import Path

from astrology.jaimini import chara_karakas
from astrology.yogas.engine import UNSOURCED_RULES, YogaVerifier
from tests.test_raja_yogas_branches import V, ctx

DB = (
    Path(__file__).resolve().parents[1]
    / "astrology/yogas/yogas_merged_comprehensive.json"
)
COPY = (
    Path(__file__).resolve().parents[1] / "tests/data/yogas_merged_comprehensive.json"
)

HOLD = "settled classical source"
CLOSED = (
    "Guru-Chandra Yoga",
    "Gurumangala Yoga",
    "Dharma-Karma Yoga",
    "Jaimini Rajayoga (AK-AmK)",
    "Jaimini Rajayoga (AK-DK)",
    "Jaimini Rajayoga (AmK-PK)",
    "Ashta Lakshmi Yoga",
    "Ardhargala",
    "Tripadargala",
    "Poornargala",
    "Shakra Yoga",
)


def _order(monkeypatch):
    monkeypatch.setattr(
        type(V),
        "_argala_ap_order",
        lambda self, _ctx, planet: 4 if planet == "Jupiter" else 0,
    )


def test_catalogs_stay_identical_and_hold_thirty_four():
    assert DB.read_bytes() == COPY.read_bytes()
    rows = json.loads(DB.read_text(encoding="utf-8"))["yogas"]
    assert len(rows) == 228
    by_name = {row["name"]: row for row in rows}
    assert len(UNSOURCED_RULES) == 34
    for name in CLOSED:
        row = by_name[name]
        assert row["evaluation"] == "evaluated"
        assert name.strip().lower() not in UNSOURCED_RULES
        for field in ("description", "rule"):
            assert HOLD not in row[field]
    assert "Dharma-Karma Yoga (Kashyapa)" not in by_name
    assert "jivatma yoga" in UNSOURCED_RULES
    held = by_name["Jivatma Yoga"]
    assert held["evaluation"] == "not evaluated (no primary source)"
    assert HOLD in held["description"]


def test_guru_chandra_is_conjunction_or_fifth_ninth():
    assert V._check_guru_chandra(ctx(0, {"Jupiter": 0, "Moon": 0}))
    assert V._check_guru_chandra(ctx(0, {"Jupiter": 1, "Moon": 5}))  # Taurus / Virgo
    assert V._check_guru_chandra(ctx(0, {"Jupiter": 0, "Moon": 4}))
    assert V._check_guru_chandra(ctx(0, {"Jupiter": 0, "Moon": 8}))
    assert not V._check_guru_chandra(ctx(0, {"Jupiter": 0, "Moon": 6}))
    assert not V._check_guru_chandra(ctx(0, {"Jupiter": 0, "Moon": 3}))
    assert not V._check_guru_chandra(ctx(0, {"Jupiter": 0, "Moon": 9}))
    # Phase of the Moon is not a formation test.
    assert V._check_guru_chandra(ctx(0, {"Sun": 6, "Jupiter": 0, "Moon": 0}))


def test_gurumangala_is_conjunction_or_seventh_only():
    assert (
        V._check_gurumangala(ctx(0, {"Jupiter": 0, "Mars": 0}))["link"] == "Conjunction"
    )
    assert V._check_gurumangala(ctx(0, {"Jupiter": 0, "Mars": 6}))["link"] == "Seventh"
    assert not V._check_gurumangala(ctx(0, {"Jupiter": 0, "Mars": 3}))  # Mars 4th
    assert not V._check_gurumangala(ctx(0, {"Jupiter": 0, "Mars": 7}))  # Mars 8th
    assert not V._check_gurumangala(ctx(0, {"Jupiter": 0, "Mars": 4}))  # Jupiter 5th
    assert not V._check_gurumangala(ctx(0, {"Jupiter": 0, "Mars": 8}))  # Jupiter 9th
    assert not V._check_gurumangala(ctx(0, {"Jupiter": 0}))


def test_dharma_karma_is_conjunction_and_keeps_the_old_name():
    formed = V._check_kashyapa_dharma_karma(ctx(0, {"Saturn": 2, "Jupiter": 2}))
    assert formed and formed["is_formed"]
    assert "Kashyapa" not in formed["note"]
    assert not V._check_kashyapa_dharma_karma(ctx(0, {"Saturn": 2, "Jupiter": 8}))
    assert not V._check_kashyapa_dharma_karma(ctx(0, {"Saturn": 2}))
    assert V.check_library("dharma-karma yoga", ctx(0, {"Saturn": 2, "Jupiter": 2}))
    assert V.check_library(
        "dharma-karma yoga (kashyapa)", ctx(0, {"Saturn": 2, "Jupiter": 2})
    )
    assert not V.check_library("dharma-karma yoga", ctx(0, {"Saturn": 2, "Jupiter": 8}))


def test_jaimini_pairs_use_sign_aspect_not_graha_aspect():
    planets = {
        "Sun": 10.0,
        "Moon": 40.0,
        "Mars": 70.0,
        "Mercury": 100.0,
        "Jupiter": 130.0,
        "Venus": 160.0,
        "Saturn": 190.0,
    }
    karakas = chara_karakas(planets)
    for key in ("Atmakaraka", "Amatyakaraka", "Putrakaraka", "Darakaraka"):
        assert key in karakas
    assert "Rahu" not in karakas.values()

    pairs = (
        (V._check_jaimini_ak_amk, "Atmakaraka", "Amatyakaraka"),
        (V._check_jaimini_ak_dk, "Atmakaraka", "Darakaraka"),
        (V._check_jaimini_amk_pk, "Amatyakaraka", "Putrakaraka"),
    )
    for fn, first, second in pairs:
        karaka = {first: "Sun", second: "Mars"}
        assert fn(ctx(0, {"Sun": 2, "Mars": 5}, karakas=karaka))  # dual aspects dual
        assert fn(ctx(0, {"Sun": 0, "Mars": 4}, karakas=karaka))  # Aries aspects Leo
        assert not fn(ctx(0, {"Sun": 0, "Mars": 3}, karakas=karaka))  # two movable
        assert not fn(ctx(0, {"Sun": 0, "Mars": 1}, karakas=karaka))  # adjacent
        assert not fn(ctx(0, {"Sun": 0}, karakas=karaka))


def test_ashta_lakshmi_requires_strong_angular_jupiter():
    # Aries: Rahu in Virgo (6th), Jupiter exalted in Cancer (4th).
    assert V._check_ashta_lakshmi(ctx(0, {"Rahu": 5, "Jupiter": 3, "Ketu": 11}))
    # Angular but not strong, and no strength total.
    assert not V._check_ashta_lakshmi(ctx(0, {"Rahu": 5, "Jupiter": 6}))
    # Debilitated Jupiter in the 10th.
    assert not V._check_ashta_lakshmi(ctx(0, {"Rahu": 5, "Jupiter": 9}))
    # Strong by a supplied total even in a neutral angle.
    strong = ctx(
        0,
        {"Rahu": 5, "Jupiter": 6},
        yoga_options={"shadbala_virupas": {"Jupiter": 400}},
    )
    assert V._check_ashta_lakshmi(strong)
    short = ctx(
        0,
        {"Rahu": 5, "Jupiter": 3},
        yoga_options={"shadbala_virupas": {"Jupiter": 100}},
    )
    assert not V._check_ashta_lakshmi(short)
    # Not a kendra.
    assert not V._check_ashta_lakshmi(ctx(0, {"Rahu": 5, "Jupiter": 4}))
    # Rule 120 chart.
    assert not V._check_ashta_lakshmi(
        ctx(1, {"Sun": 1, "Saturn": 1, "Moon": 7, "Jupiter": 5})
    )


def test_shakra_is_the_yogavali_chart_and_not_indra():
    formed = {"Sun": 0, "Jupiter": 3, "Venus": 11, "Mercury": 11, "Moon": 4}
    assert V._check_shakra_yoga(ctx(2, formed))["is_formed"]
    assert not V._check_indra_yoga(ctx(2, formed))
    assert not V._check_shakra_yoga(ctx(2, dict(formed, Mercury=0)))
    assert not V._check_shakra_yoga(ctx(0, formed))
    assert not V._check_shakra_yoga(ctx(0, {"Moon": 0, "Venus": 8, "Jupiter": 11}))


def test_argala_grades_promote_and_legacy_stays(monkeypatch):
    _order(monkeypatch)
    one = ctx(0, {"Jupiter": 2, "Mercury": 3})
    assert V._check_ardhargala(one)
    assert not V._check_tripadargala(one) and not V._check_poornargala(one)

    two = ctx(0, {"Jupiter": 2, "Mercury": 3, "Venus": 5})
    assert V._check_tripadargala(two)
    assert not V._check_ardhargala(two) and not V._check_poornargala(two)

    three = ctx(0, {"Jupiter": 2, "Mercury": 3, "Venus": 5, "Moon": 0})
    assert V._check_poornargala(three)
    assert not V._check_tripadargala(three) and not V._check_ardhargala(three)

    fixed_three = ctx(0, {"Jupiter": 4, "Mercury": 5, "Venus": 7, "Moon": 2})
    assert V._check_poornargala(fixed_three)
    assert not V._check_tripadargala(fixed_three)

    movable_two = ctx(0, {"Jupiter": 0, "Mercury": 1, "Venus": 3})
    assert (
        not V._check_poornargala(movable_two)
        and not V._check_tripadargala(movable_two)
        and not V._check_ardhargala(movable_two)
    )
    # Padargala is not swallowed by the three names.
    assert V._check_padargala(ctx(0, {"Jupiter": 0, "Venus": 4}))
    assert V._check_ardhargala(ctx(6, {"Sun": 2, "Mars": 3}), school="legacy")


def test_closed_names_are_reported_without_the_experimental_gate():
    verifier = YogaVerifier(str(DB))
    rows = verifier.verify_chart(
        {
            "Sun": 10.0,
            "Moon": 15.0,
            "Mars": 70.0,
            "Mercury": 100.0,
            "Jupiter": 16.0,
            "Venus": 160.0,
            "Saturn": 200.0,
            "Rahu": 190.0,
            "Ketu": 10.0,
        },
        15.0,
    )
    names = {row["name"] for row in rows}
    assert "Guru-Chandra Yoga" in names
    hit = next(row for row in rows if row["name"] == "Guru-Chandra Yoga")
    assert hit["status"] != "Experimental"
    assert HOLD not in hit["description"]
    skipped = {item["name"] for item in verifier.not_evaluated}
    assert "Jivatma Yoga" in skipped
    assert "Guru-Chandra Yoga" not in skipped
    assert "Shakra Yoga" not in skipped
