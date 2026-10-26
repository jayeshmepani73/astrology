"""Strength test for yogas: Shadbala pinda vs BPHS 27.32-33 minimums."""

import ast
from pathlib import Path

from astrology.yogas.engine import YogaVerifier

ROOT = Path(__file__).resolve().parents[1]
V = YogaVerifier()


def ctx(planets, opts=None):
    return {"planets": planets, "asc_sign": 0, "yoga_options": opts or {}}


def test_shadbala_above_minimum_is_strong():
    c = ctx({"Jupiter": 100.0}, {"shadbala_virupas": {"Jupiter": 400.0}})  # min 390
    assert V._is_strong("Jupiter", c) is True
    assert c["_bd_strength_basis"]["Jupiter"] == "shadbala_bphs_27_32_33"


def test_shadbala_below_minimum_not_strong_even_if_exalted():
    # Jupiter exalted in Cancer, but pinda below 390
    c = ctx({"Jupiter": 95.0}, {"shadbala_virupas": {"Jupiter": 380.0}})
    assert V._is_strong("Jupiter", c) is False


def test_debilitated_but_shadbala_strong():
    c = ctx({"Jupiter": 275.0}, {"shadbala_virupas": {"Jupiter": 500.0}})
    assert V._is_strong("Jupiter", c) is True


def test_dignity_fallback_is_flagged():
    c = ctx({"Jupiter": 95.0})
    assert V._is_strong("Jupiter", c) is True
    assert c["_bd_strength_basis"]["Jupiter"] == "dignity_fallback"


def test_dignity_mode_option():
    c = ctx(
        {"Jupiter": 275.0},
        {"shadbala_virupas": {"Jupiter": 500.0}, "strength_mode": "dignity"},
    )
    assert V._is_strong("Jupiter", c) is False


def test_zero_degree_aries_longitude():
    c = ctx({"Sun": 0.0}, {"shadbala_virupas": {"Sun": 400.0}})
    assert V._is_strong("Sun", c) is True


def _calls_pass_options(path):
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
    calls = [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "verify_chart"
    ]
    assert calls
    return all(any(k.arg == "yoga_options" for k in c.keywords) for c in calls)


def test_main_passes_shadbala_to_every_verify_chart():
    assert _calls_pass_options("main.py")


def test_chart_generation_passes_shadbala_to_every_verify_chart():
    assert _calls_pass_options("astrology/chart_generation.py")
