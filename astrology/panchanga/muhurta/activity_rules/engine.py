"""Text-only muhurta activity rule engine (spec RULESPEC, port of validate.py).

This module is a line-for-line port of the reference evaluator in the research
architecture's ``validate.py`` (the spec's "Python reference"). It implements
the porting checklist of ``evaluation_spec.json``:

1. data comes only from the vendored JSON (``spec_data``), never from markdown;
2. the predicate AST is the closed whitelist MEMBER, CONTAINS, GE (closed),
   GT (open), EQ_FIELDS, CMP (exact rationals), ALL, ANY, NOT, NOT_STATED
   (always UNKNOWN) and SWITCH (specialised before evaluation);
3. three-state logic TRUE / FALSE / UNKNOWN (``True`` / ``False`` / ``None``);
4. exact arithmetic only: ``int`` and ``fractions.Fraction``; floats and
   numeric strings are INVALID_INPUT;
5. facts are validated against ``input_fields.json`` first;
6. evidence switches select ``certificate_by_switch``,
   ``gating_record_ids_by_switch`` and ``records[].by_switch``;
7. checks run P1..P9; only executable SAME_SOURCE edges apply; variant groups
   expand as dimensions and are never resolved silently;
8. every terminal returns ``status, valid, computed_value, reason,
   rejected_candidates``;
10. lists are iterated in file order.

NOT_STATED is kept distinct from UNKNOWN and is never replaced by a default.
No rule, condition or default exists in this file: every one is read from the
vendored spec data.
"""

import copy
import itertools
import re
from datetime import date
from fractions import Fraction
from typing import Any

from .spec_data import (
    ACTIVITIES,
    CONFIG,
    COVERAGE,
    DEFAULT_KEY,
    EDGES,
    FIELDS,
    FIELDS_DOC,
    FLAG_NAMES,
    GROUPS,
    PROFILES,
    PROFILES_OF,
    REC,
    SWITCH_FLAGS,
)

# Named bound of porting checklist item 4 (JSON safe integer).
SAFE_INT = 9007199254740991
# Named guard against combinatorial explosion (validate.py).
MAX_VARIANT_COMBINATIONS = 4096
ALL_UNRESOLVED = "ALL_UNRESOLVED"
ALL_PROFILES = "ALL_PROFILES"
# Record text types that make a profile modern/documentary (validate.py).
MODERN_TEXT_TYPES = {
    "modern_compilation",
    "modern_custom_note",
    "regional_press_custom_documentation",
    "regional_encyclopedic_custom_documentation",
}

# RULESPEC-1.0.2: day ordinals computed from two civil dates, never caller inputs.
DERIVED = FIELDS_DOC["derived_fields"]
READINGS = ("A", "B")
ORIGIN_LABEL = "counting origin not stated in text"
STATED_READING = {"STATED_EVENT_DAY_IS_DAY_1": "A", "STATED_NEXT_DAY_IS_DAY_1": "B"}

__all__ = [
    "ALL_PROFILES",
    "ALL_UNRESOLVED",
    "DEFAULT_KEY",
    "DERIVED",
    "ORIGIN_LABEL",
    "READINGS",
    "STATED_READING",
    "ELIGIBLE",
    "GRIHA_SUBTYPES",
    "MAX_VARIANT_COMBINATIONS",
    "MODERN_TEXT_TYPES",
    "RANK",
    "SAFE_INT",
    "SWITCH_FLAGS",
    "certificate",
    "compare_candidates",
    "default_config",
    "derive",
    "elapsed_days",
    "ev",
    "evaluate_activity",
    "evaluate_combination",
    "evaluate_profile",
    "evaluate_rule",
    "factor_status",
    "fields_in",
    "gating_ids",
    "is_dual",
    "is_modern_profile",
    "parse_civil_date",
    "rec_role_state",
    "record_status",
    "resolve_griha_subtype",
    "result",
    "select_profiles",
    "specialize",
    "switch_key",
    "to_exact",
    "validate_config",
    "validate_facts",
    "variant_dimensions",
]


def result(status, reason, valid=True, value=None, rejected=None, **extra):
    """Every terminal returns status/valid/computed_value/reason/rejected_candidates."""
    d = {
        "status": status,
        "valid": valid,
        "computed_value": value,
        "reason": reason,
        "rejected_candidates": rejected or [],
    }
    d.update(extra)
    return d


def default_config() -> dict[str, Any]:
    """A deep copy of the vendored ``config.json`` (the spec defaults)."""
    return copy.deepcopy(CONFIG)


# ------------------------------------------------------------------ input validation
INT_RE = re.compile(r"^-?[0-9]+$")
POS_RE = re.compile(r"^[1-9][0-9]*$")


def to_exact(v):
    """int or {'numerator','denominator'} strings -> Fraction; anything else -> None (malformed)."""
    if type(v) is int:
        return Fraction(v) if abs(v) <= SAFE_INT else None
    if isinstance(v, dict) and set(v) == {"numerator", "denominator"}:
        n, d = v["numerator"], v["denominator"]
        if (
            isinstance(n, str)
            and isinstance(d, str)
            and INT_RE.match(n)
            and POS_RE.match(d)
        ):
            ni, di = int(n), int(d)
            if abs(ni) <= SAFE_INT and di <= SAFE_INT:
                return Fraction(ni, di)
    return None


def validate_facts(facts):
    """Porting checklist item 5: field types, enums, minimum, maximum, exclusive_maximum."""
    if not isinstance(facts, dict):
        return ["FACTS_NOT_OBJECT"]
    errs = []
    for k, v in sorted(facts.items()):
        spec = FIELDS.get(k)
        if spec is None or v is None:  # unregistered ignored; null = missing
            continue
        t = spec["type"]
        bad = False
        is_bool = type(v) is bool
        is_int = type(v) is int
        if t == "boolean":
            bad = not is_bool
        elif t == "integer":
            bad = (
                not is_int
                or abs(v) > SAFE_INT
                or ("minimum" in spec and v < spec["minimum"])
                or ("maximum" in spec and v > spec["maximum"])
            )
        elif t == "exact":
            q = to_exact(v)
            bad = (
                q is None
                or ("minimum" in spec and q < spec["minimum"])
                or ("exclusive_maximum" in spec and q >= spec["exclusive_maximum"])
            )
        elif t == "string":
            bad = (
                not isinstance(v, str)
                or not v
                or ("enum" in spec and v not in spec["enum"])
            )
        elif t == "string_set":
            bad = (
                not isinstance(v, list)
                or len(set(map(str, v))) != len(v)
                or any(not isinstance(x, str) or not x for x in v)
                or ("enum" in spec and any(x not in spec["enum"] for x in v))
            )
        elif t == "civil_date":
            bad = parse_civil_date(v) is None
        if bad:
            errs.append("MALFORMED_FIELD:" + k)
    # RULESPEC-1.0.2: a candidate date before the event date is invalid
    for _k, d in sorted(DERIVED.items()):
        e_ = parse_civil_date(facts.get(d["event_date_field"]))
        c_ = parse_civil_date(facts.get(d["candidate_date_field"]))
        if e_ is not None and c_ is not None and c_ < e_:
            errs.append("CANDIDATE_BEFORE_EVENT:" + d["event_date_field"])
    return errs


CIVIL_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


def parse_civil_date(v):
    """'YYYY-MM-DD' (proleptic Gregorian, a real calendar date) -> datetime.date; anything else -> None."""
    if not isinstance(v, str) or not CIVIL_RE.match(v):
        return None
    try:
        return date(int(v[0:4]), int(v[5:7]), int(v[8:10]))
    except ValueError:
        return None


def elapsed_days(facts, d):
    e_ = parse_civil_date(facts.get(d["event_date_field"]))
    c_ = parse_civil_date(facts.get(d["candidate_date_field"]))
    # exact integer day count
    return None if e_ is None or c_ is None else c_.toordinal() - e_.toordinal()


def derive(facts, reading):
    """Strip caller-supplied derived keys; under a reading, add each derived ordinal.

    A = elapsed + 1 (event day = day 1), B = elapsed (next day = day 1).
    """
    out = {k: v for k, v in facts.items() if k not in DERIVED}
    if reading is None:
        return out
    for k, d in DERIVED.items():
        e = elapsed_days(facts, d)
        if e is not None:
            out[k] = e + 1 if reading == "A" else e
    return out


def is_dual(rid):
    m = REC[rid]["model"]
    return bool(
        m and m.get("day_count") and m["day_count"]["evaluation"] == "DUAL_READING"
    )


def validate_config(cfg):
    errs = []
    if not isinstance(cfg, dict):
        return ["CONFIG_NOT_OBJECT"]
    if cfg.get("mode") != "EXTRACT":
        errs.append("CONFIG_MODE")
    if cfg.get("evaluation_mode") not in (
        "WITH_CANCELLATIONS",
        "WITHOUT_CANCELLATIONS",
    ):
        errs.append("CONFIG_EVALUATION_MODE")
    fl = cfg.get("optional_flags")
    if (
        not isinstance(fl, dict)
        or sorted(fl) != FLAG_NAMES
        or any(type(x) is not bool for x in fl.values())
    ):
        errs.append("CONFIG_FLAGS")
    dis = cfg.get("disabled_rule_ids", [])
    if not isinstance(dis, list) or any(
        i not in REC or not REC[i]["active"] for i in dis
    ):
        errs.append("CONFIG_DISABLED_IDS")
    ts = cfg.get("tradition_selection", {})
    if not isinstance(ts, dict):
        errs.append("CONFIG_TRADITION_SELECTION")
    else:
        for g, o in ts.items():
            if g not in GROUPS or (
                o != ALL_UNRESOLVED and o not in {x["id"] for x in GROUPS[g]["options"]}
            ):
                errs.append("CONFIG_TRADITION_SELECTION:" + str(g))
    ps = cfg.get("profile_selection", {})
    if not isinstance(ps, dict):
        errs.append("CONFIG_PROFILE_SELECTION")
    else:
        for a, p in ps.items():
            if a not in ACTIVITIES or (p != ALL_PROFILES and p not in PROFILES_OF[a]):
                errs.append("CONFIG_PROFILE_SELECTION:" + str(a))
    return errs


# ------------------------------------------------------------------ predicate AST (three-state, no eval)
def ev(n, f):
    """Evaluate one predicate node: True / False / None (UNKNOWN)."""
    op = n["op"]
    if op == "MEMBER":
        v = f.get(n["field"])
        if v is None:
            return None
        return any(type(v) is type(x) and v == x for x in n["values"])
    if op == "CONTAINS":
        v = f.get(n["field"])
        return None if v is None else n["value"] in v
    if op == "GE":
        v = f.get(n["field"])
        return None if v is None else v >= n["threshold"]
    if op == "GT":
        v = f.get(n["field"])
        return None if v is None else to_exact(v) > n["threshold"]
    if op == "EQ_FIELDS":
        a, b = f.get(n["left"]), f.get(n["right"])
        return None if a is None or b is None else a == b
    if op == "ALL":
        vals = [ev(a, f) for a in n["args"]]
        return False if False in vals else (None if None in vals else True)
    if op == "ANY":
        vals = [ev(a, f) for a in n["args"]]
        return True if True in vals else (None if None in vals else False)
    if op == "NOT":
        v = ev(n["arg"], f)
        return None if v is None else not v
    if op == "NOT_STATED":
        # A conjunct whose term the text does not define: always UNKNOWN, never guessed.
        return None
    if op == "CMP":
        # Exact rational comparison (Fraction), e.g. lagna.degree_in_sign < 15.
        v = f.get(n["field"])
        if v is None:
            return None
        a, b = to_exact(v), to_exact(n["value"])
        is_lt, is_eq = a < b, a == b
        return {"LT": is_lt, "EQ": is_eq, "GT": not is_lt and not is_eq}[n["rel"]]
    if op == "SWITCH":
        raise ValueError(
            "SWITCH node must be specialised with the active flags before evaluation"
        )
    raise ValueError("non-whitelisted op " + op)


def specialize(n, flags):
    """Replace every SWITCH node by its if_on / if_off branch under the active flags."""
    if n is None:
        return None
    if n["op"] == "SWITCH":
        return specialize(n["if_on"] if flags[n["flag"]] else n["if_off"], flags)
    out = dict(n)
    if "args" in n:
        out["args"] = [specialize(a, flags) for a in n["args"]]
    if "arg" in n:
        out["arg"] = specialize(n["arg"], flags)
    return out


def switch_key(flags):
    return "".join("1" if flags[f] else "0" for f in SWITCH_FLAGS)


def rec_role_state(rid, flags):
    r = REC[rid]
    if r.get("by_switch"):
        return tuple(r["by_switch"][switch_key(flags)])
    return r["role"], r["execution_state"]


def gating_ids(prof, flags):
    g = prof.get("gating_record_ids_by_switch")
    return g[switch_key(flags)] if g else prof["gating_record_ids"]


def certificate(prof, flags):
    return prof["certificate_by_switch"][switch_key(flags)]


def fields_in(n, acc=None):
    acc = set() if acc is None else acc
    if n is None:
        return acc
    for k in ("field", "left", "right"):
        if k in n:
            acc.add(n[k])
    for k in ("if_on", "if_off"):  # SWITCH: both branches
        if k in n:
            fields_in(n[k], acc)
    for a in n.get("args", []):
        fields_in(a, acc)
    if "arg" in n:
        fields_in(n["arg"], acc)
    return acc


# ------------------------------------------------------------------ rule evaluation
def evaluate_rule(rid, facts, alternative=None, flags=None, reading=None):
    rec = REC[rid]
    m = rec["model"]
    flags = CONFIG["optional_flags"] if flags is None else flags
    if is_dual(rid):
        # RULESPEC-1.0.2: counting origin not stated -> both readings; agree ->
        # that outcome; differ -> VARIANT, no default
        if reading is None:
            ra = evaluate_rule(rid, facts, alternative, flags, "A")
            rb = evaluate_rule(rid, facts, alternative, flags, "B")
            if ra["outcome"] == rb["outcome"]:
                return dict(
                    ra,
                    reading=None,
                    readings_agree=True,
                    reading_outcomes={"A": ra["outcome"], "B": rb["outcome"]},
                )
            return dict(
                ra,
                outcome="VARIANT",
                reason="COUNTING_ORIGIN_NOT_STATED",
                variant_label=ORIGIN_LABEL,
                reading=None,
                readings_agree=False,
                reading_outcomes={"A": ra["outcome"], "B": rb["outcome"]},
                default_reading=None,
                missing_fields=sorted(
                    set(ra["missing_fields"]) | set(rb["missing_fields"])
                ),
            )
    dc0 = m.get("day_count")
    if dc0 and dc0["evaluation"] == "SINGLE_READING":
        # origin stated in the record's own text
        reading = STATED_READING[dc0["origin_convention"]]
    facts = derive(facts, reading if dc0 else None)
    pred = specialize(
        m["alternatives"][alternative] if alternative else m["predicate"], flags
    )
    app_value = True if m["applicability"] is None else ev(m["applicability"], facts)
    pred_value = ev(pred, facts)
    is_not_applicable = app_value is False
    is_app_unknown = app_value is None
    is_true, is_false = pred_value is True, pred_value is False
    missing = sorted(
        x
        for x in fields_in(pred) | fields_in(m["applicability"])
        if facts.get(x) is None
    )
    if m.get("day_count") and m["day_count"]["ordinal_field"] in missing:
        # report the caller fields, not the derived ordinal
        dc = m["day_count"]
        missing = sorted(
            (set(missing) - {dc["ordinal_field"]})
            | {dc["event_date_field"], dc["candidate_date_field"]}
        )
    eff = m["effect"]
    if is_not_applicable:
        out = "NOT_APPLICABLE"
    elif is_app_unknown:
        out = "MISSING_FACT"
    elif eff == "CANCEL_GUARD":
        out = (
            "GUARD_TRUE"
            if is_true
            else ("GUARD_FALSE" if is_false else "GUARD_UNKNOWN")
        )
    elif pred_value is None:
        out = "MISSING_FACT"
    elif eff == "FORBID":
        out = "FORBID_MATCHED" if is_true else "FORBID_NOT_TRIGGERED"
    elif eff == "REQUIRE":
        out = "REQUIREMENT_MET" if is_true else "REQUIREMENT_UNMET"
    elif eff in ("ALLOW", "RECOMMEND"):
        out = "ALLOW_MATCHED" if is_true else "ALLOW_NOT_MATCHED"
    elif eff == "QUALIFIED":
        out = "QUALIFIED_MATCHED" if is_true else "QUALIFIED_NOT_MATCHED"
    else:
        raise ValueError(eff)
    return {
        "record_id": rid,
        "effect": eff,
        "outcome": out,
        "alternative": alternative,
        "missing_fields": missing if out in ("MISSING_FACT", "GUARD_UNKNOWN") else [],
        "citation": rec["raw"]["citation"],
        "grade": m.get("grade"),
        "reading": reading if dc0 else None,
    }


# ------------------------------------------------------------------ selection
def variant_dimensions(prof, cfg):
    """Returns (dims, selection_disabled).

    dim = (group_id, kind, {option: in-profile members}, options to evaluate).
    IN_SOURCE groups expand inside the profile; CROSS_SOURCE groups never
    resolve inside a profile and only act when the caller selects an option
    (then the other options' members are disabled).
    """
    flags = cfg["optional_flags"]
    gating = set(gating_ids(prof, flags))
    dims = []
    sel_disabled = set()
    for gid in prof["variant_group_ids"]:
        g = GROUPS[gid]
        sel = cfg["tradition_selection"].get(gid, ALL_UNRESOLVED)
        is_in_source = g["scope"] == "IN_SOURCE"
        if g.get("conditional_scope"):
            # REV4C note 7: reading of how far a record's condition extends over
            # another group's options.
            cs = g["conditional_scope"]
            if (
                cs["record"] in gating
                and rec_role_state(cs["record"], flags)[1] == "EXECUTABLE"
            ):
                opts = [o["id"] for o in g["options"]]
                dims.append((gid, "COND", cs, opts if sel == ALL_UNRESOLVED else [sel]))
            continue
        if g.get("record_alternatives"):
            ra = g["record_alternatives"]
            if (
                ra in gating
                and rec_role_state(ra, flags)[1] == "EXECUTABLE"
                and REC[ra]["model"].get("alternatives")
            ):
                opts = [o["id"] for o in g["options"]]
                dims.append(
                    (
                        gid,
                        "ALT",
                        {o: {ra} for o in opts},
                        opts if sel == ALL_UNRESOLVED else [sel],
                    )
                )
            continue
        rel = {o["id"]: set(o["member_record_ids"]) & gating for o in g["options"]}
        if not is_in_source:
            if sel != ALL_UNRESOLVED:
                sel_disabled |= set().union(*rel.values()) - rel.get(sel, set())
            continue
        rel = {k: v for k, v in rel.items() if v}
        if sel != ALL_UNRESOLVED:
            if sel in rel:
                dims.append((gid, "SEL", rel, [sel]))
        elif len(rel) >= 2:
            dims.append((gid, "SEL", rel, list(rel)))
    return dims, sel_disabled


def select_profiles(activity, cfg):
    sel = cfg["profile_selection"].get(activity, ALL_PROFILES)
    return sorted(PROFILES_OF[activity]) if sel == ALL_PROFILES else [sel]


# ------------------------------------------------------------------ one profile under one variant combination
def evaluate_combination(prof, facts, cfg, disabled, alts, edge_option, reading=None):
    flags = cfg["optional_flags"]
    edges_on = (
        flags["apply_in_source_edges"]
        and cfg["evaluation_mode"] == "WITH_CANCELLATIONS"
    )
    perms_on = flags["enable_profile_local_permissions"]
    skip = set(cfg["disabled_rule_ids"]) | disabled
    outs = {}
    for rid in gating_ids(prof, flags):
        rec = REC[rid]
        if rec_role_state(rid, flags)[1] != "EXECUTABLE":
            continue
        if rid in skip:
            outs[rid] = {
                "record_id": rid,
                "outcome": "DISABLED",
                "effect": rec["model"]["effect"],
            }
            continue
        if rec["model"]["effect"] in ("ALLOW", "RECOMMEND") and not perms_on:
            outs[rid] = {
                "record_id": rid,
                "outcome": "SKIPPED_BY_FLAG",
                "effect": rec["model"]["effect"],
            }
            continue
        outs[rid] = evaluate_rule(rid, facts, alts.get(rid), flags, reading)
    applied_edges = []
    for e in EDGES:
        rt = e["runtime"]
        is_same_source_cancel = (
            (e["executable"] or bool(rt and rt.get("runtime_applied")))
            and rt
            and rt["mode"] in ("CANCEL", "RESTRICT")
            and prof["id"] in e["target_profiles"]
        )
        if not is_same_source_cancel or not edges_on:
            continue
        if rt.get("flag") and not flags[rt["flag"]]:
            continue
        if rt["mode"] == "CANCEL":
            g = outs.get(rt["guard_record"])
            guard_state = None if g is None else g["outcome"]
            cancel_true = guard_state == "GUARD_TRUE"
            cancel_unknown = guard_state == "GUARD_UNKNOWN"
        else:  # RESTRICT: targets cancelled only if guard TRUE and exception record matched
            if rt.get("guard_source_record") in skip:
                # caller selected an option that disables the record whose
                # conditions form this guard
                continue
            gv = ev(specialize(rt["guard"], flags), derive(facts, reading))
            if rt.get("exception_record"):
                x = outs.get(rt["exception_record"])
                exc_ok = x is not None and x["outcome"] == "ALLOW_MATCHED"
                exc_unknown = x is not None and x["outcome"] == "MISSING_FACT"
            else:
                exc_ok, exc_unknown = True, False
            cancel_true = gv is True and exc_ok
            cancel_unknown = (gv is None and (exc_ok or exc_unknown)) or (
                gv is True and exc_unknown
            )
        for t in rt["targets"]:
            o = outs.get(t)
            if o is None or o["outcome"] not in ("FORBID_MATCHED", "REQUIREMENT_UNMET"):
                continue
            if cancel_true:
                o["outcome"] = "CANCELLED"
                o["cancelled_by"] = e["id"]
                applied_edges.append(e["id"])
            elif cancel_unknown:
                o["outcome"] = "MISSING_FACT"
                o["missing_fields"] = ["cancellation guard of " + e["id"]]
    vals = [
        o["outcome"]
        for o in outs.values()
        if o["outcome"]
        not in (
            "DISABLED",
            "SKIPPED_BY_FLAG",
            "GUARD_TRUE",
            "GUARD_FALSE",
            "GUARD_UNKNOWN",
        )
    ]
    applicable = [v for v in vals if v != "NOT_APPLICABLE"]
    rejected = [
        {
            "record_id": o["record_id"],
            "reason": o["outcome"],
            "citation": o.get("citation"),
        }
        for o in outs.values()
        if o["outcome"] in ("FORBID_MATCHED", "REQUIREMENT_UNMET")
    ]
    # Priorities: no applicable rule > forbidden > unknown > qualified >
    # allowed > cancelled > silent.
    has_forbid = any(v in ("FORBID_MATCHED", "REQUIREMENT_UNMET") for v in applicable)
    has_missing = "MISSING_FACT" in applicable
    has_qualified = "QUALIFIED_MATCHED" in applicable
    has_positive = any(v in ("ALLOW_MATCHED", "REQUIREMENT_MET") for v in applicable)
    has_cancelled = "CANCELLED" in applicable
    if not applicable:
        st, rs = "NOT_STATED", "NO_APPLICABLE_RULE"
    elif has_forbid:
        st = "FORBIDDEN"
        rs = (
            "FORBID_MATCHED"
            if any(v == "FORBID_MATCHED" for v in applicable)
            else "REQUIREMENT_UNMET"
        )
    elif has_missing:
        st, rs = "UNKNOWN", "MISSING_FACT"
    elif has_qualified:
        st, rs = "QUALIFIED", "QUALIFIED_MATCHED"
    elif has_positive:
        st, rs = "ALLOWED", "ALLOW_OR_REQUIREMENT_SATISFIED"
    elif has_cancelled:
        st, rs = "CANCELLED", "PROHIBITION_CANCELLED_IN_SOURCE"
    else:
        st, rs = "NOT_STATED", "ALL_APPLICABLE_RULES_SILENT"
    return {
        "status": st,
        "reason": rs,
        "rule_outcomes": list(outs.values()),
        "rejected": rejected,
        "applied_edges": sorted(set(applied_edges)),
    }


def is_modern_profile(pid) -> bool:
    """A profile is modern/documentary when any record's text type is modern."""
    return any(
        REC[r]["raw"].get("text_type") in MODERN_TEXT_TYPES
        for r in PROFILES[pid]["record_ids"]
    )


def evaluate_profile(pid, facts, cfg):
    prof = PROFILES[pid]
    flags = cfg["optional_flags"]
    cert = certificate(prof, flags)
    base = {"profile_id": pid, "certificate": cert, "switch_key": switch_key(flags)}
    if is_modern_profile(pid) and not flags["include_modern_and_documentary_profiles"]:
        return result("NOT_STATED", "PROFILE_EXCLUDED_BY_FLAG", **base)
    if cert in ("NO_GATING_CONDITION", "NO_RESOLVING_EVIDENCE"):
        return result("NOT_STATED", "PROFILE_HAS_NO_GATING_CONDITION", **base)
    if cert == "NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED":
        # unresolved pair support never decides
        return result("NOT_STATED", "PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED", **base)
    if cert == "NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF":
        # include_adjacent_verse_tags=false and only adjacent-verse evidence remained
        return result(
            "NOT_STATED", "PROFILE_EVIDENCE_ADJACENT_VERSE_SWITCHED_OFF", **base
        )
    dims, sel_disabled = variant_dimensions(prof, cfg)
    dual = [
        r
        for r in gating_ids(prof, flags)
        if rec_role_state(r, flags)[1] == "EXECUTABLE" and is_dual(r)
    ]
    if dual:
        # one reading for every record of the profile (note 21)
        dims = dims + [("DAY_COUNT_ORIGIN", "ORIGIN", None, list(READINGS))]
    n = 1
    for d in dims:
        n *= len(d[3])
    if n > MAX_VARIANT_COMBINATIONS:
        return result("INVALID_INPUT", "VARIANT_COMBINATION_LIMIT", valid=False, **base)
    combos = []
    for choice in itertools.product(*[d[3] for d in dims]):
        disabled, alts, label, edge_opt, reading = set(sel_disabled), {}, {}, None, None
        for d, opt in zip(dims, choice, strict=True):
            gid, kind, rel, _ = d
            label[gid] = opt
            if kind == "ALT":
                alts[next(iter(rel[opt]))] = opt
            elif kind == "COND":
                pass
            elif kind == "ORIGIN":
                reading = opt
            else:
                disabled |= set().union(*rel.values()) - rel[opt]
        # conditional-scope readings resolved after every other label is fixed
        for d, opt in zip(dims, choice, strict=True):
            if d[1] == "COND":
                dep = label.get(d[2]["depends_on_group"])
                if dep is None or dep not in d[2]["applies_when"][opt]:
                    disabled.add(d[2]["record"])
        combos.append(
            (
                label,
                evaluate_combination(
                    prof, facts, cfg, disabled, alts, edge_opt, reading
                ),
            )
        )
    statuses = sorted({c[1]["status"] for c in combos})
    first = combos[0][1]
    detail = dict(
        base,
        variant_outcomes=[
            {
                "selection": lab,
                "status": c["status"],
                "reason": c["reason"],
                "rejected": c["rejected"],
                "applied_edges": c["applied_edges"],
            }
            for lab, c in combos
        ]
        if len(combos) > 1
        else [],
        rule_outcomes=first["rule_outcomes"] if len(combos) == 1 else None,
        unevaluated_gating_record_ids=[
            r
            for r in gating_ids(prof, flags)
            if rec_role_state(r, flags)[1] != "EXECUTABLE"
        ],
        disabled_by_selection=sorted(sel_disabled),
    )
    certified = cert == "COMPLETE"
    all_forbidden = statuses == ["FORBIDDEN"]
    if not certified:
        if all_forbidden:
            return result(
                "FORBIDDEN",
                "FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE",
                rejected=first["rejected"],
                **detail,
            )
        return result("UNKNOWN", "PROFILE_NOT_CERTIFIED", value=statuses, **detail)
    if dual:
        by_r = {
            r_: sorted(
                {c["status"] for lab, c in combos if lab["DAY_COUNT_ORIGIN"] == r_}
            )
            for r_ in READINGS
        }
        if by_r["A"] != by_r["B"]:
            # certified profile; the readings disagree -> VARIANT with both
            # outcomes, no default (note 26)
            def _one(r_):
                cs = [c for lab, c in combos if lab["DAY_COUNT_ORIGIN"] == r_]
                st = by_r[r_]
                reasons_r = {c["reason"] for c in cs}
                return {
                    "status": st[0] if len(st) == 1 else "VARIANT",
                    "reason": (
                        sorted(reasons_r)[0] if len(reasons_r) == 1 else cs[0]["reason"]
                    )
                    if len(st) == 1
                    else "VARIANT_OUTCOMES_DIFFER",
                    "statuses": st,
                }

            return result(
                "VARIANT",
                "COUNTING_ORIGIN_NOT_STATED",
                value=statuses,
                variant_label=ORIGIN_LABEL,
                origin_outcomes={r_: _one(r_) for r_ in READINGS},
                default_reading=None,
                dual_reading_record_ids=dual,
                **detail,
            )
    if len(statuses) > 1:
        return result("VARIANT", "VARIANT_OUTCOMES_DIFFER", value=statuses, **detail)
    reasons = sorted({c[1]["reason"] for c in combos})
    return result(
        first["status"],
        reasons[0] if len(reasons) == 1 else first["reason"],
        rejected=first["rejected"],
        **detail,
    )


def evaluate_activity(activity, facts, cfg=None):
    cfg = CONFIG if cfg is None else cfg
    if activity not in ACTIVITIES:
        return result("INVALID_INPUT", "UNKNOWN_ACTIVITY", valid=False)
    ce = validate_config(cfg)
    if ce:
        return result("INVALID_INPUT", "INVALID_CONFIG", valid=False, errors=ce)
    fe = validate_facts(facts)
    if fe:
        return result("INVALID_INPUT", "INVALID_FACTS", valid=False, errors=fe)
    pids = select_profiles(activity, cfg)
    prs = [evaluate_profile(p, facts, cfg) for p in pids]
    voters = [
        r
        for r in prs
        if (
            r["certificate"] == "COMPLETE"
            and r["reason"] not in ("PROFILE_EXCLUDED_BY_FLAG",)
        )
        or r["reason"] == "FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE"
    ]
    has_gating_text = any(gating_ids(PROFILES[p], cfg["optional_flags"]) for p in pids)
    statuses = sorted({r["status"] for r in voters} - {"NOT_STATED"})
    rejected = [
        dict(x, profile_id=r["profile_id"])
        for r in voters
        for x in r["rejected_candidates"]
    ]
    common = {
        "profiles": prs,
        "voting_profile_ids": [r["profile_id"] for r in voters],
        "activity_id": activity,
        "counting_origin_variant_profile_ids": [
            r["profile_id"]
            for r in voters
            if r["reason"] == "COUNTING_ORIGIN_NOT_STATED"
        ],
    }
    if not has_gating_text:
        return result("NOT_STATED", "ACTIVITY_NO_GATING_TEXT", **common)
    if not voters:
        return result("UNKNOWN", "ACTIVITY_NO_CERTIFIED_PROFILE", **common)
    if not statuses:
        return result("NOT_STATED", "ACTIVITY_VOTING_PROFILES_SILENT", **common)
    if "UNKNOWN" in statuses:
        return result(
            "UNKNOWN",
            "ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE",
            value=statuses,
            rejected=rejected,
            **common,
        )
    if len(statuses) > 1:
        return result(
            "VARIANT",
            "ACTIVITY_PROFILES_DISAGREE",
            value=statuses,
            rejected=rejected,
            **common,
        )
    return result(
        statuses[0],
        "ACTIVITY_VOTING_PROFILES_AGREE",
        value=statuses,
        rejected=rejected,
        **common,
    )


# ------------------------------------------------------------------ candidate comparison
RANK = {
    "ALLOWED": 0,
    "QUALIFIED": 1,
    "CANCELLED": 2,
    "NOT_STATED": 3,
    "VARIANT": 4,
    "UNKNOWN": 5,
    "FORBIDDEN": 6,
    "INVALID_INPUT": 7,
}
ELIGIBLE = {"ALLOWED", "QUALIFIED", "CANCELLED"}


def compare_candidates(activity, candidates, cfg=None):
    if not isinstance(candidates, list) or not candidates:
        return result("NONE", "NO_CANDIDATES")
    evs = [(i, evaluate_activity(activity, c, cfg)) for i, c in enumerate(candidates)]
    rejected = [
        {"candidate_index": i, "status": r["status"], "reason": r["reason"]}
        for i, r in evs
        if r["status"] not in ELIGIBLE
    ]
    ok = sorted([(RANK[r["status"]], i) for i, r in evs if r["status"] in ELIGIBLE])
    if not ok:
        return result("NONE", "NO_ELIGIBLE_CANDIDATE", rejected=rejected)
    best = ok[0]
    ties = [i for rk, i in ok if rk == best[0]]
    return result(
        "SELECTED",
        "BEST_ELIGIBLE_CANDIDATE",
        value=best[1],
        rejected=rejected,
        tied_candidate_indices=ties,
        candidate_status=evs[best[1]][1]["status"],
    )


# ------------------------------------------------------------------ factor / record / subtype queries
def factor_status(activity, factor):
    if activity not in ACTIVITIES:
        return result("INVALID_INPUT", "UNKNOWN_ACTIVITY", valid=False)
    row = COVERAGE["activities"][activity].get(factor)
    if row is None:
        return result("UNKNOWN", "UNREGISTERED_FACTOR")
    st = row["status"]
    reason = {
        "STATED": "FACTOR_STATED_IN_SOURCE",
        "NOT_STATED_IN_TEXTS": "FACTOR_SILENT_IN_TEXTS",
        "modern_factor_out_of_scope": "MODERN_FACTOR_NOT_TEXT_TIED",
        "TEXT_TIED_RETAINED": "MODERN_FACTOR_TEXT_TIED_RETAIN",
    }[st]
    return result(st, reason, value=row.get("record_ids"))


def record_status(rid):
    r = REC.get(rid)
    if r is None:
        return result("INVALID_INPUT", "UNKNOWN_RECORD", valid=False)
    if r["ledger"] in (
        "PROVENANCE_SPEC_EXCLUDED",
        "PROVENANCE_SOURCE_BUNDLE_AND_SPEC_EXCLUDED",
    ):
        return result("NOT_ACTIVE", "EXCLUDED_BY_RULE_SPECIFICATION")
    if r["ledger"] == "PROVENANCE_SOURCE_BUNDLE":
        return result("NOT_ACTIVE", "SOURCE_BUNDLE_PROVENANCE")
    return result(
        "RECORD_STATUS",
        r["role"]
        + ("/" + r["execution_state"] if r["execution_state"] else "")
        + ("/" + r["blocker_code"] if r.get("blocker_code") else ""),
        value=r["profile_id"],
    )


# Griha pravesh subtypes -> activity file and naming-variant group (validate.py).
GRIHA_SUBTYPES = {
    "apurva": ("griha_pravesh_new", None),
    "sapurva": ("griha_pravesh_after_travel", None),
    "dvandva": ("griha_pravesh_old", "P7-C01"),
    "jirna": ("griha_pravesh_old", "P7-C01"),
}


def resolve_griha_subtype(term):
    if term not in GRIHA_SUBTYPES:
        return result("INVALID_INPUT", "UNKNOWN_SUBTYPE", valid=False)
    act, g = GRIHA_SUBTYPES[term]
    return result(
        "RESOLVED",
        "SUBTYPE_ACTIVITY_FILE"
        if g is None
        else "SUBTYPE_SHARES_ACTIVITY_FILE_NAMING_VARIANT",
        value=act,
        naming_variant_group=g,
    )
