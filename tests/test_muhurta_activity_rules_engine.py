"""Engine-level checks of the muhurta activity-rule port against the spec."""

import json
from pathlib import Path

import pytest

import tests.muhurta_activity_rules_reference_port as port
from astrology.panchanga.muhurta import activity_rules as mar
from astrology.panchanga.muhurta.activity_rules import engine as eng
from astrology.panchanga.muhurta.activity_rules.spec_data import (
    ACTIVITIES,
    CONFIG,
    EDGES,
    GROUPS,
    PROFILES,
    REC,
    SPEC,
)

DATA = Path(__file__).resolve().parent / "data" / "muhurta_activity_rules"
EXAMPLES = json.loads((DATA / "example_output.json").read_text(encoding="utf-8"))
P = port.P


def test_spec_version_and_activity_count():
    assert mar.SPEC_VERSION == SPEC["spec_version"]
    assert len(ACTIVITIES) == len(SPEC["activities"]) == 59
    assert sorted(a["activity_id"] for a in SPEC["activities"]) == ACTIVITIES


def test_spec_ordered_checks_are_the_corpus_models():
    """The executable checks of evaluation_spec.json equal the record models used."""
    n = 0
    for a in SPEC["activities"]:
        for p in a["profiles"]:
            assert p["profile_id"] in PROFILES
            for ch in p["ordered_checks"]:
                if "predicate" not in ch:
                    continue
                m = REC[ch["record_id"]]["model"]
                for k in ("predicate", "applicability", "effect", "alternatives"):
                    assert ch[k] == m.get(k), (ch["record_id"], k)
                assert ch["citation"] == REC[ch["record_id"]]["raw"]["citation"]
                n += 1
    assert n > 0


def test_modern_flag_matches_spec_profiles():
    for a in SPEC["activities"]:
        for p in a["profiles"]:
            assert eng.is_modern_profile(p["profile_id"]) is p["modern_or_documentary"]


def test_switch_defaults_from_spec():
    sw = SPEC["switches"]
    for f, v in sw["defaults"].items():
        assert CONFIG["optional_flags"][f] is v
    for f, v in sw["other_flags"].items():
        assert CONFIG["optional_flags"][f] is v
    assert CONFIG["optional_flags"]["include_modern_and_documentary_profiles"] is False
    assert eng.switch_key(CONFIG["optional_flags"]) == eng.DEFAULT_KEY


def test_example_output_reproduced():
    ex = {
        "chhathi_activity_day6": eng.evaluate_activity(
            "chhathi_shashthi_puja",
            {
                "scope.stage": "neonatal_shashthi",
                **port.BE(5),
                "custom.selected_relative_day": 6,
                "scope.performer": "father",
                "time.named_segments": [
                    "first_yama_of_night",
                    "pradosha",
                    "purvaratra",
                    "first_watch_of_night",
                ],
            },
        ),
        "travel_mg_disha_shool_with_remedy": eng.evaluate_profile(
            P("travel", "Muhurta Ganapati", "1885_naval_kishore_scan"),
            {
                "scope.stage": "departure",
                "travel.direction": "east",
                "vara": "Monday",
                "travel.is_necessary": True,
                "remedy.weekday_food_taken": True,
                "nakshatra.name": "Hasta",
                "scope.actor": "other",
                "travel.is_same_day_village_to_village": False,
            },
            CONFIG,
        ),
        "vivah_mm_variant": eng.evaluate_profile(
            P("vivah", "Muhurta Martanda (Narayana)", layer="commentary"),
            {
                "scope.stage": "marriage",
                "circumstance.death_in_either_family_after_vagdana": True,
                "circumstance.shanti_performed": True,
                "circumstance.cow_gift_performed": True,
                "circumstance.vagdana_redone": True,
                "girl.is_praudha": True,
                "circumstance.famine_realm_collapse_or_parental_danger": False,
            },
            port.cfg_with(select={"P7-C09": "EDGE:P7-EDGE-001"}),
        ),
    }
    for k, v in ex.items():
        assert json.dumps(v, sort_keys=True, ensure_ascii=False) == json.dumps(
            EXAMPLES[k], sort_keys=True, ensure_ascii=False
        ), k


def test_every_terminal_path_reached_by_fixtures():
    import tests.test_muhurta_activity_rules_conformance as conf

    if not port.RESEARCH_AVAILABLE:
        pytest.skip("some terminals are reached only by research-file fixtures")
    seen = {tuple(f["got"]) for f in conf.GENERATED if isinstance(f["got"][0], str)}
    assert [t for t in port.TERMINALS if t not in seen] == []
    assert len(set(port.TERMINALS)) == len(port.TERMINALS)


def test_variant_combinations_within_limit():
    for p in PROFILES.values():
        dims = eng.variant_dimensions(p, CONFIG)[0]
        n = 1
        for d in dims:
            n *= len(d[3])
        assert n <= eng.MAX_VARIANT_COMBINATIONS


def test_empty_facts_never_allowed():
    """NOT_STATED / missing facts are never turned into a default ALLOWED."""
    bad = [
        p
        for p in PROFILES
        if eng.evaluate_profile(p, {}, CONFIG)["status"] == "ALLOWED"
    ]
    assert bad == []


def test_deterministic_forward_pass():
    for a in ACTIVITIES:
        r1 = json.dumps(
            eng.evaluate_activity(a, {"scope.stage": "marriage"}), sort_keys=True
        )
        r2 = json.dumps(
            eng.evaluate_activity(a, {"scope.stage": "marriage"}), sort_keys=True
        )
        assert r1 == r2, a


def test_not_stated_predicates_are_unknown():
    for rid, r in REC.items():
        m = r["model"]
        if m and m["predicate"]["op"] == "NOT_STATED":
            assert eng.ev(m["predicate"], {}) is None
            assert eng.ev(m["predicate"], {"tithi.ordinal": 4}) is None


def test_no_variant_group_has_a_silent_default():
    assert all(g["default"] == eng.ALL_UNRESOLVED for g in GROUPS.values())
    assert all(v == eng.ALL_UNRESOLVED for v in CONFIG["tradition_selection"].values())


@pytest.mark.parametrize("gid", sorted(GROUPS))
def test_every_variant_option_selectable(gid):
    for o in GROUPS[gid]["options"]:
        cfg = mar.build_config(tradition_selection={gid: o["id"]})
        assert eng.validate_config(cfg) == []
    bad = mar.build_config(tradition_selection={gid: "__no_such_option__"})
    assert eng.validate_config(bad) == ["CONFIG_TRADITION_SELECTION:" + gid]


def test_applied_edges_are_same_source_only():
    for e in EDGES:
        if e["executable"]:
            assert e["source_relation"] == "SAME_SOURCE"
            works = {
                (
                    PROFILES[p]["work_key"],
                    PROFILES[p]["edition_family"],
                    PROFILES[p]["layer"],
                )
                for p in e["target_profiles"]
            }
            assert len(works) <= 1, e["id"]


def test_modern_profiles_switch():
    """include_modern_and_documentary_profiles (default false) gates modern profiles."""
    pid = P("chhathi_shashthi_puja", "Drik")
    facts = {"scope.stage": "neonatal_shashthi", **port.BE(5)}
    off = eng.evaluate_profile(pid, facts, CONFIG)
    assert (off["status"], off["reason"]) == ("NOT_STATED", "PROFILE_EXCLUDED_BY_FLAG")
    on = eng.evaluate_profile(
        pid,
        facts,
        mar.build_config(switches={"include_modern_and_documentary_profiles": True}),
    )
    assert on["reason"] != "PROFILE_EXCLUDED_BY_FLAG"


def test_floats_are_invalid_input():
    r = eng.evaluate_activity("travel", {"tithi.ordinal": 4.0})
    assert (r["status"], r["reason"]) == ("INVALID_INPUT", "INVALID_FACTS")


def test_evidence_attached_verbatim():
    r = mar.evaluate(
        "sagai_vagdana", {"scope.stage": "varana_wooing", "nakshatra.name": "Rohini"}
    )
    n = 0
    for pr in r["profiles"]:
        for o in pr.get("rule_outcomes") or []:
            if "evidence" in o:
                raw = REC[o["record_id"]]["raw"]
                assert o["evidence"]["quote_verbatim"] == raw.get("quote")
                assert o["evidence"]["citation"] == raw["citation"]
                n += 1
    assert n > 0
    assert r["spec_version"] == mar.SPEC_VERSION


def test_unknown_profile_rejected():
    r = mar.evaluate_source_profile("no::such::profile::root", {})
    assert (r["status"], r["reason"]) == ("INVALID_INPUT", "UNKNOWN_PROFILE")


# ---------------------------------------------------------------- RULESPEC-1.0.2 day count
def test_civil_dates_must_be_iso_dates():
    errs = eng.validate_facts(
        {"birth.civil_date": "2026-11-8", "candidate.civil_date": "2026-11-13"}
    )
    assert errs == ["MALFORMED_FIELD:birth.civil_date"]


def test_candidate_before_event_is_invalid_input():
    facts = {"birth.civil_date": "2026-11-14", "candidate.civil_date": "2026-11-13"}
    assert eng.validate_facts(facts) == ["CANDIDATE_BEFORE_EVENT:birth.civil_date"]
    r = eng.evaluate_activity("chhathi_shashthi_puja", facts)
    assert (r["status"], r["reason"]) == ("INVALID_INPUT", "INVALID_FACTS")


def test_dual_reading_differs_gives_variant_without_default():
    """Origin not stated: readings A (elapsed+1) and B (elapsed) both evaluated."""
    facts = {"scope.stage": "neonatal_shashthi", **port.BE(5)}
    r = eng.evaluate_rule("CHHATHI_SHASHTHI_PUJA-007", facts)
    assert r["outcome"] == "VARIANT"
    assert r["default_reading"] is None
    assert r["reading_outcomes"] == {"A": "ALLOW_MATCHED", "B": "ALLOW_NOT_MATCHED"}
    assert eng.evaluate_rule("CHHATHI_SHASHTHI_PUJA-007", facts, reading="A")[
        "outcome"
    ] == ("ALLOW_MATCHED")
    assert eng.evaluate_rule("CHHATHI_SHASHTHI_PUJA-007", facts, reading="B")[
        "outcome"
    ] == ("ALLOW_NOT_MATCHED")


def test_every_day_count_record_is_dual_reading_with_no_default():
    dcs = [
        c["day_count"]
        for a in SPEC["activities"]
        for p in a["profiles"]
        for c in p["ordered_checks"]
        if c.get("day_count")
    ]
    assert dcs
    for dc in dcs:
        if dc["evaluation"] == "DUAL_READING":
            assert dc["default_reading"] is None
        else:
            assert dc["origin_convention"] in eng.STATED_READING
