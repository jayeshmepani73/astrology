"""Matchmaking engine: ruleset cases, exhaustive parity digest and edge cases."""

from __future__ import annotations

import collections
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import pytest

from astrology.matchmaking import (
    DEFAULT_CONFIG,
    evaluate,
    evaluate_single,
    person_from_chart,
    resolve_config,
)
from astrology.matchmaking.engine import CANCELLATION_KEYS_WITH

CASES = json.loads(
    (Path(__file__).parent / "data" / "matchmaking" / "cases.json").read_text(
        encoding="utf-8"
    )
)
CANCELLATION_PINNED = set(CANCELLATION_KEYS_WITH) | {"BHAKOOT_PARIHARA_SCHEME"}
# sha256 over every boy-pada x girl-pada pair (default variants, both modes),
# numbers serialised as exact rationals; produced by the ruleset reference engine.
EXHAUSTIVE_DIGEST = "2d99f5ba38faaff559ec8f71bd99a920e01f60570c7606fb63af50dcd81d5c0c"


def canon(x):
    if isinstance(x, bool) or x is None or isinstance(x, str):
        return x
    if isinstance(x, int | float | Fraction):
        return str(Fraction(x))
    if isinstance(x, dict):
        return {str(k): canon(v) for k, v in x.items()}
    if isinstance(x, list | tuple | set):
        return [canon(v) for v in x]
    raise TypeError(type(x))


def all_pairs():
    for bn in range(1, 28):
        for bp in range(1, 5):
            for gn in range(1, 28):
                for gp in range(1, 5):
                    yield {"nakshatra": bn, "pada": bp}, {"nakshatra": gn, "pada": gp}


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_ruleset_case(case):
    got = evaluate(case["boy"], case["girl"], case["config_overrides"])
    assert canon(got) == canon(case["result"])
    if "single_config_variant" in case:
        single = evaluate_single(case["boy"], case["girl"], case["config_overrides"])
        assert canon(single) == canon(case["single_config_variant"])


def test_every_case_pinning_a_cancellation_has_a_single_variant():
    for case in CASES:
        pins = CANCELLATION_PINNED & set(case["config_overrides"])
        assert bool(pins) == ("single_config_variant" in case)


def test_exhaustive_parity_digest():
    h = hashlib.sha256()
    for boy, girl in all_pairs():
        r = evaluate(boy, girl, {})
        h.update(json.dumps(canon(r), sort_keys=True, ensure_ascii=False).encode())
    assert h.hexdigest() == EXHAUSTIVE_DIGEST


def test_mode_difference_counts():
    diff = collections.Counter()
    restored_differs = 0
    for boy, girl in all_pairs():
        r = evaluate(boy, girl, {})
        for name, s in r["systems"].items():
            if s["verdict_differs"]:
                diff[name] += 1
        a = r["systems"]["ashtakoota"]["with_cancellations"]["computed_value"]
        if isinstance(a, dict) and a["restored_total"] != a["raw_total"]:
            restored_differs += 1
    assert dict(diff) == {"ashtakoota": 3193, "dashakoota": 803}
    assert restored_differs == 4448


def test_points_are_exact_rationals():
    r = evaluate_single(
        {"nakshatra": 3, "pada": 2},
        {"nakshatra": 19, "pada": 2},
        {"MODE": "ASHTAKOOTA"},
    )
    v = r["ashtakoota"]["computed_value"]
    for key in ("raw_total", "adjusted_total", "restored_total"):
        assert type(v[key]) is Fraction
    assert all(type(p) is Fraction for p in v["kootas"].values())
    assert sum(v["kootas"].values()) == v["raw_total"]


def test_half_points_are_not_rounded():
    seen = set()
    for boy, girl in all_pairs():
        r = evaluate_single(boy, girl, {"MODE": "ASHTAKOOTA"})
        v = r["ashtakoota"]["computed_value"]
        if isinstance(v, dict):
            seen.add(v["raw_total"].denominator)
    assert seen == {1, 2}


def test_d3_yoni_symmetric_higher_value():
    # Krittika (Mesha yoni) with Ashvini (Ashva yoni), both orientations
    for boy, girl in (((3, 2), (1, 1)), ((1, 1), (3, 2))):
        r = evaluate_single(
            {"nakshatra": boy[0], "pada": boy[1]},
            {"nakshatra": girl[0], "pada": girl[1]},
            {"MODE": "ASHTAKOOTA"},
        )
        assert r["ashtakoota"]["computed_value"]["kootas"]["yoni"] == 3


def test_d2_graha_maitri_default_is_verse():
    assert DEFAULT_CONFIG["GRAHA_MAITRI_SCHEME"] == "DAIVAJNA_MANOHARA"


def test_without_mode_has_no_cancellations():
    for boy, girl in list(all_pairs())[::97]:
        r = evaluate(boy, girl, {})
        wo = r["systems"]["ashtakoota"]["without_cancellations"]["computed_value"]
        if isinstance(wo, dict):
            assert wo["overrides"] == []
        dk = r["systems"]["dashakoota"]["without_cancellations"]["computed_value"]
        assert dk["overrides"] == []


@pytest.mark.parametrize(
    "cfg",
    [
        {"NO_SUCH_OPTION": True},
        {"GRAHA_MAITRI_SCHEME": "OTHER"},
        {"NADI_GODAVARI_SOUTH": 1},
        {"DK_STREE_DEERGHA": True},
        {"GANA_CANCELLATIONS": ["UNKNOWN"]},
        {"KUJA_REFERENCES": "LAGNA"},
        {"PM_BHUTA_SCHEME": "SARVASIDDHI_XXI_49"},
    ],
)
def test_invalid_config_raises(cfg):
    with pytest.raises(ValueError):
        resolve_config(cfg)
    with pytest.raises(ValueError):
        evaluate({"nakshatra": 1, "pada": 1}, {"nakshatra": 2, "pada": 1}, cfg)


@pytest.mark.parametrize(
    ("boy", "status"),
    [
        ({"nakshatra": 0, "pada": 1}, "boy_bad_nakshatra"),
        ({"nakshatra": True, "pada": 1}, "boy_bad_nakshatra"),
        ({"nakshatra": 1, "pada": 5}, "boy_bad_pada"),
        ({"nakshatra": 1.0, "pada": 1}, "boy_bad_nakshatra"),
        ({"pada": 1}, "boy_missing_star"),
        ({"nakshatra": 3, "pada": 1, "rashi": 2}, "boy_rashi_inconsistent"),
    ],
)
def test_invalid_person(boy, status):
    r = evaluate(boy, {"nakshatra": 1, "pada": 1})
    assert r == {"overall": r["overall"]}
    assert r["overall"]["status"] == status
    assert r["overall"]["valid"] is False


def test_modern_vashya_is_reported_unsupported():
    r = evaluate_single(
        {"nakshatra": 1, "pada": 1},
        {"nakshatra": 5, "pada": 1},
        {"MODE": "ASHTAKOOTA", "VASHYA_SCHEME": "MODERN_SPLIT"},
    )
    assert r["ashtakoota"]["status"] == "ak_config_unsupported_vashya"
    assert r["ashtakoota"]["valid"] is False


def test_person_from_chart_boundaries_and_kuja():
    span = Fraction(360, 27)
    # last instant of Krittika pada 1 (Mesha) vs first instant of pada 2 (Vrishabha)
    p = person_from_chart({"Moon": float(2 * span + span / 4) - 1e-9})
    assert (p["nakshatra"], p["pada"]) == (3, 1)
    p = person_from_chart({"Moon": 30.0})
    assert (p["nakshatra"], p["pada"]) == (3, 2)
    p = person_from_chart(
        {"Moon": 10.0, "Mars": 215.0, "Venus": 100.0, "Jupiter": 219.0},
        asc_lon=95.0,
        benefic_aspect_on_mars=False,
    )
    assert p["kuja"] == {
        "mars_sign": "Vrischika",
        "house_from_moon": 8,
        "conj_moon": False,
        "house_from_lagna": 5,
        "house_from_venus": 5,
        "conj_jupiter": True,
        "benefic_aspect": False,
    }
    r = evaluate(p, person_from_chart({"Moon": 200.0}), {"MODE": "KUJA"})
    assert r["systems"]["kuja"]["with_cancellations"]["valid"] is False


def test_person_from_chart_requires_moon():
    with pytest.raises(ValueError):
        person_from_chart({"Mars": 1.0})
