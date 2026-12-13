"""End-to-end: real dates/places -> JME panchang facts -> activity verdicts.

For each priority activity (sagai, simant, chhathi, griha pravesh new / after
travel / old, vivah, travel) the panchang facts of three real instants are
computed with the repo's JME stack, combined with caller-declared facts (stage,
pregnancy month, civil dates of a day-count event ...) and evaluated. Every verdict is then
traced back to the spec independently of the engine:

* each rule outcome is recomputed from the ``ordered_checks`` entry of
  ``evaluation_spec.json`` with a separate three-state evaluator written here;
* its citation and verbatim quote are the spec / corpus values;
* a certified profile with a single executable check and no variant or edge
  returns exactly the status that check's spec ``verdict`` row names;
* a day-count profile's per-reading result (spec RULESPEC-1.0.2 readings A
  / B) is recomputed from the two civil dates with the ``derived_fields``
  formulas of ``input_fields.json``;
* the activity status follows the spec aggregation over the voting profiles;
* the observed activity status is pinned (``EXPECTED``).
"""

from datetime import date
from fractions import Fraction

import pytest

from astrology.panchanga.muhurta import activity_rules as mar
from astrology.panchanga.muhurta.activity_rules.panchang_facts import (
    facts_for_instant,
)
from astrology.panchanga.muhurta.activity_rules.spec_data import (
    CONFIG,
    EDGES,
    REC,
    SPEC,
)
from astrology.panchanga.muhurta.activity_rules.spec_data import (
    FIELDS_DOC as SPEC_INPUT_DOC,
)

INSTANTS = {
    "bhuj_2026-11-13_1000": {
        "year": 2026,
        "month": 11,
        "day": 13,
        "hour": 10,
        "minute": 0,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 23.25,
        "longitude": 69.666667,
    },
    "new_delhi_2027-01-20_1130": {
        "year": 2027,
        "month": 1,
        "day": 20,
        "hour": 11,
        "minute": 30,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 28.6139,
        "longitude": 77.2090,
    },
    "varanasi_2027-04-22_0745": {
        "year": 2027,
        "month": 4,
        "day": 22,
        "hour": 7,
        "minute": 45,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 25.3176,
        "longitude": 82.9739,
    },
}

# Caller-declared facts per priority activity (stage values from the spec).
CASES = {
    "sagai_vagdana": {"scope.stage": "varana_wooing"},
    "simantonnayana": {
        "scope.stage": "simanta",
        "pregnancy.is_first": True,
        "pregnancy.month_ordinal": 6,
        "time.named_segments": [],
    },
    "chhathi_shashthi_puja": {
        "scope.stage": "neonatal_shashthi",
        # birth.civil_date / candidate.civil_date: see DAY_COUNT_EVENT
        "custom.selected_relative_day": 6,
        "scope.performer": "father",
        "time.named_segments": ["pradosha"],
    },
    "griha_pravesh_new": {"scope.stage": "new_house_entry", "scope.actor": "other"},
    "griha_pravesh_after_travel": {"scope.stage": "sapurva_return_entry"},
    "griha_pravesh_old": {
        "scope.stage": "old_or_emergency_entry",
        "entry.is_urgent": False,
    },
    "vivah": {"scope.stage": "marriage"},
    "travel": {
        "scope.stage": "departure",
        "travel.direction": "east",
        "scope.actor": "other",
    },
}

# Day-count events (spec RULESPEC-1.0.2): the event's civil date is declared
# this many whole days before the candidate's. The candidate's civil date is
# the instant's local calendar date (the texts state no day boundary; the
# caller - here this test - declares both dates under one boundary).
DAY_COUNT_EVENT = {"chhathi_shashthi_puja": ("birth.civil_date", 5)}


def caller_facts(activity, instant):
    facts = dict(CASES[activity])
    if activity in DAY_COUNT_EVENT:
        field, elapsed = DAY_COUNT_EVENT[activity]
        b = INSTANTS[instant]
        cand = date(b["year"], b["month"], b["day"])
        facts["candidate.civil_date"] = cand.isoformat()
        facts[field] = date.fromordinal(cand.toordinal() - elapsed).isoformat()
    return facts


# Observed with spec RULESPEC-1.0.2 and default switches (amanta month,
# sidereal solar reckoning); every one is traced by the checks below.
EXPECTED: dict[tuple[str, str], str] = {
    (
        "chhathi_shashthi_puja",
        "bhuj_2026-11-13_1000",
    ): "VARIANT",  # ACTIVITY_PROFILES_DISAGREE
    (
        "chhathi_shashthi_puja",
        "new_delhi_2027-01-20_1130",
    ): "VARIANT",  # ACTIVITY_PROFILES_DISAGREE
    (
        "chhathi_shashthi_puja",
        "varanasi_2027-04-22_0745",
    ): "VARIANT",  # ACTIVITY_PROFILES_DISAGREE
    (
        "griha_pravesh_after_travel",
        "bhuj_2026-11-13_1000",
    ): "NOT_STATED",  # ACTIVITY_VOTING_PROFILES_SILENT
    (
        "griha_pravesh_after_travel",
        "new_delhi_2027-01-20_1130",
    ): "ALLOWED",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "griha_pravesh_after_travel",
        "varanasi_2027-04-22_0745",
    ): "NOT_STATED",  # ACTIVITY_VOTING_PROFILES_SILENT
    (
        "griha_pravesh_new",
        "bhuj_2026-11-13_1000",
    ): "FORBIDDEN",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "griha_pravesh_new",
        "new_delhi_2027-01-20_1130",
    ): "FORBIDDEN",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "griha_pravesh_new",
        "varanasi_2027-04-22_0745",
    ): "FORBIDDEN",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "griha_pravesh_old",
        "bhuj_2026-11-13_1000",
    ): "UNKNOWN",  # ACTIVITY_NO_CERTIFIED_PROFILE
    (
        "griha_pravesh_old",
        "new_delhi_2027-01-20_1130",
    ): "UNKNOWN",  # ACTIVITY_NO_CERTIFIED_PROFILE
    (
        "griha_pravesh_old",
        "varanasi_2027-04-22_0745",
    ): "UNKNOWN",  # ACTIVITY_NO_CERTIFIED_PROFILE
    (
        "sagai_vagdana",
        "bhuj_2026-11-13_1000",
    ): "FORBIDDEN",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "sagai_vagdana",
        "new_delhi_2027-01-20_1130",
    ): "FORBIDDEN",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "sagai_vagdana",
        "varanasi_2027-04-22_0745",
    ): "FORBIDDEN",  # ACTIVITY_VOTING_PROFILES_AGREE
    (
        "simantonnayana",
        "bhuj_2026-11-13_1000",
    ): "UNKNOWN",  # ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE
    (
        "simantonnayana",
        "new_delhi_2027-01-20_1130",
    ): "UNKNOWN",  # ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE
    (
        "simantonnayana",
        "varanasi_2027-04-22_0745",
    ): "UNKNOWN",  # ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE
    (
        "travel",
        "bhuj_2026-11-13_1000",
    ): "UNKNOWN",  # ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE
    (
        "travel",
        "new_delhi_2027-01-20_1130",
    ): "UNKNOWN",  # ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE
    (
        "travel",
        "varanasi_2027-04-22_0745",
    ): "UNKNOWN",  # ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE
    ("vivah", "bhuj_2026-11-13_1000"): "VARIANT",  # ACTIVITY_PROFILES_DISAGREE
    ("vivah", "new_delhi_2027-01-20_1130"): "VARIANT",  # ACTIVITY_PROFILES_DISAGREE
    ("vivah", "varanasi_2027-04-22_0745"): "VARIANT",  # ACTIVITY_PROFILES_DISAGREE
}

SPEC_CHECKS = {
    p["profile_id"]: {c["record_id"]: c for c in p["ordered_checks"]}
    for a in SPEC["activities"]
    for p in a["profiles"]
}
EDGES_BY_ID = {e["id"]: e for e in EDGES}


# ---------------------------------------------------------------- independent oracle
def _exact(v):
    if type(v) is int:
        return Fraction(v)
    return Fraction(int(v["numerator"]), int(v["denominator"]))


def oracle(node, facts, flags):
    """Three-state value of a spec predicate node (written independently of the engine)."""
    op = node["op"]
    if op == "SWITCH":
        return oracle(
            node["if_on"] if flags[node["flag"]] else node["if_off"], facts, flags
        )
    if op in ("ALL", "ANY"):
        vals = [oracle(a, facts, flags) for a in node["args"]]
        if op == "ALL":
            return False if False in vals else (None if None in vals else True)
        return True if True in vals else (None if None in vals else False)
    if op == "NOT":
        v = oracle(node["arg"], facts, flags)
        return None if v is None else not v
    if op == "NOT_STATED":
        return None
    if op == "EQ_FIELDS":
        a, b = facts.get(node["left"]), facts.get(node["right"])
        return None if a is None or b is None else a == b
    v = facts.get(node["field"])
    if v is None:
        return None
    if op == "MEMBER":
        return any(type(v) is type(x) and v == x for x in node["values"])
    if op == "CONTAINS":
        return node["value"] in v
    if op == "GE":
        return _exact(v) >= node["threshold"]
    if op == "GT":
        return _exact(v) > node["threshold"]
    if op == "CMP":
        a, b = _exact(v), _exact(node["value"])
        return {"LT": a < b, "EQ": a == b, "GT": a > b}[node["rel"]]
    raise AssertionError(op)


OUTCOME = {
    ("FORBID", True): "FORBID_MATCHED",
    ("FORBID", False): "FORBID_NOT_TRIGGERED",
    ("REQUIRE", True): "REQUIREMENT_MET",
    ("REQUIRE", False): "REQUIREMENT_UNMET",
    ("ALLOW", True): "ALLOW_MATCHED",
    ("ALLOW", False): "ALLOW_NOT_MATCHED",
    ("RECOMMEND", True): "ALLOW_MATCHED",
    ("RECOMMEND", False): "ALLOW_NOT_MATCHED",
    ("QUALIFIED", True): "QUALIFIED_MATCHED",
    ("QUALIFIED", False): "QUALIFIED_NOT_MATCHED",
    ("CANCEL_GUARD", True): "GUARD_TRUE",
    ("CANCEL_GUARD", False): "GUARD_FALSE",
}


def oracle_outcome(check, facts, flags, alternative):
    app = check["applicability"]
    app_v = True if app is None else oracle(app, facts, flags)
    pred = check["alternatives"][alternative] if alternative else check["predicate"]
    pv = oracle(pred, facts, flags)
    eff = check["effect"]
    if app_v is False:
        return "NOT_APPLICABLE"
    if app_v is None:
        return "MISSING_FACT"
    if pv is None:
        return "GUARD_UNKNOWN" if eff == "CANCEL_GUARD" else "MISSING_FACT"
    return OUTCOME[(eff, pv)]


DERIVED_FIELDS = SPEC_INPUT_DOC["derived_fields"]
ORDINAL_FORMULA = {"elapsed + 1": 1, "elapsed": 0}


def oracle_derive(facts, reading):
    """Facts plus every derivable day ordinal under ``reading`` (A / B)."""
    out = dict(facts)
    for name, d in DERIVED_FIELDS.items():
        ev, cand = (
            facts.get(d["event_date_field"]),
            facts.get(d["candidate_date_field"]),
        )
        if ev is None or cand is None:
            continue
        elapsed = (
            date.fromisoformat(cand).toordinal() - date.fromisoformat(ev).toordinal()
        )
        out[name] = elapsed + ORDINAL_FORMULA[d["readings"][reading]["ordinal"]]
    return out


def verdict_status(text):
    """'FORBIDDEN (REQUIREMENT_UNMET)' / 'ALLOWED-candidate (...)' -> status.

    'no verdict from this check (...)' leaves a single-check profile with
    every applicable rule silent: NOT_STATED (ALL_APPLICABLE_RULES_SILENT).
    """
    if text.startswith("no verdict from this check"):
        return "NOT_STATED"
    return text.split(" ")[0].replace("-candidate", "")


def compute(activity, instant):
    facts = facts_for_instant(
        INSTANTS[instant],
        caller_facts(activity, instant),
        masa_system="amanta",
        solar_reckoning="sidereal",
    )["facts"]
    return facts, mar.evaluate(activity, facts)


def aggregate(res):
    voters = [
        r
        for r in res["profiles"]
        if (
            r["certificate"] == "COMPLETE" and r["reason"] != "PROFILE_EXCLUDED_BY_FLAG"
        )
        or r["reason"] == "FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE"
    ]
    s = sorted({r["status"] for r in voters} - {"NOT_STATED"})
    if not voters:
        return "UNKNOWN"
    if not s:
        return "NOT_STATED"
    if "UNKNOWN" in s:
        return "UNKNOWN"
    if len(s) > 1:
        return "VARIANT"
    return s[0]


@pytest.mark.parametrize("instant", sorted(INSTANTS))
@pytest.mark.parametrize("activity", sorted(CASES))
def test_priority_activity_traces_to_spec(activity, instant):
    facts, res = compute(activity, instant)
    flags = CONFIG["optional_flags"]
    assert res["valid"] is True
    assert res["status"] in SPEC["verdicts"]
    assert res["spec_version"] == mar.SPEC_VERSION
    assert {p["profile_id"] for p in res["profiles"]} == {
        p["profile_id"]
        for a in SPEC["activities"]
        if a["activity_id"] == activity
        for p in a["profiles"]
    }
    traced = 0
    for pr in res["profiles"]:
        checks = SPEC_CHECKS[pr["profile_id"]]
        for o in pr.get("rule_outcomes") or []:
            check = checks[o["record_id"]]
            assert "predicate" in check, o["record_id"]
            if o["outcome"] in ("DISABLED", "SKIPPED_BY_FLAG"):
                continue
            want = oracle_outcome(check, facts, flags, o.get("alternative"))
            if o["outcome"] == "CANCELLED":
                assert want in ("FORBID_MATCHED", "REQUIREMENT_UNMET")
                edge = EDGES_BY_ID[o["cancelled_by"]]
                assert edge["source_relation"] == "SAME_SOURCE"
                assert pr["profile_id"] in edge["target_profiles"]
            elif o["missing_fields"] and o["missing_fields"][0].startswith(
                "cancellation guard"
            ):
                assert want in ("FORBID_MATCHED", "REQUIREMENT_UNMET")
            else:
                assert o["outcome"] == want, o["record_id"]
            ev = o["evidence"]
            assert ev["citation"] == check["citation"]
            assert ev["quote_verbatim"] == REC[o["record_id"]]["raw"].get("quote")
            assert ev["url"] == check["url"]
            traced += 1
        # day-count origin (RULESPEC-1.0.2): every reading is recomputed
        for vo in pr.get("variant_outcomes") or []:
            reading = vo["selection"].get("DAY_COUNT_ORIGIN")
            if reading is None:
                continue
            dfacts = oracle_derive(facts, reading)
            for rj in vo["rejected"]:
                check = checks[rj["record_id"]]
                alt = [
                    v
                    for v in vo["selection"].values()
                    if v in (check["alternatives"] or {})
                ]
                assert len(alt) <= 1
                want = oracle_outcome(check, dfacts, flags, alt[0] if alt else None)
                assert rj["reason"] == want, (rj["record_id"], reading)
                traced += 1
        if pr["reason"] == "COUNTING_ORIGIN_NOT_STATED":
            oo = pr["origin_outcomes"]
            assert set(oo) == {"A", "B"}
            assert oo["A"]["status"] != oo["B"]["status"]
            assert pr["default_reading"] is None
        executable = [
            o for o in (pr.get("rule_outcomes") or []) if o["outcome"] != "DISABLED"
        ]
        if (
            pr["certificate"] == "COMPLETE"
            and pr.get("rule_outcomes") is not None
            and len(executable) == 1
            and not executable[0].get("cancelled_by")
            and not pr.get("variant_outcomes")
        ):
            o = executable[0]
            check = checks[o["record_id"]]
            app = check["applicability"]
            app_v = True if app is None else oracle(app, facts, flags)
            if app_v is True:
                pv = oracle(check["predicate"], facts, flags)
                key = {True: "TRUE", False: "FALSE", None: "UNKNOWN"}[pv]
                want = verdict_status(check["verdict"][key])
                assert pr["status"] == want, (pr["profile_id"], check["verdict"][key])
    assert res["status"] == aggregate(res)
    assert res["status"] == EXPECTED[(activity, instant)]
    assert traced > 0


# ---------------------------------------------------------------- panchang adapter
@pytest.mark.parametrize("instant", sorted(INSTANTS))
def test_panchang_facts_agree_with_repo_panchanga(instant):
    from astrology.panchanga import panchanga as repo
    from astrology.panchanga.muhurta.activity_rules.panchang_facts import (
        panchang_facts,
    )
    from astronomy.ephemeris import get_ascendant, get_planets

    birth = INSTANTS[instant]
    out = panchang_facts(birth)
    f = out["facts"]
    assert mar.validate_facts(f) == []
    pl = get_planets(birth)
    tithi = repo.calculate_tithi(pl["Sun"], pl["Moon"])
    assert f["paksha"] == tithi["paksha"]
    assert f["tithi.ordinal"] == (tithi["index"] - 1) % 15 + 1
    assert f["karana.name"] == repo.get_karana(pl["Sun"], pl["Moon"])[0]
    assert f["vara"] == repo.calculate_vara(birth)["name"]
    nak = repo.get_nakshatra_info(pl["Moon"])[0].replace(" ", "")
    assert f["nakshatra.name"].lower()[:5] == nak.lower()[:5]
    asc = Fraction(get_ascendant(birth))
    deg = _exact(f["lagna.degree_in_sign"])
    assert 0 <= deg < 30
    sign = SPEC["input_fields"]["lagna.sign"]["enum"].index(f["lagna.sign"])
    assert asc == 30 * sign + deg  # exact, no rounding
    # conventions the texts do not state are never defaulted
    for k in ("masa.name", "sun.sign", "ayana", "ritu", "lagna.category"):
        assert k not in f
        assert k in out["not_derived"]


def test_caller_fact_contradicting_ephemeris_is_rejected():
    birth = INSTANTS["bhuj_2026-11-13_1000"]
    with pytest.raises(ValueError):
        facts_for_instant(birth, {"paksha": "Krishna"})
