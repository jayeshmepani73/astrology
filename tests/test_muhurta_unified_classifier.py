"""Tests for the unified muhurta classifier and the exact window scanner."""

import datetime
import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

from astrology.panchanga.muhurta.activity_rules.unified import classifier as uc
from astrology.panchanga.muhurta.activity_rules.unified import sky as usky
from astrology.panchanga.muhurta.activity_rules.unified import windows as uw

ROOT = Path(__file__).resolve().parents[1]
BHUJ = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata"}


@pytest.fixture(scope="module")
def sky():
    return usky.Sky(BHUJ, datetime.date(2026, 11, 14), 3)


def test_compiled_classifier_is_reproducible(tmp_path):
    path = (
        ROOT
        / "astrology/panchanga/muhurta/activity_rules/unified/data/unified_classifier.json"
    )
    before = path.read_bytes()
    subprocess.run(
        [sys.executable, "scripts/muhurta_unified/compile_unified.py"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    assert path.read_bytes() == before


def test_all_59_activities_have_a_plan():
    assert len(uc.ACTIVITIES) == 59
    for act in uc.ACTIVITIES:
        for rite in uc.rites(act):
            p = uc.plan(act, rite)
            assert p.factors, act


def test_every_dsl_record_is_accounted_for():
    doc = uc.UC
    ids = set()
    for a in doc["activities"].values():
        ids |= {c["record"] for c in a["clauses"]}
        ids |= {e["id"].rstrip("abcdefgh") for e in a["excluded"]}
        for v in a["general_citations"].values():
            ids |= {x.rstrip("abcdefgh") for x in v}
    dsl_ids = set()
    for f in (ROOT / "scripts/muhurta_unified/dsl").glob("u_formal_*.txt"):
        for line in f.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s and not s.startswith("#"):
                dsl_ids.add(s.split()[0].rstrip("abcdefgh"))
    assert dsl_ids <= ids


@pytest.mark.parametrize("name", ["karana", "pada", "yoga", "asc"])
def test_transitions_are_exact(sky, name):
    tl = getattr(sky, name)
    fn = {
        "karana": usky.karana_num,
        "pada": usky.pada_index,
        "yoga": usky.yoga_index,
        "asc": lambda j: usky.asc_navamsha(j, sky.lat, sky.lon),
    }[name]
    for jd, v in tl[1:40]:
        prev = math.nextafter(jd, -math.inf)
        assert fn(jd) == v
        assert fn(prev) != v


def test_sunrise_day_and_vara(sky):
    for jd, kind, date in sky.events:
        if kind != "rise" or not (sky.start_jd < jd < sky.end_jd):
            continue
        f = uw.facts_at(sky, jd, "amanta")
        assert f["civil"] == date
        assert f["day"] and f["forenoon"]


def test_windows_cover_range_without_gaps(sky):
    sc = uw.Scanner(sky)
    for act in ("vivah", "travel", "chhathi_shashthi_puja", "sagai_vagdana"):
        for rite in uc.rites(act):
            ws = sc.windows(act, rite, None)
            assert ws[0]["start"] == sky.start_jd
            assert ws[-1]["end"] == sky.end_jd
            for a, b in zip(ws, ws[1:], strict=False):
                assert a["end"] == b["start"]


def test_personal_facts_turn_conditions_into_answers(sky):
    sc_unknown = uw.Scanner(sky)
    sc_known = uw.Scanner(sky, personal={"birth_date": (2026, 11, 10)})
    u = sc_unknown.activity("chhathi_shashthi_puja")["windows"]
    k = sc_known.activity("chhathi_shashthi_puja")["windows"]
    assert any(w["status"] == "doable" and w["conditions"] for w in u)
    readings = {w["reading"] for w in k if w["status"] == "doable"}
    assert readings <= {"A", "B"} and readings


def test_verdict_shape(sky):
    sc = uw.Scanner(sky)
    v = sc.at("vivah", sky.start_jd + 0.5)
    assert v["status"] in ("doable", "contested", "not_now")
    json.dumps(v)
