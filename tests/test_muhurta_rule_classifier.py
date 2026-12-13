"""supplement unified classifier (RULES-1.0.0): reference parity, exact
arithmetic, switches and caller facts."""

from __future__ import annotations

import datetime
import json
import math
from fractions import Fraction
from pathlib import Path

import pytest

from astrology.panchanga.muhurta.activity_rules.unified import exact
from astrology.panchanga.muhurta.activity_rules.unified import rule_classifier as rc
from astrology.panchanga.muhurta.activity_rules.unified import rule_windows as w8
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

REF = Path(__file__).resolve().parent / "data" / "muhurta_rules_reference.json"
ARCH = (
    Path(__file__).resolve().parent
    / "data"
    / "muhurta_activity_rules"
    / "rule_examples"
)
KEYS = (
    "status",
    "grade",
    "conditions",
    "notes",
    "variant_statuses",
    "deciding_dimensions",
)


def _ctx(c):
    out = dict(c)
    if "events" in out:
        out["events"] = {k: tuple(v) for k, v in out["events"].items()}
    return out


@pytest.fixture(scope="module")
def ref():
    return json.loads(REF.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sky(ref):
    return Sky(ref["place"], datetime.date(*ref["start"]), ref["days"])


def test_artifact():
    assert rc.VERSION == "RULES-1.0.0"
    assert len(rc.ACTIVITIES) == 59
    # note 62: extended-list texts on by default; note 63: cap 16384
    assert rc.DEFAULT_CFG["include_extended_list_texts"] is True
    assert rc.default_cfg()["include_extended_list_texts"] is True
    assert rc.MAX_COMBINATIONS == 16384
    assert sum(len(a["clauses"]) for a in rc.U["activities"].values()) == 3271
    assert all(rc.DEFAULT_CFG["switches"].values())


def test_reference_parity(ref, sky):
    """rule_classifier == evaluator_rules_base.unified_verdict at every sample."""
    ctxs = [_ctx(c) for c in ref["ctxs"]]
    cfgs = [rc.cfg_with(**c) for c in ref["cfgs"]]
    scanners = {}
    bad = []
    for ci, fi, act, rite, s, want in ref["rows"]:
        sc = scanners.get((ci, fi))
        if sc is None:
            sc = scanners[(ci, fi)] = w8.RuleScanner(sky, "amanta", ctxs[ci], cfgs[fi])
        got = rc.unified_verdict(act, rite, sc.facts(s), ctxs[ci], cfgs[fi])
        got = {k: got.get(k) or None for k in KEYS}
        if got != want:
            bad.append((act, rite, s, got, want))
    assert not bad, bad[:3]
    assert len(ref["rows"]) == 5824


def test_exact_comparisons():
    base = 2461371.2345678
    t = exact.cut_sum(base, 7, 60)
    assert Fraction(t) >= Fraction(base) + Fraction(7, 60)
    assert Fraction(math.nextafter(t, -math.inf)) < Fraction(base) + Fraction(7, 60)
    assert not exact.lt_sum(t, base, 7, 60)
    assert exact.lt_sum(math.nextafter(t, -math.inf), base, 7, 60)
    a, b = 2461371.1, 2461371.6
    c = exact.cut_part(a, b, 7, 15)
    assert not exact.lt_part(c, a, b, 7, 15)
    assert exact.lt_part(math.nextafter(c, -math.inf), a, b, 7, 15)
    assert exact.share_lt((1, 2), (1, 1))
    assert not exact.share_lt((0, 0), (0, 3))


def test_extended_layer_is_switchable():
    ext = [
        c["id"]
        for a in rc.U["activities"].values()
        for c in a["clauses"]
        if c.get("extended")
    ]
    assert ext
    for act in rc.ACTIVITIES:
        for rite in rc.rites(act):
            off = rc.plan(act, rite, False)
            assert not any(c.get("extended") for c in off.allc)


def test_missing_personal_facts_are_conditions(sky):
    """A clause on a caller fact never passes or fails when the fact is
    missing: it shows as a condition ("doable if your details fit")."""
    sc = w8.RuleScanner(sky)
    conds = [
        w
        for act in ("cradling", "dviragamana", "keshanta", "vastu_shanti")
        for w in sc.activity(act)["windows"]
        if w["status"] == "doable" and w["conditions"]
    ]
    assert conds


def test_scan_windows_cover_range(sky):
    sc = w8.RuleScanner(sky)
    for act in rc.ACTIVITIES:
        for rite in rc.rites(act):
            ws = sc.windows(act, rite)
            assert ws[0]["start"] == sky.start_jd
            assert ws[-1]["end"] == sky.end_jd
            for x, y in zip(ws, ws[1:], strict=False):
                assert x["end"] == y["start"]


def test_vivah_is_fully_enumerated():
    """note 63: vivah has 10240 combinations with the extended list on and 5120
    off without caller dates (the day-count reading doubles it once a date
    is given), both under the cap (no 'variant_unenumerated')."""
    for ext, n in ((True, 10240), (False, 5120)):
        cfg = rc.cfg_with(include_extended_list_texts=ext)
        p = rc.plan("vivah", "marriage", ext)
        dims = rc.dimensions(p, {}, cfg)
        k = 1
        for _, o in dims:
            k *= len(o)
        assert k == n


def test_new_final_nodes_exact():
    """dfrac / dpart / nfrac compare exactly at the rational boundary."""
    r, e = 2461371.0734567, 2461371.5612345
    env = rc.Env({}, None, None, {})
    cut = exact.cut_part(r, e, 7, 15)
    below = math.nextafter(cut, -math.inf)
    f = {"day_start": r, "day_end": e, "next_day_start": e + 0.5}
    assert rc.ev(["dpart", "day", 7, 8, 15], dict(f, s=cut), env) is True
    assert rc.ev(["dpart", "day", 7, 8, 15], dict(f, s=below), env) is False
    assert rc.ev(["dfrac", 7, 15], dict(f, s=below), env) is True
    assert rc.ev(["dfrac", 7, 15], dict(f, s=cut), env) is False
    assert rc.ev(["dpart", "night", 0, 1, 15], dict(f, s=e), env) is True
    assert rc.ev(["dfrac", 1, 3], {"s": r}, env) is None
    n = {"nak": "Revati", "nak_start": r, "nak_end": e}
    c30 = exact.cut_part(r, e, 30, 60)
    assert rc.ev(["nfrac", "Revati", 30, 34], dict(n, s=c30), env) is True
    assert (
        rc.ev(["nfrac", "Revati", 30, 34], dict(n, s=math.nextafter(c30, 0)), env)
        is False
    )
    assert rc.ev(["nfrac", "Krittika", 30, 34], dict(n, s=c30), env) is False
    assert (
        rc.ev(["moonhouse", [6, 11]], {"moon": "Virgo", "lagna": "Aries"}, env) is True
    )
    assert rc.ev(["joff", "rashi", [1]], {"moon": "Leo"}, env) is None
    janma = rc.Env({"janma.nakshatra": "Pushya"}, None, None, {})
    assert rc.ev(["joff", "tara", [1, 3]], {"nak": "Hasta"}, janma) is False
    assert rc.ev(["joff", "tara", [6]], {"nak": "Hasta"}, janma) is True


def test_final_example_windows():
    """Every window of the RULES example scans (Bhuj from
    2026-11-21, 2 days, extended list on and off) is reproduced exactly."""
    import importlib.util

    if not ARCH.exists():
        pytest.skip("research directory not on this machine")
    spec = importlib.util.spec_from_file_location(
        "rule_examples",
        Path(__file__).resolve().parents[1]
        / "scripts/muhurta_unified/check_rules_examples.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(ARCH) == 0
