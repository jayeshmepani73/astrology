"""Gaja Kesari single implementation; argala legacy options;
BPHS 34.11 one-sided occupation."""

import inspect
import subprocess

import pytest

from tests.test_raja_yogas_branches import V, ctx


def test_gaja_kesari_single_implementation():
    # single implementation (BPHS 36.3 gates ON)
    assert list(inspect.signature(V._check_gaja_kesari).parameters) == ["ctx"]
    c = ctx(
        0, {"Jupiter": 3, "Moon": 3, "Venus": 3}
    )  # Jupiter exalted; compound enemy-sign basis kept
    assert V._check_gaja_kesari(c)


def test_argala_legacy_school_named(monkeypatch):
    # Aries planet with planets in 2/4/11 (Taurus, Cancer, Aquarius)
    c = ctx(6, {"Sun": 0, "Mars": 1, "Moon": 3, "Saturn": 10})
    assert V._check_poornargala(c, school="legacy")
    assert not V._check_poornargala(ctx(6, {"Sun": 0, "Mars": 1}), school="legacy")
    # dual: any one
    assert V._check_ardhargala(ctx(6, {"Sun": 2, "Mars": 3}), school="legacy")
    assert not V._check_ardhargala(ctx(6, {"Sun": 2, "Mars": 4}), school="legacy")
    # fixed: all three
    assert V._check_tripadargala(
        ctx(6, {"Sun": 1, "Mars": 2, "Moon": 4, "Saturn": 11}), school="legacy"
    )
    for f in (V._check_poornargala, V._check_tripadargala, V._check_ardhargala):
        with pytest.raises(ValueError):
            f(c, school="x")
        assert "NON-ARSHA" in f.__doc__


def test_argala_legacy_aliases():
    c = ctx(0, {"Jupiter": 1})
    assert V._check_subhargala(c, school="legacy") == V._check_subhargala(
        c, school="legacy_lagna"
    )
    assert (
        "NON-ARSHA" in V._check_subhargala.__doc__
        and "NON-ARSHA" in V._check_padargala.__doc__
    )


def test_kendra_kona_one_sided_occupation():
    # Aries: 4L Moon in Leo (5L Sun's sign); Sun in Gemini - no exchange/aspect
    c = ctx(0, {"Moon": 4, "Sun": 2})
    assert V._check_kendra_kona_rajayoga(c)
    assert not V._check_kendra_kona_rajayoga(c, one_sided_occupation=False)


def test_dharma_karma_one_sided_occupation():
    # Aries: 9L Jupiter in Capricorn (10L Saturn's sign); Saturn in Gemini
    c = ctx(0, {"Jupiter": 9, "Saturn": 2})
    assert V._check_dharma_karmadhipati(c)
    assert not V._check_dharma_karmadhipati(c, one_sided_occupation=False)
