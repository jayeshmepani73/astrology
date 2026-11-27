#!/usr/bin/env python3
"""Build every pass-8 FINAL artifact (8-FINAL-1.0.0) from frozen inputs + formalization/*.dsl.

Usage: python3 buildscripts/build_pass8_final.py [--out DIR]     (default: architecture_pass8_final/)
Deterministic: no clocks, no randomness, sorted keys, fixed JSON layout -> byte-identical rebuilds.
Reads only: frozen_pass8_final_inputs/, ../architecture_pass8/*.json (8-CORE-1.0.0 artifacts, read-only, for deltas), formalization/, ../architecture/*.json (1.0.2, read-only),
the UC-1.0.0 data file of the astro_muhurta worktree (read-only), and source local copies (quote pins).
"""
from __future__ import annotations
import argparse, collections, hashlib, itertools, json, sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RESEARCH = ROOT.parent
ARCH = RESEARCH / "architecture"
FROZEN = ROOT / "frozen_pass8_final_inputs"
CORE8 = RESEARCH / "architecture_pass8"
UC_PATH = Path("/workspace/astro_muhurta/astrology/panchanga/muhurta/activity_rules/unified/data/unified_classifier.json")
UC_CODE = UC_PATH.parent.parent / "classifier.py"
sys.path.insert(0, str(HERE))
import p8dsl  # noqa: E402  (8-FINAL compiler, buildscripts/p8dsl.py)

VERSION = "8-FINAL-1.0.0"
EXTENDED_DEFAULT = True   # J-62 (decision relayed by J, 2026-11-27): include_extended_list_texts ON by default; toggle kept
SWITCH_FLAGS = ["include_adjacent_verse_tags", "include_cross_source_definitions", "include_cross_source_readings",
                "include_synonym_gloss_decodings"]
KEYS = ["".join(b) for b in itertools.product("10", repeat=4)]
DEFAULT_KEY = "1111"
GATING_EFFECTS = {"A", "R", "F", "E", "W", "O"}
PRIORITY = ["sagai_vagdana", "simantonnayana", "chhathi_shashthi_puja", "griha_pravesh_new", "griha_pravesh_after_travel",
            "griha_pravesh_old", "vivah", "travel"]
# P8 activity -> UC activity key (identical names) and stage -> UC rite aliases
STAGE_TO_UC_RITE = {("chhathi_shashthi_puja", "neonatal_shashthi"): "shashthi", ("sagai_vagdana", "varana_wooing"): "varana_wooing"}
FAMS_ALIAS = {"adhika_masa": "adhika"}
OVERLAY_ACTIVITY = {"VEDARAMBHA-001": "upanayana"}   # report_ra item 20: MC 5.57 Veda lists are upanayana (vratabandha) scope
SKY = {"nak", "nq", "panchaka", "tord", "tnum", "paksha", "karana", "yoga", "masa", "sun", "ayana", "ritu", "jup", "vara", "lagna", "nav", "sunn", "moon", "jupnav", "jupnavidx", "jupq"}
TAG_NAMES = {"guru_shukra_asta", "guru_vakra", "jupiter_leo", "janma", "pratikula", "pratishukra", "asaucha", "galagraha",
             "sopapada", "guru_shuddhi"}

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha_file(p): return sha_bytes(Path(p).read_bytes())
def dump(obj): return (json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8")
def load(p): return json.loads(Path(p).read_text(encoding="utf-8"))

# ------------------------------------------------------------------ inputs
def inputs():
    R = load(FROZEN / "rules_pass8_additions.json")
    C = load(FROZEN / "corrections_pass8.json")
    UC = load(UC_PATH)
    corpus102 = load(ARCH / "normalized_corpus.json")
    prof102 = load(ARCH / "profiles.json")
    return R, C, UC, corpus102, prof102

def specialize(ast, key):
    """Resolve ["switch", flag, on, off] under a 4-bit key (flag order SWITCH_FLAGS)."""
    if ast is None: return None
    t = ast[0]
    if t == "switch":
        on = key[SWITCH_FLAGS.index(ast[1])] == "1"
        return specialize(ast[2] if on else ast[3], key)
    if t in ("and", "or"): return [t, [specialize(a, key) for a in ast[1]]]
    if t == "not": return ["not", specialize(ast[1], key)]
    return ast

def clause_level(c, key):
    """FULL: no undefined term under the key; PARTIAL: undefined term next to computable atoms; NONE: only undefined."""
    if c["effect"] not in GATING_EFFECTS: return "NONE"
    kinds = set()
    for k in ("ast", "when", "applicability"):
        a = c.get(k)
        if a is not None: kinds |= {kind for kind, _ in p8dsl.fields_of(specialize(a, key))}
    if "undef" not in kinds: return "FULL"
    return "PARTIAL" if kinds - {"undef"} else "NONE"

def clause_exec(c, key): return clause_level(c, key) == "FULL"

# ------------------------------------------------------------------ build
def build(out: Path):
    R, C, UC, corpus102, prof102 = inputs()
    core8_ids = {r["id"] for r in load(CORE8 / "frozen_pass8_inputs" / "rules_pass8_additions.json")["records"]}
    recs = {r["id"]: r for r in R["records"]}
    rec102 = {r["id"]: r for r in corpus102["records"]}
    clauses = p8dsl.parse_all()
    for c in clauses:
        if "fams" in c: c["fams"] = sorted({FAMS_ALIAS.get(x, x) for x in c["fams"]})
    by_rec = collections.defaultdict(list)
    for c in clauses: by_rec[c["record_id"]].append(c)
    overlay = {rid: cs for rid, cs in by_rec.items() if rid not in recs}
    assert set(overlay) <= set(rec102), sorted(set(overlay) - set(rec102))
    assert set(recs) <= set(by_rec), sorted(set(recs) - set(by_rec))
    files = {}

    # ---------------- corrections log (8-FINAL: all 415 entries classified; overlays where a correction states a computable rule)
    legacy_overlay = {"SAGAI_VAGDANA-011", "VIVAH-019", "VIVAH-111", "VIVAH-020", "BRIDE_ENTRY-011"}
    legacy_reason = {"SAGAI_VAGDANA-011": "same-corpus gloss (Baudhayana GPS 1.2.14) + list from the sruti it quotes (TB 1.5.2.7); compiled as @bdeva behind include_cross_source_definitions (list is cross-work)",
                     "VIVAH-019": "AsvGS 1.4.2 alternative view: E over all families, kept as variant option EKE_ANY_TIME (not merged)",
                     "VIVAH-111": "free choice (kamatah) -> NON_GATING:PERMIT_ANY",
                     "VIVAH-020": "deferral to custom -> NON_GATING:CUSTOM_DEFERRAL",
                     "BRIDE_ENTRY-011": "after sunset -> A dn=night (J-41: night segment end at next sunrise is the day frame, not a stated bound); alternative 'or at the Brahmins' word' kept as variant option (non-gating)"}
    overlay_field = {rid: ("pass8_nongating_recheck" if rid == "PROPERTY_PURCHASE-001-P3C02" else "pass8_gap_disposition") for rid in overlay}
    def ann_class(c):
        st = c["status_after"]
        if c["field"] == "pass8_reading": return "READING_RECORDED", "reading recorded (W); record stays as 1.0.2 (DNI kept per user decision; translation-supplied word not promoted to a Sanskrit print reading)"
        if c["field"] == "pass8_page_reread": return "PAGE_REREAD_RECORDED", "page re-read recorded; it confirms or narrows the gap without stating a computable rule; state unchanged"
        if c["field"] == "pass8_definition_evidence": return "DEFINITION_EVIDENCE_RECORDED", "definition evidence recorded; the stated status leaves the term undefined in the same work (no invented mapping); state unchanged"
        if st.startswith(("unresolved", "confirmed")): return "GAP_CONFIRMED", "gap confirmed by the correction; state unchanged"
        if st.startswith("not_research_blocked"): return "ARCHITECTURE_INPUT", "research complete; the rule needs an input or construct the correction names (planet houses, direction/door/deity/occasion, defect bundles); kept NOT_FORMALIZED, no invented encoding"
        if st.startswith("partially_resolved"): return "PARTIAL_RESOLUTION", "partial resolution: a part stays NOT_STATED (asta orb = astronomical input, span/width, referent or reading W); state unchanged; caller-declared inputs where 8-FINAL already has them"
        if st.startswith("resolved") or st.startswith("corrected"): return "RESOLVED_NEEDS_UNAVAILABLE_INPUT", "resolution recorded, but the stated rule needs planet house positions/aspects, a direction table, or a cross-activity copy of another rite's clauses (not done, J-56); state unchanged"
        return "ANNOTATION", "recorded; state unchanged"
    corr_log = []
    for i, c in enumerate(C["corrections"], 1):
        rid = c["record_id"]; old = rec102.get(rid)
        e = {"n": i, "record_id": rid, "field": c["field"], "status_after": c["status_after"], "batch": c.get("batch"),
             "target_exists_in_1_0_2": old is not None, "role_1_0_2": old and old.get("role"),
             "execution_state_1_0_2": old and old.get("execution_state"), "blocker_1_0_2": old and old.get("blocker_code")}
        if rid in overlay and rid not in legacy_overlay and c["field"] == overlay_field[rid]:
            cs_ = overlay[rid]; gating_ = [x for x in cs_ if x["effect"] in GATING_EFFECTS]
            e.update(decision="APPLIED", effect="OVERLAY_CLAUSES" if gating_ else "OVERLAY_NON_GATING_OR_BLOCKER",
                     overlay_clause_ids=sorted(x["clause_id"] for x in cs_), overlay_activity=OVERLAY_ACTIVITY.get(rid, old["activity_id"]),
                     resolution_class="OVERLAY", reason="correction states a rule computable with 8-FINAL inputs; compiled in formalization/zz_corrections_overlay_final.dsl (unified layer only; 1.0.2 record untouched)"
                     + ("; activity re-mapped to %s (report_ra item 20)" % OVERLAY_ACTIVITY[rid] if rid in OVERLAY_ACTIVITY else ""))
        elif c["field"] == "pass8_nongating_recheck":
            st = c["status_after"]
            want = "NON_RESOLVING_EVIDENCE" if st.startswith("confirmed_non_resolving") else None
            ok = (old["role"] == want) if want else (old["role"].startswith("NON_GATING") or old["role"] == "SUBTYPE_UNBOUND_EVIDENCE")
            e.update(decision="APPLIED" if ok else "REJECTED", resolution_class="CONFIRMATION" if ok else "MISMATCH",
                     reason=("confirmation: 1.0.2 role %s already non-deciding as stated; no state change" % old["role"]) if ok else
                     ("1.0.2 role %s does not match the stated recheck" % old["role"]), effect="NO_STATE_CHANGE")
        elif rid in legacy_overlay:
            e.update(decision="APPLIED", effect="OVERLAY_CLAUSES", overlay_clause_ids=sorted(x["clause_id"] for x in overlay[rid]),
                     resolution_class="OVERLAY_8_CORE", reason=legacy_reason[rid])
        else:
            k_, why = ann_class(c)
            e.update(decision="APPLIED", effect="ANNOTATION_ONLY", resolution_class=k_, reason=why)
        corr_log.append(e)
    applied_overlays = sorted({e["record_id"] for e in corr_log if e["effect"].startswith("OVERLAY")})
    assert set(applied_overlays) == set(overlay), sorted(set(overlay) ^ set(applied_overlays))
    files["corrections_log.json"] = {"kind": "corrections_log", "version": VERSION, "source": "frozen_pass8_final_inputs/corrections_pass8.json",
        "total": len(corr_log), "applied": sum(e["decision"] == "APPLIED" for e in corr_log),
        "rejected": sum(e["decision"] == "REJECTED" for e in corr_log),
        "by_effect": dict(sorted(collections.Counter(e["effect"] for e in corr_log).items())),
        "by_resolution_class": dict(sorted(collections.Counter(e["resolution_class"] for e in corr_log).items())),
        "by_field": dict(sorted(collections.Counter(e["field"] for e in corr_log).items())),
        "new_since_8_core": len(corr_log) - len(load(CORE8 / "frozen_pass8_inputs" / "corrections_pass8.json")["corrections"]),
        "overlay_records": applied_overlays,
        "propagated_to_pass8_records": [{"record_id": "VIDYARAMBHA-P8-001", "via": "SAGAI_VAGDANA-011 gloss (@bdeva)"},
                                        {"record_id": "VIDYARAMBHA-P8-003", "via": "SAGAI_VAGDANA-011 gloss (@bdeva)"}],
        "entries": corr_log}

    # ---------------- corpus
    def pair(r): return r.get("source_activity_pair_support")
    def is_ext(r): return r.get("source_set") == "extended_list"
    def profile_id(r): return "%s::%s::%s::root" % (r["activity"], r["source_work"], r.get("witness") or "single")
    quote_cache = {}
    def quote_pin(r):
        q = r.get("quote") or ""
        lc = r.get("local_copy")
        occ = None; fsha = None
        if lc:
            p = RESEARCH / lc
            if p.exists():
                if lc not in quote_cache: quote_cache[lc] = p.read_text(encoding="utf-8", errors="replace")
                occ = quote_cache[lc].count(q) if q else 0; fsha = sha_file(p)
        return {"quote_sha256": sha_bytes(q.encode("utf-8")), "local_copy": lc, "local_copy_sha256": fsha, "occurrences": occ}
    corpus = []
    nf = collections.defaultdict(list); ng = collections.defaultdict(list); pf = collections.defaultdict(list)
    for rid in sorted(recs):
        r = recs[rid]; cs = sorted(by_rec[rid], key=lambda x: x["clause_id"])
        effs = {c["effect"] for c in cs}
        gating = [c for c in cs if c["effect"] in GATING_EFFECTS]
        xs = [c for c in cs if c["effect"] == "X"]
        if gating or xs:
            role = "GATING_CONDITION" if pair(r) == "direct_activity" else "NON_RESOLVING_EVIDENCE"
        elif "D" in effs: role = "GENERAL_DEFAULT_SUPPORT"
        else: role = "NON_GATING"
        by_switch = {}
        for k in KEYS:
            ex = [c for c in gating if clause_exec(c, k)]
            part = [c for c in gating if clause_level(c, k) == "PARTIAL"]
            if not gating and not xs: st = None
            elif gating and len(ex) == len(gating) and not xs: st = "EXECUTABLE"
            elif ex or part: st = "PARTIAL"
            else: st = "NOT_FORMALIZED"
            by_switch[k] = st
        blocker = None
        if xs: blocker = xs[0]["code"]
        elif by_switch[DEFAULT_KEY] in ("PARTIAL", "NOT_FORMALIZED"):
            undefs = sorted({n for c in gating for kind, n in p8dsl.fields_of(specialize(c.get("ast") or c.get("when"), DEFAULT_KEY)) if kind == "undef"})
            blocker = "UNDEFINED_TERM:" + ",".join(undefs)
        rec = {"id": rid, "activity_id": r["activity"], "source_set": r.get("source_set"), "extended_list": is_ext(r),
               "core_29_text": r.get("core_29_text"), "pair_support": pair(r), "role": role,
               "decides_in_spec_layer": role == "GATING_CONDITION",
               "execution_state": by_switch[DEFAULT_KEY], "execution_state_by_switch": by_switch, "blocker_code": blocker,
               "work_key": r["source_work"], "profile_id": profile_id(r), "factor": r.get("factor"),
               "citation": r.get("citation"), "text_type": r.get("text_type"), "polarity": r.get("pass8_polarity"),
               "clause_ids": [c["clause_id"] for c in cs], "non_gating_codes": sorted({c["code"] for c in cs if c["effect"] == "N"}),
               "default_support": "D" in effs, "quote_pin": quote_pin(r),
               "dual_reading_day_count": any(c.get("dual_day") for c in cs), "year_basis_unstated": any(c.get("dual_year") for c in cs)}
        corpus.append(rec)
        if role == "NON_GATING":
            code = rec["non_gating_codes"][0]
            ng[code if code.startswith("NON_GATING") else "NON_GATING:" + code].append(rid)
        elif role == "GENERAL_DEFAULT_SUPPORT":
            pass
        elif by_switch[DEFAULT_KEY] == "NOT_FORMALIZED":
            nf[blocker].append(rid)
        elif by_switch[DEFAULT_KEY] == "PARTIAL":
            pf[blocker].append(rid)
    clause_rows = []
    for c in sorted(clauses, key=lambda x: x["clause_id"]):
        clause_rows.append({k: c[k] for k in sorted(c) if k not in ("line",)})
    files["corpus_pass8_final.json"] = {"kind": "normalized_corpus_pass8", "version": VERSION,
        "source": {"rules_pass8_additions.json": sha_file(FROZEN / "rules_pass8_additions.json")},
        "counts": {"records": len(corpus), "core_29": sum(not r["extended_list"] for r in corpus),
                   "extended_list": sum(r["extended_list"] for r in corpus), "clauses": len(clause_rows),
                   "legacy_overlay_records": len(overlay)},
        "records": corpus, "clauses": clause_rows,
        "legacy_overlays": {rid: sorted(c["clause_id"] for c in cs) for rid, cs in sorted(overlay.items())}}

    # ---------------- profiles + certificates
    by_prof = collections.defaultdict(list)
    for r in corpus: by_prof[r["profile_id"]].append(r)
    profiles = []
    cert_counts = {m: {k: collections.Counter() for k in KEYS} for m in ("extended_off", "extended_on")}
    for pid in sorted(by_prof):
        rs = by_prof[pid]
        def cert(k, ext_on):
            live = [r for r in rs if ext_on or not r["extended_list"]]
            if not live: return "EXCLUDED_EXTENDED_LIST_OFF"
            g = [r for r in live if r["role"] == "GATING_CONDITION"]
            if not g:
                if any(r["role"] == "NON_RESOLVING_EVIDENCE" for r in live): return "NO_RESOLVING_EVIDENCE"
                if any(r["role"] == "GENERAL_DEFAULT_SUPPORT" for r in live): return "NO_GATING_CONDITION_DEFAULT_SUPPORT_ONLY"
                return "NO_GATING_CONDITION"
            st = [r["execution_state_by_switch"][k] for r in g]
            if all(s == "EXECUTABLE" for s in st): return "COMPLETE"
            if any(s in ("EXECUTABLE", "PARTIAL") for s in st): return "PARTIAL"
            return "UNRESOLVED"
        cbs = {"extended_off": {k: cert(k, False) for k in KEYS}, "extended_on": {k: cert(k, True) for k in KEYS}}
        for m in cbs:
            for k in KEYS: cert_counts[m][k][cbs[m][k]] += 1
        a, w, ed, layer = pid.split("::")
        profiles.append({"id": pid, "activity_id": a, "work_key": w, "edition_family": ed, "layer": layer,
            "record_ids": [r["id"] for r in rs],
            "gating_record_ids": [r["id"] for r in rs if r["role"] == "GATING_CONDITION"],
            "non_resolving_record_ids": [r["id"] for r in rs if r["role"] == "NON_RESOLVING_EVIDENCE"],
            "non_gating_record_ids": [r["id"] for r in rs if r["role"] == "NON_GATING"],
            "default_support_record_ids": [r["id"] for r in rs if r["role"] == "GENERAL_DEFAULT_SUPPORT"],
            "extended_only": all(r["extended_list"] for r in rs), "text_types": sorted({r["text_type"] or "" for r in rs}),
            "certificate": cbs["extended_on" if EXTENDED_DEFAULT else "extended_off"][DEFAULT_KEY], "certificate_mode": "extended_on" if EXTENDED_DEFAULT else "extended_off", "certificate_by_switch": cbs, "switch_key_order": SWITCH_FLAGS,
            "certificate_basis": "COMPLETE iff >=1 direct_activity gating record live under the extended switch and every one EXECUTABLE under the switch key; contextual/general records never decide (NON_RESOLVING)"})
    files["profiles_pass8_final.json"] = {"kind": "profiles_pass8", "version": VERSION, "profiles": profiles,
        "certificate_counts": {m: {k: dict(sorted(v.items())) for k, v in d.items()} for m, d in cert_counts.items()},
        "modern_switch": "include_modern_and_documentary_profiles has no effect on pass-8 profiles: 0 pass-8 records have a modern text_type"}

    # ---------------- variants
    groups = collections.defaultdict(lambda: collections.defaultdict(list))
    for c in clauses:
        if "variant" in c: groups[c["variant"]["group"]][c["variant"]["option"]].append(c)
    prof_of_rec = {r["id"]: r["profile_id"] for r in corpus}
    act_of_rec = {r["id"]: r["activity_id"] for r in corpus}
    for rid in overlay: act_of_rec[rid] = OVERLAY_ACTIVITY.get(rid, rec102[rid]["activity_id"]); prof_of_rec[rid] = rec102[rid]["profile_id"]
    vg = []
    for gid in sorted(groups):
        opts = groups[gid]
        members = [c for cs in opts.values() for c in cs]
        profs = sorted({prof_of_rec[c["record_id"]] for c in members})
        options = [{"id": o, "member_clause_ids": sorted(c["clause_id"] for c in cs),
                    "member_record_ids": sorted({c["record_id"] for c in cs}), "implicit": False} for o, cs in sorted(opts.items())]
        if len(options) == 1:
            options.append({"id": "NOT_ADOPTED", "member_clause_ids": [], "member_record_ids": [], "implicit": True,
                            "meaning": "the single stated option's clauses are off (the view it reports is not followed)"})
        vg.append({"id": gid, "activity_ids": sorted({act_of_rec[c["record_id"]] for c in members}), "options": options,
                   "profiles": profs, "scope": "IN_SOURCE" if len(profs) == 1 else "CROSS_SOURCE",
                   "default": "ALL_UNRESOLVED", "notes": sorted({c["note"] for c in members if c["note"]})[:6]})
    CF = load(FROZEN / "conflicts_pass8.json")
    creg = []
    for cf in CF["conflicts"]:
        rids = list(cf["record_ids"])
        tag = "[%s]" % cf["id"]
        cl_ids = sorted({c["clause_id"] for c in clauses if c["record_id"] in rids or tag in c["note"]})
        votes = []
        for cid in cl_ids:
            c = next(x for x in clauses if x["clause_id"] == cid)
            votes.append({"clause_id": cid, "record_id": c["record_id"], "effect": c["effect"], "dsl": c["dsl"],
                          "work": (recs[c["record_id"]]["source_work"] if c["record_id"] in recs else rec102[c["record_id"]]["raw"]["source_work"])})
        creg.append({"id": cf["id"], "title": cf["title"], "status_in_input": cf["status"], "record_ids": sorted(rids),
                     "clause_ids": cl_ids, "votes": votes, "resolution": "NONE: kept as competing votes of different works (per-work votes in the unified layer; per-profile results in the spec layer); no tie-breaker, no merged option"})
    files["variants_pass8_final.json"] = {"kind": "variants_pass8", "version": VERSION, "groups": vg, "conflicts_register": creg,
        "policy": "Conflicts kept verbatim. Caller may select an option per group; unselected groups are evaluated over every option (ALL_UNRESOLVED) and differing outcomes return VARIANT. No option is a default."}

    # ---------------- unified layer (UC-1.0.0 verbatim + pass-8 clauses)
    ucacts = UC["activities"]
    p8acts = sorted({r["activity_id"] for r in corpus})
    assert set(p8acts) <= set(ucacts), sorted(set(p8acts) - set(ucacts))
    uni_acts = {}
    for act in sorted(ucacts):
        a = ucacts[act]
        own = []
        stages = set()
        for c in clauses:
            ract = act_of_rec[c["record_id"]]
            if ract != act or c["effect"] not in GATING_EFFECTS | {"D"}: continue
            r = recs.get(c["record_id"]); r102 = rec102.get(c["record_id"])
            stage = c.get("stage")
            rites = None
            if stage:
                rites = [STAGE_TO_UC_RITE.get((act, stage), stage)]
                if rites[0] not in a["rites"]: stages.add(rites[0])
            work = r["source_work"] if r else r102["raw"]["source_work"]
            ps = (pair(r) if r else r102["raw"].get("source_activity_pair_support"))
            own.append({"id": c["clause_id"], "record": c["record_id"], "effect": c["effect"], "ast": c.get("ast"),
                "when": c.get("when"), "applicability": c.get("applicability"), "rites": rites,
                "origin": "pass8_dsl" if r else "pass8_correction_overlay", "work": work,
                "citation": (r or r102["raw"])["citation"], "quote": (r or r102["raw"]).get("quote"),
                "support_class": "DIRECT_ACTIVITY" if ps == "direct_activity" else "NON_RESOLVING:" + str(ps),
                "families": [f for f in c.get("families", [])], "tags": c.get("tags", []), "fams": c.get("fams"),
                "suspends": c.get("suspends"), "window": c.get("window"), "variant": c.get("variant"),
                "extended": bool(r and is_ext(r)), "note": c["note"], "dsl": c["dsl"], "tier": "pass8"})
        uni_acts[act] = {"rites": list(a["rites"]) + sorted(stages), "uc_clause_count": len(a["clauses"]),
                         "pass8_clause_count": len(own), "clauses": [dict(x, origin=x.get("origin")) for x in a["clauses"]] + own}
    files["unified_pass8_final.json"] = {"kind": "unified_classifier_pass8", "version": VERSION, "base": {"spec_version": UC.get("spec_version"),
        "version": UC.get("version"), "path": str(UC_PATH), "sha256": sha_file(UC_PATH), "classifier_sha256": sha_file(UC_CODE)},
        "macros": UC["macros"], "general": UC["general"], "activities": uni_acts,
        "personal_families": sorted(p8dsl.PERSONAL_FAMILIES), "factor_of_family": "verbatim from UC-1.0.0 classifier.py FACTOR_OF_FAMILY (not changed)",
        "stage_aliases": {"%s:%s" % k: v for k, v in sorted(STAGE_TO_UC_RITE.items())}}

    # ---------------- constructs
    def sel(pred): return sorted({c["record_id"] for c in clauses if pred(c)})
    def flds(c):
        acc = set()
        for k in ("ast", "when", "applicability"):
            if c.get(k): acc |= {n for kind, n in p8dsl.fields_of(c[k]) if kind == "field"}
        return acc
    def uc_sel(pred):
        return sorted({c["id"] for a in ucacts.values() for c in a["clauses"] if pred(c)})
    def uc_fields(c):
        out = set()
        def w(x):
            if isinstance(x, list) and x:
                if x[0] in ("in", "flag"): out.add(x[1])
                for y in x[1:]:
                    if isinstance(y, list): w(y)
            return out
        return w(c["ast"]) if c.get("ast") else out
    cons = [
        ("kshaya_paksha", "Fortnight of 13 civil days (caller-declared paksha day count = 13)", sel(lambda c: "paksha_days" in flds(c)), [], "paksha_days (caller-declared integer; personal)"),
        ("event_relative_suspending_window", "W: while an event-relative window holds, named families are suspended (bride entry 16 days, namakarana prescribed day, cradling)", sel(lambda c: c["effect"] == "W"), [], "W effect + @suspends"),
        ("savitri_interval", "Savitri instruction interval after upanayana (stage savitri_upadesha; ALLOW, not suspending)", sel(lambda c: c.get("stage") == "savitri_upadesha"), [], "stage savitri_upadesha + dc upanayana; variant P8V-SB-SAVITRI-INTERVAL"),
        ("performer_state", "Performer/household/mother/wife state inputs", sel(lambda c: any(f.split(".")[0] in ("performer", "wife", "household", "mother", "girl", "student") for f in flds(c))), [], "caller-declared booleans/integers (personal)"),
        ("entry_type", "House-entry type input", sel(lambda c: any(f.startswith("entry.") for f in flds(c))), [], "entry.type / entry.house_is_new"),
        ("source_scoped_exemptions", "E clauses (exemptions) scoped to their own source in the spec layer", sel(lambda c: c["effect"] == "E"), [c for c in uc_sel(lambda c: c["effect"] == "E")], "E @fams (+@when)"),
        ("primary_vs_fallback_window", "Primary prescribed window and fallback clauses", sel(lambda c: "window" in c), [], "@window=primary|fallback; prescribed atom"),
        ("pratikula_embargo", "Embargo after a death in the family (pratikula)", sel(lambda c: "pratikula" in c.get("tags", []) or "pratikula" in (c.get("fams") or [])), [], "pratikula.* fields + variant P8V-PRATIKULA"),
        ("varna_input", "Varna of the performer", sel(lambda c: "performer.varna" in flds(c)), [], "performer.varna"),
        ("birth_order_input", "First-born / eldest", sel(lambda c: flds(c) & {"subject.is_first_born", "groom.is_eldest", "bride.is_eldest", "pregnancy.is_first", "first"}), [], "subject.is_first_born, groom/bride.is_eldest, first"),
        ("sex_input", "Sex of the child", sel(lambda c: "subject.sex" in flds(c)), [], "subject.sex"),
        ("shakha_input", "Veda/shakha of the performer", sel(lambda c: "performer.veda" in flds(c)), [], "performer.veda"),
        ("venus_direction", "Venus in front/left (pratishukra) or side visible", sel(lambda c: flds(c) & {"venus.relative_position", "venus.visible_side"}), [], "venus.relative_position, venus.visible_side (caller-declared)"),
        ("lagna_sets", "Lagna sign sets", sel(lambda c: "lagna" in flds(c)), uc_sel(lambda c: "lagna" in uc_fields(c)), "lagna"),
        ("navamsha_sets", "Navamsha sets", sel(lambda c: "nav" in flds(c)), uc_sel(lambda c: "nav" in uc_fields(c)), "nav"),
        ("tb_general_rules_as_fallback_defaults", "General rules (TB deva/yama etc.) as default support only, never gates", sel(lambda c: c["effect"] == "D"), [], "D effect"),
    ]
    rows = []
    for cid, desc, recids, ucids, enc in cons:
        rows.append({"construct": cid, "description": desc, "encoding": enc, "supporting_record_ids": recids,
                     "supporting_uc_clause_ids": ucids, "support": "TEXT_SUPPORTED" if recids or ucids else "NO_TEXT_SUPPORTS_IT",
                     "n_records": len(recids), "activities": sorted({act_of_rec[x] for x in recids})})
    files["constructs_pass8_final.json"] = {"kind": "constructs_pass8", "version": VERSION, "constructs": rows,
        "no_default_rule_note": "D clauses never vote and never change status; in the unified layer a D clause is listed under 'default_support' only when the activity has no own clause on that factor key; in the spec layer D records are GENERAL_DEFAULT_SUPPORT and the profile result stays NOT_STATED. So a text's silence is still reported as NOT_STATED: the default is shown as context, never used as a gate."}

    # ---------------- ui text lists
    ui = {}
    for act in p8acts:
        core = collections.defaultdict(lambda: collections.Counter()); ext = collections.defaultdict(lambda: collections.Counter())
        for r in corpus:
            if r["activity_id"] != act: continue
            (ext if r["extended_list"] else core)[r["work_key"]][r["pair_support"]] += 1
        ucw = sorted({c["work"] for c in ucacts[act]["clauses"]})
        ui[act] = {"core": [{"work": w, "records_by_pair_support": dict(sorted(v.items())), "records": sum(v.values())} for w, v in sorted(core.items())],
                   "extended": [{"work": w, "records_by_pair_support": dict(sorted(v.items())), "records": sum(v.values())} for w, v in sorted(ext.items())],
                   "uc_1_0_0_works": ucw}
    files["ui_text_lists.json"] = {"kind": "ui_text_lists", "version": VERSION, "switch": "include_extended_list_texts (default TRUE in 8-FINAL, J-62 relayed by J; set false for core-29 only) controls whether 'extended' texts are listed and evaluated", "default_include_extended_list_texts": EXTENDED_DEFAULT, "activities": ui}

    # ---------------- not formalizable
    ext_of = {r["id"]: r["extended_list"] for r in corpus}
    def nf_mode(ext_on):
        keep = lambda d: {k: sorted(x for x in v if ext_on or not ext_of[x]) for k, v in sorted(d.items())}
        nfm, pfm, ngm = (dict((k, v) for k, v in keep(d).items() if v) for d in (nf, pf, ng))
        return {"by_reason": nfm, "counts": {k: len(v) for k, v in nfm.items()}, "total": sum(len(v) for v in nfm.values()),
                "partial_by_reason": pfm, "partial_counts": {k: len(v) for k, v in pfm.items()}, "partial_total": sum(len(v) for v in pfm.values()),
                "non_gating_by_code": ngm, "non_gating_counts": {k: len(v) for k, v in ngm.items()}, "non_gating_total": sum(len(v) for v in ngm.values())}
    files["not_formalizable_pass8.json"] = {"kind": "not_formalizable_pass8", "version": VERSION, "switch_key": DEFAULT_KEY,
        "default_mode": "extended_on" if EXTENDED_DEFAULT else "extended_off",
        "extended_off": nf_mode(False), "extended_on": nf_mode(True),
        "note": "by_reason = gating records with no executable clause under the default switch key 1111, grouped by blocker code; partial = some clauses executable (blocker = first X code or the NOT_STATED terms); non_gating = formalized as non-gating (not a time rule). extended_off = core-29 texts only."}

    # ---------------- clause deltas vs 1.0.2 and UC
    deltas = []
    acts102 = collections.defaultdict(list)
    for r in corpus102["records"]: acts102[r["activity_id"]].append(r)
    for act in PRIORITY + [a for a in sorted(set(p8acts) | set(acts102)) if a not in PRIORITY]:
        if act not in ucacts and act not in acts102: continue
        r102 = acts102.get(act, [])
        p8 = [r for r in corpus if r["activity_id"] == act]
        p8c = [c for c in clauses if act_of_rec[c["record_id"]] == act]
        def ex_counts(rs, ext):
            rs = [r for r in rs if ext or not r["extended_list"]]
            return {"records": len(rs), "gating_direct": sum(r["role"] == "GATING_CONDITION" for r in rs),
                    "gating_direct_executable": sum(r["role"] == "GATING_CONDITION" and r["execution_state"] == "EXECUTABLE" for r in rs),
                    "gating_direct_partial": sum(r["role"] == "GATING_CONDITION" and r["execution_state"] == "PARTIAL" for r in rs),
                    "non_resolving": sum(r["role"] == "NON_RESOLVING_EVIDENCE" for r in rs),
                    "non_gating": sum(r["role"] == "NON_GATING" for r in rs), "default_support": sum(r["role"] == "GENERAL_DEFAULT_SUPPORT" for r in rs)}
        deltas.append({"activity": act, "priority": act in PRIORITY,
            "v1_0_2": {"records": len(r102), "gating": sum(r.get("role") == "GATING_CONDITION" for r in r102),
                       "gating_executable": sum(r.get("role") == "GATING_CONDITION" and r.get("execution_state") == "EXECUTABLE" for r in r102)},
            "uc_1_0_0_clauses": dict(sorted(collections.Counter(c["effect"] for c in ucacts.get(act, {"clauses": []})["clauses"]).items())),
            "pass8_added_extended_off": ex_counts(p8, False), "pass8_added_extended_on": ex_counts(p8, True),
            "pass8_clauses_by_effect": dict(sorted(collections.Counter(c["effect"] for c in p8c).items())),
            "unified_clause_total_extended_on": len(ucacts.get(act, {"clauses": []})["clauses"]) + sum(c["effect"] in GATING_EFFECTS | {"D"} for c in p8c)})
    # 8-FINAL: compare with 8-CORE-1.0.0 (read-only) and add the overlay clause counts
    core8_d = {d["activity"]: d for d in load(CORE8 / "clause_deltas.json")["activities"]}
    ov_by_act = collections.Counter(act_of_rec[c["record_id"]] for c in clauses if c["record_id"] in overlay and c["effect"] in GATING_EFFECTS | {"D"})
    for d in deltas:
        c8 = core8_d.get(d["activity"])
        d["overlay_gating_clauses"] = ov_by_act.get(d["activity"], 0)
        d["core8"] = None if c8 is None else {"pass8_added_extended_off": c8["pass8_added_extended_off"], "pass8_added_extended_on": c8["pass8_added_extended_on"],
                                               "pass8_clauses_by_effect": c8["pass8_clauses_by_effect"], "unified_clause_total_extended_on": c8["unified_clause_total_extended_on"]}
        def g(mode, key):
            return d["pass8_added_" + mode][key] - (c8["pass8_added_" + mode][key] if c8 else 0)
        d["gain_vs_8_core"] = {m: {k: g(m, k) for k in ("records", "gating_direct", "gating_direct_executable", "gating_direct_partial", "non_resolving", "non_gating")}
                               for m in ("extended_off", "extended_on")}
        d["gain_vs_8_core"]["unified_clause_total_extended_on"] = d["unified_clause_total_extended_on"] - (c8["unified_clause_total_extended_on"] if c8 else len(ucacts.get(d["activity"], {"clauses": []})["clauses"]))
    prio_table = [{"activity": d["activity"], "unified_clauses_8_core": d["core8"]["unified_clause_total_extended_on"] if d["core8"] else None,
                   "unified_clauses_8_final": d["unified_clause_total_extended_on"], "gain": d["gain_vs_8_core"]["unified_clause_total_extended_on"],
                   "executable_gating_records_gain_off": d["gain_vs_8_core"]["extended_off"]["gating_direct_executable"],
                   "executable_gating_records_gain_on": d["gain_vs_8_core"]["extended_on"]["gating_direct_executable"],
                   "overlay_gating_clauses": d["overlay_gating_clauses"]} for d in deltas if d["priority"]]
    files["clause_deltas.json"] = {"kind": "clause_deltas_pass8", "version": VERSION, "order": "priority activities first (%s), then alphabetical" % ", ".join(PRIORITY),
        "priority_gain_table": prio_table, "activities": deltas,
        "note": "unified_clause_total_extended_on = UC-1.0.0 clauses + pass-8 gating/D clauses (DSL + correction overlays); gain_vs_8_core compares with architecture_pass8/clause_deltas.json (8-CORE-1.0.0)"}

    # ---------------- counts
    def cnt(ext):
        rs = [r for r in corpus if ext or not r["extended_list"]]
        return {"records": len(rs), "formalized_executable": sum(r["execution_state"] == "EXECUTABLE" for r in rs),
                "formalized_partial": sum(r["execution_state"] == "PARTIAL" for r in rs),
                "not_formalized": sum(r["execution_state"] == "NOT_FORMALIZED" for r in rs),
                "non_gating": sum(r["role"] == "NON_GATING" for r in rs), "default_support_only": sum(r["role"] == "GENERAL_DEFAULT_SUPPORT" for r in rs),
                "by_role": dict(sorted(collections.Counter(r["role"] for r in rs).items())),
                "decides_in_spec": sum(r["decides_in_spec_layer"] for r in rs)}
    files["counts_pass8_final.json"] = {"kind": "counts_pass8", "version": VERSION, "extended_off": cnt(False), "extended_on": cnt(True),
        "clauses_by_effect": dict(sorted(collections.Counter(c["effect"] for c in clauses).items())),
        "complete_profiles": {m: {k: cert_counts[m][k]["COMPLETE"] for k in KEYS} for m in cert_counts},
        "profiles": len(profiles), "variant_groups": len(vg),
        "corrections": {"total": len(corr_log), "applied": files["corrections_log.json"]["applied"], "rejected": files["corrections_log.json"]["rejected"]}}
    core8_c = load(CORE8 / "counts_pass8.json")
    cc = files["counts_pass8_final.json"]
    def diff(a, b):
        out = {}
        for k in sorted(set(a) | set(b)):
            x, y = a.get(k, 0), b.get(k, 0)
            out[k] = diff(x, y) if isinstance(x, dict) or isinstance(y, dict) else x - y
        return out
    cc["default_mode"] = "extended_on" if EXTENDED_DEFAULT else "extended_off"
    cc["core_8"] = {"version": "8-CORE-1.0.0", "extended_off": core8_c["extended_off"], "extended_on": core8_c["extended_on"],
                    "clauses_by_effect": core8_c["clauses_by_effect"], "profiles": core8_c["profiles"], "variant_groups": core8_c["variant_groups"],
                    "corrections": core8_c["corrections"]}
    cc["delta_vs_8_core"] = {"extended_off": diff(cc["extended_off"], core8_c["extended_off"]), "extended_on": diff(cc["extended_on"], core8_c["extended_on"]),
                             "clauses_by_effect": diff(cc["clauses_by_effect"], core8_c["clauses_by_effect"]),
                             "profiles": cc["profiles"] - core8_c["profiles"], "variant_groups": cc["variant_groups"] - core8_c["variant_groups"]}
    r102 = corpus102["records"]
    cc["v1_0_2"] = {"version": "7D-FINAL-1.0.2", "records": len(r102),
                    "by_execution_state": dict(sorted(collections.Counter(str(r.get("execution_state")) for r in r102).items())),
                    "gating": sum(r.get("role") == "GATING_CONDITION" for r in r102),
                    "gating_executable": sum(r.get("role") == "GATING_CONDITION" and r.get("execution_state") == "EXECUTABLE" for r in r102)}
    cc["delta_vs_1_0_2"] = {m: {"records_added": cc[m]["records"], "executable_added": cc[m]["formalized_executable"],
                                "gating_added": cc[m]["by_role"].get("GATING_CONDITION", 0)} for m in ("extended_off", "extended_on")}
    cc["delta_vs_1_0_2"]["overlay_records"] = len(overlay); cc["delta_vs_1_0_2"]["overlay_gating_clauses"] = sum(ov_by_act.values())
    cc["records_by_source_set"] = dict(sorted(collections.Counter(r["source_set"] for r in corpus).items()))
    cc["new_vs_8_core_records"] = {"core_29": sum(1 for r in corpus if r["id"] not in core8_ids and not r["extended_list"]),
                                   "extended": sum(1 for r in corpus if r["id"] not in core8_ids and r["extended_list"])}

    # ---------------- evaluation spec (json)
    caller_fields = sorted({n for c in clauses for k in ("ast", "when", "applicability") if c.get(k)
                            for kind, n in p8dsl.fields_of(c[k]) if kind == "field" and n not in SKY})
    events = sorted({n for c in clauses for k in ("ast", "when", "applicability") if c.get(k) for kind, n in p8dsl.fields_of(c[k]) if kind == "event"})
    files["evaluation_spec_pass8_final.json"] = {"kind": "evaluation_spec", "version": VERSION, "base_versions": {"spec_1_0_2": "7D-FINAL-1.0.2", "unified": "UC-1.0.0"},
        "arithmetic": {"numbers": "int and fractions.Fraction only", "jd": "JD doubles converted with Fraction(x) (exact) before comparison",
                       "rational_input": {"numerator": "decimal string", "denominator": "positive decimal string"}, "floats_in_artifacts": False},
        "logic": "three-valued: true / false / unknown (missing fact or NOT_STATED term); unknown never becomes allow",
        "ast_nodes": {
            "and": "[and,[x..]] false if any false, else unknown if any unknown", "or": "[or,[x..]] true if any true, else unknown if any unknown",
            "not": "[not,x]", "in": "[in,field,values] type-strict membership; field 'segments' = any named segment present",
            "flag": "[flag,name] sky flag; 'first' from caller", "undef": "[undef,term] NOT_STATED, always unknown",
            "cmp": "[cmp,field,op,q] exact rational <,<=,>,>=", "par": "[par,field,even|odd]",
            "dc": "[dc,event,in|par|cmp|el,arg] day ordinal from event civil date; A = elapsed+1, B = elapsed; el = elapsed (reading-free); candidate before event -> false (J-44)",
            "yr": "[yr,who,birth|conception|unstated|either,kind,arg] caller year ordinals (J-32); unstated enumerated (J-33)",
            "yghat": "[yghat,yoga,g] s < yoga_start + g/60", "yfrac": "[yfrac,yoga,n,d] s < ys + (ye-ys)*n/d (UC)", "tghat": "[tghat,g] s < tithi_start + g/60",
            "sunoff": "[sunoff,a,b] (Moon nak - Sun nak) mod 27 in [a,b]", "janma": "[janma,nak|tithi|rashi|masa|day] caller birth data vs sky",
            "dfrac": "[dfrac,n,d] s < sunrise + (sunset-sunrise)*n/d (8-FINAL)",
            "dpart": "[dpart,day|night,a,b,d] s in [start+(end-start)*a/d, start+(end-start)*b/d); day = sunrise..sunset, night = sunset..next sunrise (8-FINAL; muhurta = 1/15 per NP 1.56.226)",
            "nfrac": "[nfrac,nak,a,b] Moon in nak and s in [ns+(ne-ns)*a/60, ns+(ne-ns)*b/60), ns/ne = start/end of the Moon's current nakshatra (MC 6.51 scaling) (8-FINAL)",
            "moonhouse": "[moonhouse,vals] ((Moon sign - lagna sign) mod 12) + 1 in vals (8-FINAL)",
            "joff": "[joff,rashi,vals] ((Moon sign - janma.moon_sign) mod 12)+1 in vals; [joff,tara,vals] (((nak - janma.nakshatra) mod 27) mod 9)+1 in vals; missing birth fact -> unknown (8-FINAL)",
            "prescribed": "a same-source @window=primary clause holds", "switch": "[switch,flag,on,off] evidence switch", "true": "", "false": "", "cond": "unknown (UC)"},
        "sky_fields": sorted(SKY), "sky_flags": ["ama", "pur", "adhika", "hari", "sankranti", "day", "night", "forenoon", "afternoon", "abhijit"],
        "sky_instants": {"s": "instant (JD, exact rational)", "day_start": "sunrise of the sunrise-day holding s", "day_end": "sunset of that day",
                         "next_day_start": "next sunrise", "nak_start": "start of the Moon's current nakshatra", "nak_end": "end of it",
                         "yoga_start": "UC", "yoga_end": "UC", "tithi_start": "8-CORE"},
        "caller_fields": sorted(set(caller_fields) | {"events.<name>", "primary_window_impossible", "janma.nakshatra", "janma.tithi_number", "janma.moon_sign", "janma.masa", "janma.is_birthday",
                                          "subject.year_ordinal_from_birth", "subject.year_ordinal_from_conception", "girl.year_ordinal_from_birth", "groom.year_ordinal_from_birth", "first"}),
        "events": events,
        "effects": {"A": "allow list (J-1)", "R": "require (text says only/excludes rest; J-20)", "F": "forbid", "E": "exemption @fams (+@when)", "W": "suspending window @suspends",
                    "O": "override (UC)", "D": "default support, never votes (J-39)", "N": "non-gating", "X": "not formalizable (blocker)", "S": "support (UC)"},
        "spec_layer": {"unit": "profile = activity::work::witness::layer", "deciding_records": "pair_support == direct_activity and role GATING_CONDITION",
                       "certificates": ["COMPLETE", "PARTIAL", "UNRESOLVED", "NO_RESOLVING_EVIDENCE", "NO_GATING_CONDITION", "NO_GATING_CONDITION_DEFAULT_SUPPORT_ONLY", "EXCLUDED_EXTENDED_LIST_OFF"],
                       "clause_outcomes": ["ALLOW_MATCHED", "ALLOW_NOT_MATCHED", "REQUIREMENT_MET", "REQUIREMENT_UNMET", "FORBID_MATCHED", "FORBID_NOT_TRIGGERED", "MISSING_FACT", "NOT_APPLICABLE", "EXEMPTED"],
                       "priority": ["no applicable -> NOT_STATED/NO_APPLICABLE_RULE", "FORBIDDEN (FORBID_MATCHED|REQUIREMENT_UNMET)", "UNKNOWN/MISSING_FACT", "ALLOWED", "EXEMPTED", "NOT_STATED/ALL_APPLICABLE_RULES_SILENT"],
                       "scoping": "E, W, fallback act only inside their own profile (J-38)",
                       "dimensions": ["reading A/B when a dc node and an event date are present", "year_basis when a yr-unstated node is present", "every in-profile variant group not selected"],
                       "variant": "outcomes differ across dimensions -> VARIANT with deciding_dimensions; no default option"},
        "unified_layer": {"policy": "UC-1.0.0 classifier.py ported unchanged: factor key = sorted FACTOR_OF_FAMILY(families); one vote per work per key; forbid/allow/unknown/unlisted; unanimous/majority/tie/fail/unlisted/condition; override on panchanga keys; not_now > contested > doable; grade A/B/C",
                          "parity": "validate_pass8 compares with astro classifier.verdict (pass-8 clauses off)",
                          "extensions": {"exemption": "UC E presence rule kept for UC clauses; pass-8 E unconditional = presence, @when per instant (J-37); global per activity (J-38); tags target tagged clauses",
                                         "suspension": "W true -> clauses whose families all lie in @suspends are off at that instant",
                                         "primary_fallback": "fallback clauses off while a same-work primary holds; otherwise unknown until primary_window_impossible is declared (J-51)",
                                         "default_support": "D listed in default_support only where the activity has no own clause on that key (J-39)",
                                         "variants": "enumerated (cap 16384, J-63; 8-CORE 4096); single-option groups get NOT_ADOPTED (J-47); differing status/grade -> 'variant'",
                                         "stages": "pass-8 stages: alias to UC rite or own rite (J-45)", "extended": "pass-8 extended_list clauses only with include_extended_list_texts"},
                          "statuses": ["doable", "contested", "not_now", "variant", "variant_unenumerated"]},
        "switches": {"order": SWITCH_FLAGS, "default_key": DEFAULT_KEY, "include_extended_list_texts": EXTENDED_DEFAULT,
                     "include_extended_list_texts_note": "default ON (J-62, decision relayed by J on 2026-11-27); callers set it false to evaluate the core-29 texts only; both modes are validated", "include_modern_and_documentary_profiles": False,
                     "modern_note": "0 pass-8 records are modern; UC-1.0.0 already excludes 141 modern records at compile time, so the modern switch has no effect in pass 8"},
        "windows": "scan_pass8_final.py: UC sky timelines + pass-8 sky fields; segments cut at every transition incl. Sun nakshatra, Jupiter pada and every ghatika value used; equal neighbours merged",
        "excluded_factors": "choghadiya, rahu kaal, hora (as time-of-day): not used (no pass-8 text ties them to an activity); Gulika: X GULIKA_CONVENTION_NOT_STATED (J-59)",
        "visha_ghati_tables": {"policy": "kept per work, never merged (report_ra item 19)",
            "MC_6_49_51": {"status": "EXECUTABLE (VIVAH-005, NEW_GRAIN_EATING-001-P3C04 overlays)", "unit": "ghati of a 60-ghati star, scaled by the star's span (MC 6.51)", "duration_ghati": 4,
                           "start_ghati": {"Revati": 30, "Punarvasu": 30, "Krittika": 30, "Magha": 30, "Rohini": 40, "Ashlesha": 32, "Ashvini": 50, "UttaraPhalguni": 18, "Shatabhisha": 18,
                                           "PurvaPhalguni": 20, "Chitra": 20, "UttaraAshadha": 20, "Pushya": 20, "Vishakha": 14, "Swati": 14, "Mrigashira": 14, "Jyeshtha": 14, "Ardra": 21,
                                           "Hasta": 21, "PurvaBhadrapada": 16, "UttaraBhadrapada": 24, "PurvaAshadha": 24, "Bharani": 24, "Anuradha": 10, "Dhanishtha": 10, "Shravana": 10, "Mula": 56}},
            "NP_1_56_464_468": {"status": "NOT_STATED: scaling not stated in NP (VIVAH-139 X ARITHMETIC_NOT_FULLY_STATED)", "duration_ghati": 4,
                                "start_ghati": {"Ashvini": 50, "Bharani": 24, "Krittika": 30, "Rohini": 54, "Mrigashira": 13, "Ardra": 21, "Punarvasu": 30, "Pushya": 20, "Ashlesha": 32,
                                                "Magha": "30 (W: e-text corrupt)", "PurvaPhalguni": 20, "UttaraPhalguni": 18, "Hasta": 21, "Chitra": 20, "Swati": 14, "Vishakha": 14, "Anuradha": 10,
                                                "Jyeshtha": 14, "Mula": "NOT_STATED (reading unclear)", "PurvaAshadha": 24, "UttaraAshadha": 20, "Shravana": 10, "Dhanishtha": 10,
                                                "Shatabhisha": "18 (W: read gajendavah)", "PurvaBhadrapada": 16, "UttaraBhadrapada": 24, "Revati": 30}}},
        "report_ra_items_15_22": {
            "15": "asta/combustion and balya/vrddha states are caller-declared planet.* booleans (astronomical input); no orb is computed (no text states one)",
            "16": "observational inputs are caller-declared: omens.favourable, omens.favourable_at_entry, portents.present, moon.risen_after_sunset, herbs.appeared, sun.shines_on_great_tree_tops, sky.stars_fading; direction of travel = dir; Venus side = ven",
            "17": "regional preference (NS 29.145 / VIVAH-033): region.name is a caller flag; godhuli/Abhijit praise is NON_GATING:REGIONAL_PREFERENCE (praise, not a gate); no modern N/S preset",
            "18": "door/deity/direction inputs are caller-declared (direction.faces_vatsa, well.location, deity.name, deity.is_female, dir); MC 12.15-17 door table and the Rahu-mukha table stay ANNOTATION (no door-orientation construct)",
            "19": "visha-ghati: MC table executable (nfrac); NP table recorded, scaling NOT_STATED; see visha_ghati_tables",
            "20": "MC 5.57 Veda lists re-mapped to upanayana (VEDARAMBHA-001 overlay, keyed by performer.veda, syn switch)",
            "21": "day-span tests caller-declared (day.touched_by_two_nakshatras, day.touched_by_two_tithis, day.tithi_kshaya, tithi.touches_three_days, day.pradosha); Gulika point X GULIKA_CONVENTION_NOT_STATED",
            "22": "PROPERTY_PURCHASE-001-P3C02 overlay A planet.vara_lord_in_lagna (caller-declared); pair support stays contextual -> NON_RESOLVING (never decides in the spec layer)"},
        "conflicts": "variants_pass8_final.json conflicts_register (P8-C01..C05): competing votes, no tie-breaker",
        "judgment_calls": "SPEC_PASS8.md J-32..J-51 (8-CORE, kept) + SPEC_PASS8_FINAL.md J-52..J-63"}

    # ---------------- write
    out.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for name in sorted(files):
        b = dump(files[name]); (out / name).write_bytes(b); hashes[name] = sha_bytes(b)
    man = {"kind": "build_manifest_pass8_final", "version": VERSION, "artifacts": hashes,
           "dsl_files": {f.name: sha_file(f) for f in sorted((ROOT / "formalization").glob("*.dsl"))},
           "build_scripts": {p.name: sha_file(p) for p in sorted(HERE.glob("*.py"))}}
    (out / "build_manifest_pass8_final.json").write_bytes(dump(man))
    return files

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=str(ROOT))
    a = ap.parse_args()
    f = build(Path(a.out))
    print(json.dumps(f["counts_pass8_final.json"], indent=1))
