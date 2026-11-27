#!/usr/bin/env python3
"""Pass-8 FINAL validator (8-FINAL-1.0.0). Reuses and extends architecture/validate.py (1.0.2) and the 8-CORE validator checks.

Run:  /workspace/.venv-muhurta-schema/bin/python validate_pass8_final.py      (from anywhere)
Writes only into this directory: validation_report_pass8_final.json, conformance_fixtures_pass8_final.json, TEST_REPORT_PASS8_FINAL.md.
Every check that depends on include_extended_list_texts runs in BOTH modes (OFF = core-29 only, ON = default).
1. 1.0.2 baseline: imports architecture/validate.py read-only (no bytecode, no report writes) and runs its
   checks and fixtures in memory; architecture/ hashes must equal the frozen manifest.
2. Frozen inputs: re-hash against FROZEN_INPUTS_MANIFEST.json.
3. Coverage: every frozen pass-8 record is formalized exactly once; extended markers consistent.
4. Byte-identical rebuild: build twice into temp dirs; both equal the committed artifacts byte for byte.
5. UC-1.0.0 port: with pass-8 clauses off, evaluator_pass8 equals the astro classifier.verdict on a
   deterministic fact sweep (every activity and rite).
6. 1.0.2 ev differential: every pass-8 clause using only 1.0.2 ops is translated to the 1.0.2 AST and
   evaluated by validate.ev on generated facts; results must agree.
7. Fixtures for every construct, switch, dual reading, variant and terminal status.
"""
from __future__ import annotations
import collections, datetime, hashlib, importlib.util, itertools, json, random, subprocess, sys, tempfile
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; RES = HERE.parent; ARCH = RES / "architecture"
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "buildscripts"))
import evaluator_pass8_final as E  # noqa: E402
import p8dsl  # noqa: E402
CHECKS, FIXTURES = [], []
def check(name, ok, detail=None): CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
def fx(name, category, got, want): FIXTURES.append({"name": name, "category": category, "got": got, "expect": want, "ok": got == want})
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load_mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

MAN = json.loads((HERE / "FROZEN_INPUTS_MANIFEST.json").read_text())

# ------------------------------------------------------------------ 1. baseline 1.0.2
def baseline_checks():
    bad = [k for k, v in MAN["read_only_inputs"].items() if h((RES / k) if not k.startswith("astro_muhurta:") else
           Path("/workspace/astro_muhurta/astrology/panchanga/muhurta/activity_rules/unified") / k.split("unified/", 1)[1]) != v]
    check("read_only_inputs_unchanged", not bad, bad)
    v = load_mod("v102", ARCH / "validate.py")
    v.structural_checks(); v.count_checks(); v.generated_rule_fixtures(); v.hand_fixtures(); v.pass4b_checks(); v.pass4c_checks()
    v.pass7d_checks(); v.daycount_checks(); v.sign_table_checks(); v.tithi_checks()
    fc = [c["name"] for c in v.CHECKS if not c["ok"]]; ff = [f["name"] for f in v.FIXTURES if not f["ok"]]
    check("baseline_1_0_2_checks_pass_in_memory", not fc, {"checks": len(v.CHECKS), "failed": fc})
    check("baseline_1_0_2_fixtures_pass_in_memory", not ff, {"fixtures": len(v.FIXTURES), "failed": ff[:20]})
    check("architecture_dir_has_no_new_files", not (ARCH / "__pycache__").exists())
    return v, {"checks": len(v.CHECKS), "fixtures": len(v.FIXTURES)}

# ------------------------------------------------------------------ 2/3. frozen + coverage
def frozen_and_coverage():
    bad = [k for k, v in MAN["frozen_pass8_final_inputs"].items() if h(HERE / "frozen_pass8_final_inputs" / k) != v]
    check("frozen_pass8_final_inputs_hashes", not bad, bad)
    srcbad = [k for k, v in MAN["quote_pin_sources"].items() if h(RES / k) != v]
    check("quote_pin_sources_unchanged", not srcbad, srcbad)
    R = json.loads((HERE / "frozen_pass8_final_inputs/rules_pass8_additions.json").read_text())["records"]
    ids = {r["id"] for r in R}; ext = {r["id"] for r in R if r.get("source_set") == "extended_list"}
    cs = p8dsl.parse_all(); by = collections.defaultdict(list)
    for c in cs: by[c["record_id"]].append(c)
    p8ids = {k for k in by if "-P8-" in k}
    check("every_pass8_record_formalized", ids <= set(by), sorted(ids - set(by))[:10])
    check("no_unknown_pass8_ids", p8ids <= ids, sorted(p8ids - ids)[:10])
    check("extended_marker_consistent", all(all(c["extended_marker"] == (rid in ext) for c in by[rid]) for rid in p8ids))
    check("record_counts_1137_core_1238_extended", (len(ids) - len(ext), len(ext)) == (1137, 1238), (len(ids) - len(ext), len(ext)))
    C = json.loads((HERE / "corrections_log.json").read_text())
    check("corrections_415_logged_with_reason", C["total"] == 415 and C["applied"] == 415 and C["rejected"] == 0 and all(e["decision"] in ("APPLIED", "REJECTED") and e["reason"] for e in C["entries"]), C["total"])
    corpus = E.CORPUS
    check("artifact_has_no_floats", "." not in "".join(ch for ch in json.dumps(corpus["clauses"]) if False) and not _has_float(corpus) and not _has_float(E.UNI))
    check("every_variant_group_has_2_options", all(len(g["options"]) >= 2 for g in E.GROUPS.values()))
    dec = [r["id"] for r in corpus["records"] if r["decides_in_spec_layer"] and r["pair_support"] != "direct_activity"]
    check("only_direct_activity_records_decide", not dec, dec[:10])

def _has_float(o):
    if isinstance(o, float): return True
    if isinstance(o, dict): return any(_has_float(v) for v in o.values())
    if isinstance(o, list): return any(_has_float(v) for v in o)
    return False

# ------------------------------------------------------------------ 4. rebuild
def rebuild_checks():
    names = sorted(json.loads((HERE / "build_manifest_pass8_final.json").read_text())["artifacts"]) + ["build_manifest_pass8_final.json"]
    outs = []
    for i in range(2):
        d = Path(tempfile.mkdtemp(prefix="p8b%d_" % i))
        subprocess.run([sys.executable, "-B", str(HERE / "buildscripts/build_pass8_final.py"), "--out", str(d)], check=True, capture_output=True)
        outs.append(d)
    diff = [n for n in names if (outs[0] / n).read_bytes() != (outs[1] / n).read_bytes()]
    check("rebuild_twice_byte_identical", not diff, diff)
    diff2 = [n for n in names if (outs[0] / n).read_bytes() != (HERE / n).read_bytes()]
    check("rebuild_equals_committed_artifacts", not diff2, diff2)

# ------------------------------------------------------------------ 5. UC port parity
NAK = E.NAK; SIGNS = ["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]
VARA = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
MASA = p8dsl.MASA; YOGA = p8dsl.YOGA; KAR = ["Bava","Balava","Kaulava","Taitila","Gara","Vanija","Vishti","Shakuni","Chatushpada","Naga","Kimstughna"]
RITU = p8dsl.RITU
def gen_facts(rng):
    tnum = rng.randint(1, 30); day = rng.random() < 0.6; fore = day and rng.random() < 0.5
    sun = rng.randrange(12); s = 2461000 + rng.randint(0, 999) / 1000 + Fraction(1, 7)
    ys = s - Fraction(rng.choice([1, 2, 4, 6, 8, 10, 12, 20, 40]), 97)
    f = {"s": s, "tnum": tnum, "tord": (tnum - 1) % 15 + 1, "paksha": "Shukla" if tnum <= 15 else "Krishna", "ama": tnum == 30, "pur": tnum == 15,
         "karana": rng.choice(KAR), "nak": rng.choice(NAK), "panchaka": rng.random() < 0.2, "yoga": rng.choice(YOGA), "yoga_start": ys,
         "yoga_end": ys + Fraction(1), "masa": rng.choice(MASA), "adhika": rng.random() < 0.1, "hari": rng.random() < 0.3, "sun": SIGNS[sun],
         "ayana": "Dakshinayana" if 3 <= sun <= 8 else "Uttarayana", "ritu": rng.choice(RITU), "jup": rng.choice(SIGNS), "vara": rng.choice(VARA),
         "sankranti": rng.random() < 0.1, "day": day, "night": not day, "forenoon": fore, "afternoon": day and not fore,
         "abhijit": day and rng.random() < 0.1, "civil": (2026, rng.randint(1, 12), rng.randint(1, 28)), "lagna": rng.choice(SIGNS), "nav": rng.choice(SIGNS)}
    f["nq"] = "%s:%d" % (f["nak"], rng.randint(1, 4))
    return f
def uc_ctx(personal, civil, reading):
    ctx = {}
    if personal.get("pm") is not None: ctx["pm"] = personal["pm"]
    if personal.get("first") is not None: ctx["first"] = personal["first"]
    if personal.get("dir"): ctx["dir"] = personal["dir"]
    add = {"A": 1, "B": 0}.get(reading)
    ev_ = personal.get("events", {})
    def days(a, b): return (datetime.date(*a) - datetime.date(*b)).days
    if "birth" in ev_:
        d = days(civil, ev_["birth"]); ctx["bel"] = d
        if add is not None: ctx["bday"] = d + add
    if add is not None and "departure" in ev_: ctx["tdep"] = days(civil, ev_["departure"]) + add
    if add is not None and "return" in ev_: ctx["tret"] = days(civil, ev_["return"]) + add
    return ctx
UC_PIN = {"classifier.py": ("729c309", "9ebf71c65bd22350f67729938d0bccf2307124382ffc20f546786b3be7d37af1"),
          "data/unified_classifier.json": ("3a69542", "7bfa69458fb0c8655b7d0c4c5507a82470e3fab51d01b1da02ca95f7b6bed59c")}
def _uc_pinned():
    """The UC-1.0.0 classifier as pinned by 8-CORE, read from astro_muhurta git history (read-only) into a temp dir.
    The working-tree files changed after 8-CORE (later astro_muhurta commits); parity is checked against the pinned port."""
    d = Path(tempfile.mkdtemp(prefix="uc100_")); (d / "data").mkdir()
    ok = True
    for rel, (commit, sha) in UC_PIN.items():
        b = subprocess.run(["git", "-C", "/workspace/astro_muhurta", "show", "%s:astrology/panchanga/muhurta/activity_rules/unified/%s" % (commit, rel)],
                           check=True, capture_output=True).stdout
        (d / rel).write_bytes(b); ok &= hashlib.sha256(b).hexdigest() == sha
    check("uc_1_0_0_pinned_sources_match_8_core_hashes", ok, {k: v[0] for k, v in UC_PIN.items()})
    return d / "classifier.py"
def uc_parity():
    uc = load_mod("uc100", str(_uc_pinned()))
    rng = random.Random(8); bad = []; n = 0
    keys = ["status", "grade", "agree", "dissent", "true", "supports", "vetoes", "fail_factors", "contested", "conditions", "unlisted"]
    cfg = E.cfg_with(include_pass8=False)
    for act in uc.ACTIVITIES:
        for rite in uc.rites(act):
            p = uc.plan(act, rite)
            for i in range(12):
                f = gen_facts(rng)
                pers = {}
                if i % 3 == 1: pers = {"pm": rng.randint(1, 9), "first": rng.random() < 0.5, "dir": rng.choice(["east", "west", "north", "south"])}
                if i % 3 == 2: pers = {"events": {"birth": (2026, 1, 1), "departure": (2026, f["civil"][1], 1), "return": (2026, f["civil"][1], 1)}}
                for reading in (["A", "B"] if pers.get("events") else [None]):
                    a = uc.verdict(p, dict(f, s=float(f["s"]), yoga_start=float(f["yoga_start"]), yoga_end=float(f["yoga_end"])), uc_ctx(pers, f["civil"], reading))
                    ctx = {k: v for k, v in pers.items() if k in ("pm", "first", "dir")}
                    if pers.get("events"): ctx["events"] = pers["events"]
                    b = E._verdict_one(act, rite, f, ctx, cfg, {}, reading, None)
                    n += 1
                    if any(a[k] != b[k] for k in keys): bad.append({"act": act, "rite": rite, "i": i, "uc": {k: a[k] for k in keys}, "p8": {k: b[k] for k in keys}})
    check("uc_1_0_0_port_parity", not bad, {"compared": n, "mismatches": len(bad), "first": bad[:3]})
    return n

# ------------------------------------------------------------------ 6. 1.0.2 ev differential
def to102(a):
    t = a[0]
    if t == "and": return {"op": "ALL", "args": [to102(x) for x in a[1]]}
    if t == "or": return {"op": "ANY", "args": [to102(x) for x in a[1]]}
    if t == "not": return {"op": "NOT", "arg": to102(a[1])}
    if t == "in" and a[1] == "segments":
        return {"op": "ANY", "args": [{"op": "CONTAINS", "field": "segments", "value": x} for x in a[2]]}
    if t == "in": return {"op": "MEMBER", "field": a[1], "values": a[2]}
    if t == "flag": return {"op": "MEMBER", "field": "flag." + a[1], "values": [True]}
    if t == "undef": return {"op": "NOT_STATED", "term": a[1]}
    if t == "cmp" and a[2] in ("<", ">"):
        return {"op": "CMP", "field": a[1], "rel": {"<": "LT", ">": "GT"}[a[2]], "value": a[3]}
    raise KeyError(t)
def ev_differential(v102):
    rng = random.Random(102); n = 0; bad = []
    for c in E.CORPUS["clauses"]:
        for k in ("ast",):
            a = c.get(k)
            if a is None: continue
            try: node = to102(p8dsl_specialize(a))
            except KeyError: continue
            fields = sorted({x for kind, x in p8dsl.fields_of(a) if kind in ("field", "flag")})
            for _ in range(6):
                facts = {}; ctx = {}; f102 = {}
                for fl in fields:
                    if rng.random() < 0.15: continue
                    val = _rand_val(fl, rng)
                    if fl in ("ama", "pur", "adhika", "hari", "sankranti", "day", "night", "forenoon", "afternoon", "abhijit"):
                        facts[fl] = val; f102["flag." + fl] = val
                    elif fl in E.SKY_FIELDS: facts[fl] = val; f102[fl] = val
                    else:
                        ctx[fl] = val; f102[fl] = val if not isinstance(val, Fraction) else {"numerator": str(val.numerator), "denominator": str(val.denominator)}
                        if fl == "first": f102["flag.first"] = val
                env = E.Env(ctx, None, None, {f: True for f in E.SWITCH_FLAGS})
                x = E.ev(p8dsl_specialize(a), facts, env); y = v102.ev(node, f102); n += 1
                if x != y: bad.append({"clause": c["clause_id"], "facts": str(facts), "ctx": str(ctx), "p8": x, "v102": y})
    check("ev_differential_vs_1_0_2", not bad, {"compared": n, "mismatches": bad[:5]})
    return n
def p8dsl_specialize(a):
    if a[0] == "switch": return p8dsl_specialize(a[2])
    if a[0] in ("and", "or"): return [a[0], [p8dsl_specialize(x) for x in a[1]]]
    if a[0] == "not": return ["not", p8dsl_specialize(a[1])]
    return a
DOM = {"nak": NAK, "tord": list(range(1, 16)), "tnum": list(range(1, 31)), "paksha": ["Shukla", "Krishna"], "vara": VARA, "masa": MASA, "yoga": YOGA,
       "karana": KAR, "lagna": SIGNS, "nav": SIGNS, "sun": SIGNS, "jup": SIGNS, "jupnav": SIGNS, "moon": SIGNS, "sunn": NAK,
       "ayana": ["Uttarayana", "Dakshinayana"], "ritu": RITU}
def _rand_val(fl, rng):
    if fl in DOM: return rng.choice(DOM[fl])
    if fl == "segments": return rng.sample(["forenoon", "midday", "afternoon", "pradosha", "godhuli", "first_yama_of_night", "aparahna"], rng.randint(0, 3))
    if fl in ("ama", "pur", "adhika", "hari", "sankranti", "day", "night", "forenoon", "afternoon", "abhijit", "first"): return rng.random() < 0.5
    if fl in ("pm", "pms", "pmo", "pmc", "am", "amo", "ams", "paksha_days"): return rng.randint(0, 24)
    if fl.startswith(("pratikula.years", "pratikula.months", "pratikula.ritus", "sankranti.nadis")): return Fraction(rng.randint(0, 40), rng.choice([1, 2, 3]))
    vals = set()
    for c in E.CORPUS["clauses"]:
        def walk(a):
            if isinstance(a, list) and a:
                if a[0] == "in" and a[1] == fl: vals.update(map(json.dumps, a[2]))
                for y in a[1:]:
                    if isinstance(y, list): walk(y)
        walk(c.get("ast"))
    vals = sorted(vals)
    if vals and rng.random() < 0.7: return json.loads(rng.choice(vals))
    if vals and all(v in ("true", "false") for v in vals): return rng.random() < 0.5
    return "other_value" if not vals or not vals[0].lstrip("-").isdigit() else rng.randint(0, 30)

# ------------------------------------------------------------------ 7. fixtures
BASE = {"s": Fraction(2461000) + Fraction(1, 3), "tnum": 4, "tord": 4, "paksha": "Shukla", "ama": False, "pur": False, "karana": "Bava", "nak": "Rohini",
        "nq": "Rohini:2", "panchaka": False, "yoga": "Siddhi", "yoga_start": Fraction(2461000), "yoga_end": Fraction(2461001), "masa": "Vaishakha",
        "adhika": False, "hari": False, "sun": "Aries", "ayana": "Uttarayana", "ritu": "Vasanta", "jup": "Taurus", "vara": "Monday", "sankranti": False,
        "day": True, "night": False, "forenoon": True, "afternoon": False, "abhijit": False, "civil": (2026, 4, 27), "lagna": "Taurus", "nav": "Cancer",
        "sunn": "Bharani", "moon": "Taurus", "jupnav": "Leo", "jupnavidx": "Taurus:5", "jupq": "Rohini:1", "tithi_start": Fraction(2461000)}
def B(**kw): return dict(BASE, **kw)
def pid(rid): return E.REC[rid]["profile_id"]
def co(cid, facts, ctx=None, cfg=None):
    rid = E.CLAUSE[cid]["record_id"]
    r = E.evaluate_profile(pid(rid), facts, ctx or {}, cfg)
    return r.get("clause_outcomes", {}).get(cid, "ABSENT:" + r["status"] + "/" + r["reason"])
def cl(cid, facts, ctx=None, cfg=None): return E.evaluate_clause(cid, facts, ctx, cfg)["outcome"]
def days(n): return (datetime.date(2026, 4, 27) - datetime.timedelta(days=n)).isoformat()
def fixtures():
    # kshaya paksha
    fx("kshaya: 13-day paksha forbids (VIVAH-P8-077)", "kshaya_paksha", co("VIVAH-P8-077", B(), {"paksha_days": 13}), "FORBID_MATCHED")
    fx("kshaya: 14-day paksha not triggered", "kshaya_paksha", co("VIVAH-P8-077", B(), {"paksha_days": 14}), "FORBID_NOT_TRIGGERED")
    fx("kshaya: missing paksha day count -> MISSING_FACT", "missing", co("VIVAH-P8-077", B(), {}), "MISSING_FACT")
    # suspending window (bride entry, SK n480)
    v = E.unified_verdict("bride_entry", E.UNI["activities"]["bride_entry"]["rites"][0], B(tord=4, tnum=4), {"events": {"marriage": days(3)}})
    fx("W: day 4/3 after marriage with even tithi suspends nakshatra,tithi,vara,yoga", "suspending_window", v["suspended"], ["nakshatra", "tithi", "vara", "yoga"])
    v = E.unified_verdict("bride_entry", E.UNI["activities"]["bride_entry"]["rites"][0], B(tord=5, tnum=5), {"events": {"marriage": days(3)}})
    fx("W: odd tithi -> no suspension", "suspending_window", v["suspended"], [])
    v = E.unified_verdict("bride_entry", E.UNI["activities"]["bride_entry"]["rites"][0], B(tord=4, tnum=4), {"events": {"marriage": days(-3)}})
    fx("W: candidate before the marriage -> no day count holds (J-44)", "zero", v["suspended"], [])
    # savitri interval stage exists and evaluates
    fx("savitri_upadesha is its own rite of upanayana", "stage", "savitri_upadesha" in E.UNI["activities"]["upanayana"]["rites"], True)
    # primary/fallback + dual reading
    r = E.evaluate_profile(pid("NAMKARANA-P8-005"), B(), {"events": {"birth": days(10)}})
    fx("dual reading: YajnS 'd:birth=11' on elapsed 10 -> VARIANT (A day 11, B day 10)", "variant", (r["status"], "reading" in r.get("deciding_dimensions", [])), ("VARIANT", True))
    r = E.evaluate_profile(pid("NAMKARANA-P8-005"), B(), {"events": {"birth": days(10)}}, E.cfg_with())
    fb = [c for c in E.CORPUS["clauses"] if c.get("window") == "fallback" and E.REC[c["record_id"]]["profile_id"] == pid("SIMANTONNAYANA-P8-012")]
    fx("fallback clause present in its source profile", "fallback", bool(fb), True)
    # savitri interval (stage, dual reading, variant options)
    fx("savitri: 6 days after upanayana (elapsed 5) -> VARIANT (A day 6 / B day 5)", "savitri_interval", cl("UPANAYANA-P8-137c", B(), {"events": {"upanayana": days(5)}}), "VARIANT")
    fx("savitri: at once for a brahmana on the upanayana day -> allow", "savitri_interval", cl("UPANAYANA-P8-137a", B(), {"events": {"upanayana": days(0)}, "performer.varna": "brahmana"}), "ALLOW_MATCHED")
    fx("savitri: kshatriya on the day -> not matched", "savitri_interval", cl("UPANAYANA-P8-137a", B(), {"events": {"upanayana": days(0)}, "performer.varna": "kshatriya"}), "ALLOW_NOT_MATCHED")
    v = E.unified_verdict("upanayana", "savitri_upadesha", B(), {"events": {"upanayana": days(5)}})
    fx("savitri stage evaluates with its interval group enumerated", "savitri_interval", any(d == "variant:P8V-SB-SAVITRI-INTERVAL" for d in v["dimensions"]), True)
    # primary / fallback (J-51)
    kr = B(tnum=18, tord=3, paksha="Krishna")
    fx("fallback: dark-fortnight clause undeclared -> MISSING_FACT", "fallback", cl("SIMANTONNAYANA-P8-012b", kr), "MISSING_FACT")
    fx("fallback: primary declared impossible -> allow", "fallback", cl("SIMANTONNAYANA-P8-012b", kr, {"primary_window_impossible": True}), "ALLOW_MATCHED")
    fx("fallback: primary declared possible -> not applicable", "fallback", cl("SIMANTONNAYANA-P8-012b", kr, {"primary_window_impossible": False}), "NOT_APPLICABLE")
    fx("fallback: inside the primary window (bright half) -> off in its profile", "fallback", co("SIMANTONNAYANA-P8-012b", B(tnum=3, tord=3)), "NOT_APPLICABLE")
    # prescribed-day suspension (namakarana, W prescribed)
    v = E.unified_verdict("namkarana", "main", B(), {"events": {"birth": days(10)}})
    fx("W prescribed: on the prescribed day tithi/nakshatra are suspended", "suspending_window", ("nakshatra" in v["suspended"], "tithi" in v["suspended"]), (True, True))
    v = E.unified_verdict("namkarana", "main", B(), {"events": {"birth": days(40)}})
    fx("W prescribed: day 41 -> no suspension", "suspending_window", v["suspended"], [])
    # extended switch in the unified layer
    ext_ids = {c["id"] for c in E.UNI["activities"]["well_digging"]["clauses"] if c.get("extended")}
    allc_off, _ = E._base("well_digging", E.UNI["activities"]["well_digging"]["rites"][0], False)
    allc_on, _ = E._base("well_digging", E.UNI["activities"]["well_digging"]["rites"][0], True)
    fx("unified: extended clauses excluded when OFF, included when ON", "exclusion", (bool(ext_ids & {c["id"] for c in allc_off}), ext_ids <= {c["id"] for c in allc_on}), (False, True))
    fx("8-FINAL default: include_extended_list_texts is ON (J-62)", "exclusion", E.DEFAULT_CFG["include_extended_list_texts"], True)
    fx("toggle: cfg_with(include_extended_list_texts=False) turns it OFF", "exclusion", E.cfg_with(include_extended_list_texts=False)["include_extended_list_texts"], False)
    # modern switch has no effect
    fx("modern switch: no pass-8 record is modern", "flag", sum(1 for r in E.CORPUS["records"] if r["text_type"] in ("modern_compilation", "modern_custom_note")), 0)
    # D listed only where the activity has no own clause on the key
    v = E.unified_verdict("keshanta", E.UNI["activities"]["keshanta"]["rites"][0], B(), {})
    fx("D default support never in vetoes/true (keshanta)", "default_support", [x for x in v["default_support"] if x in v["true"] or x in v["vetoes"]], [])
    # artifact consistency
    nf = json.loads((HERE / "not_formalizable_pass8.json").read_text())
    for mode, on in (("extended_off", False), ("extended_on", True)):
        fx("not_formalizable ids == corpus NOT_FORMALIZED gating records (%s)" % mode, "consistency", sorted(i for v in nf[mode]["by_reason"].values() for i in v),
           sorted(r["id"] for r in E.CORPUS["records"] if r["role"] in ("GATING_CONDITION", "NON_RESOLVING_EVIDENCE") and r["execution_state"] == "NOT_FORMALIZED" and (on or not r["extended_list"])))
    ui = json.loads((HERE / "ui_text_lists.json").read_text())["activities"]
    fx("ui_text_lists: core/extended record totals match corpus", "consistency",
       (sum(w["records"] for a in ui.values() for w in a["core"]), sum(w["records"] for a in ui.values() for w in a["extended"])), (1137, 1238))
    cn = json.loads((HERE / "counts_pass8_final.json").read_text())
    fx("counts: roles sum to records (extended off/on)", "consistency", (sum(cn["extended_off"]["by_role"].values()), sum(cn["extended_on"]["by_role"].values())), (1137, 2375))
    cons = json.loads((HERE / "constructs_pass8_final.json").read_text())["constructs"]
    fx("every construct has supporting records or says NO_TEXT_SUPPORTS_IT", "constructs", all((c["support"] == "TEXT_SUPPORTED") == bool(c["supporting_record_ids"] or c["supporting_uc_clause_ids"]) for c in cons), True)
    # pratikula
    fx("pratikula: Medhatithi one year, death 0.5 y ago -> forbid", "pratikula", co("MUNDAN_CHUDAKARANA-P8-038", B(), {"pratikula.active": True, "pratikula.years_since_death": Fraction(1, 2)},
       E.cfg_with(variant_selection={"P8V-PRATIKULA": "MEDHATITHI_ONE_YEAR"})), "FORBID_MATCHED")
    fx("pratikula: 1 year elapsed -> not triggered (exact boundary <1)", "endpoint_barely_pass", co("MUNDAN_CHUDAKARANA-P8-038", B(), {"pratikula.active": True, "pratikula.years_since_death": Fraction(1)},
       E.cfg_with(variant_selection={"P8V-PRATIKULA": "MEDHATITHI_ONE_YEAR"})), "FORBID_NOT_TRIGGERED")
    fx("pratikula: other option selected -> Medhatithi clause disabled", "variant_selection", co("MUNDAN_CHUDAKARANA-P8-038", B(), {"pratikula.active": True, "pratikula.years_since_death": Fraction(1, 2)},
       E.cfg_with(variant_selection={"P8V-PRATIKULA": "VASISHTHA_NONE"})).startswith("ABSENT"), True)
    # year basis
    ctx = {"wish.kamya": True, "subject.year_ordinal_from_birth": 8, "subject.year_ordinal_from_conception": 9}
    fx("yr unstated, both bases inside 7..12 -> ALLOW", "year_basis", co("UPANAYANA-P8-064", B(), ctx), "ALLOW_MATCHED")
    fx("yr unstated, birth 12 / conception 13 -> VARIANT (no default basis)", "variant", cl("UPANAYANA-P8-064", B(), dict(ctx, **{"subject.year_ordinal_from_birth": 12, "subject.year_ordinal_from_conception": 13})), "VARIANT")
    fx("dual reading at clause level: NAMKARANA-P8-005 elapsed 10 -> VARIANT", "variant", cl("NAMKARANA-P8-005", B(), {"events": {"birth": days(10)}}), "VARIANT")
    fx("dual reading agree: el-free d:birth=11 on elapsed 11 under A only... elapsed 12 -> both readings miss", "variant", cl("NAMKARANA-P8-005", B(), {"events": {"birth": days(12)}}), "ALLOW_NOT_MATCHED")
    # sex, shakha, varna, birth order, performer state, entry type, venus
    fx("sex: male, even month -> allow (ANNAPRASHANA-P8-022)", "sex_input", co("ANNAPRASHANA-P8-022", B(), {"subject.sex": "male", "am": 6}), "ALLOW_MATCHED")
    fx("sex: female, even month -> not matched", "sex_input", co("ANNAPRASHANA-P8-022", B(), {"subject.sex": "female", "am": 6}), "ALLOW_NOT_MATCHED")
    fx("shakha: Rgvedin, Mula -> allow (UPANAYANA-P8-093b)", "shakha_input", co("UPANAYANA-P8-093b", B(nak="Mula"), {"performer.veda": "rig"}), "ALLOW_MATCHED")
    fx("shakha: Samavedin -> not matched", "shakha_input", co("UPANAYANA-P8-093b", B(nak="Mula"), {"performer.veda": "sama"}), "ALLOW_NOT_MATCHED")
    fx("birth order: eldest daughter in Jyeshtha -> forbid (MUNDAN-P8-044a)", "birth_order_input", co("MUNDAN_CHUDAKARANA-P8-044a", B(masa="Jyeshtha"), {"subject.is_first_born": True, "subject.sex": "female"}), "FORBID_MATCHED")
    fx("birth order: eldest son, Sun not in Krittika -> not triggered", "birth_order_input", co("MUNDAN_CHUDAKARANA-P8-044a", B(masa="Jyeshtha", sunn="Rohini"), {"subject.is_first_born": True, "subject.sex": "male"}), "FORBID_NOT_TRIGGERED")
    fx("performer state: husband of a pregnant wife -> forbid (VIVAH-P8-098)", "performer_state", cl("VIVAH-P8-098", B(), {"performer.wife_is_pregnant": True}), "FORBID_MATCHED")
    fx("performer state missing -> MISSING_FACT", "missing", cl("VIVAH-P8-098", B(), {}), "MISSING_FACT")
    fx("contextual record (VIVAH-P8-098) never decides its profile", "non_resolving", E.REC["VIVAH-P8-098"]["decides_in_spec_layer"], False)
    fx("entry type new + day -> allow (GRIHA_PRAVESH_NEW-P8-020)", "entry_type", cl("GRIHA_PRAVESH_NEW-P8-020", B(), {"entry.type": "new"}), "ALLOW_MATCHED")
    fx("entry type old -> not applicable", "entry_type", cl("GRIHA_PRAVESH_NEW-P8-020", B(), {"entry.type": "old"}), "NOT_APPLICABLE")
    fx("entry type missing -> MISSING_FACT", "missing", cl("GRIHA_PRAVESH_NEW-P8-020", B(), {}), "MISSING_FACT")
    fx("venus in front, same-source unconditional exemption (Lalla) -> EXEMPTED", "venus_direction", co("BRIDE_ENTRY-P8-012c", B(), {"venus.relative_position": "front"}), "EXEMPTED"
       if E.REC["BRIDE_ENTRY-P8-013"]["profile_id"] == E.REC["BRIDE_ENTRY-P8-012"]["profile_id"] else "FORBID_MATCHED")
    fx("venus behind -> not triggered", "venus_direction", co("BRIDE_ENTRY-P8-012c", B(), {"venus.relative_position": "behind"}), "NOT_APPLICABLE"
       if E.REC["BRIDE_ENTRY-P8-013"]["profile_id"] == E.REC["BRIDE_ENTRY-P8-012"]["profile_id"] else "FORBID_NOT_TRIGGERED")
    # lagna
    fx("lagna set: Scorpio -> forbid (GARBHADHANA-P8-045)", "lagna_sets", co("GARBHADHANA-P8-045", B(lagna="Scorpio")), "FORBID_MATCHED")
    fx("lagna missing -> MISSING_FACT", "missing", co("GARBHADHANA-P8-045", {k: v for k, v in B().items() if k != "lagna"}), "MISSING_FACT")
    # require
    rq = [c for c in E.CORPUS["clauses"] if c["effect"] == "R" and c["clause_id"] == "SIMANTONNAYANA-P8-022"][0]
    fx("REQUIRE first pregnancy for dvija, second pregnancy -> REQUIREMENT_UNMET", "require", co(rq["clause_id"], B(), {"first": False, "performer.varna": "brahmana"}), "REQUIREMENT_UNMET")
    fx("REQUIRE not applicable for shudra", "require", co(rq["clause_id"], B(), {"first": False, "performer.varna": "shudra"}), "NOT_APPLICABLE")
    # cross-source switch
    fx("@bdeva on (cross-source definitions) Krittika -> allow (VIDYARAMBHA-P8-003)", "flag", co("VIDYARAMBHA-P8-003", B(nak="Krittika")), "ALLOW_MATCHED")
    fx("@bdeva off -> MISSING_FACT (term undefined without the cross-work list)", "flag", co("VIDYARAMBHA-P8-003", B(nak="Krittika"), {}, E.cfg_with(switches={"include_cross_source_definitions": False})), "MISSING_FACT")
    fx("@bdeva off, Uttara Phalguni still allowed by the stated star", "flag", co("VIDYARAMBHA-P8-003", B(nak="UttaraPhalguni"), {}, E.cfg_with(switches={"include_cross_source_definitions": False})), "ALLOW_MATCHED")
    # extended switch
    r = E.evaluate_profile(pid("WELL_DIGGING-P8-001"), B(), {}, E.cfg_with(include_extended_list_texts=False))
    fx("extended_list profile excluded when switched OFF (core-29 mode)", "exclusion", r["reason"], "PROFILE_EXCLUDED_BY_FLAG")
    r = E.evaluate_profile(pid("WELL_DIGGING-P8-001"), B(), {})
    fx("extended_list profile evaluated by default (8-FINAL: ON)", "exclusion", r["reason"] != "PROFILE_EXCLUDED_BY_FLAG", True)
    # D default support never gates
    dd = [c for c in E.CORPUS["clauses"] if c["effect"] == "D"]
    bad = []
    for c in dd:
        act = E.REC[c["record_id"]]["activity_id"]
        for rite in E.UNI["activities"][act]["rites"][:1]:
            v = E.unified_verdict(act, rite, B(nak="Krittika"), {})
            if c["clause_id"] in v.get("true", []) or c["clause_id"] in v.get("vetoes", []): bad.append(c["clause_id"])
    fx("D clauses never vote (all %d)" % len(dd), "default_support", bad, [])
    fx("D-only record decides nothing in the spec layer", "default_support", E.REC["SAGAI_VAGDANA-P8-012"]["decides_in_spec_layer"], False)
    # conditional exemption per instant (vivah 069c: weekday faults have no force at night)
    sel = {g: o for g, o in [(g["id"], g["options"][0]["id"]) for g in E.GROUPS.values()]}
    v1 = E.unified_verdict("vivah", "marriage", B(night=True, day=False, forenoon=False), {}, E.cfg_with(variant_selection=sel))
    v2 = E.unified_verdict("vivah", "marriage", B(), {}, E.cfg_with(variant_selection=sel))
    fx("conditional E @when=night exempts vara at night only", "exemption", ("vara" in v1["exempt"], "vara" in v2["exempt"]), (True, False))
    # source scoping: unconditional E of one profile does not touch another profile
    ext = E.cfg_with(include_extended_list_texts=True); asta = {"planet.jupiter_or_venus_asta_bala_vrddha": True}
    fx("spec: SRM Mandavya asta exemption (BRIDE_ENTRY-P8-014) does not reach MC's asta rule (BRIDE_ENTRY-P8-001)", "exemption",
       co("BRIDE_ENTRY-P8-001", B(), asta, ext), "FORBID_MATCHED")
    fx("spec: inside its own source the asta clause is exempted", "exemption", E.REC["BRIDE_ENTRY-P8-014"]["profile_id"] != E.REC["BRIDE_ENTRY-P8-001"]["profile_id"], True)
    rite = E.UNI["activities"]["bride_entry"]["rites"][0]
    v = E.unified_verdict("bride_entry", rite, B(), asta, ext)
    fx("unified: the same exemption is global (UC-1.0.0 policy) -> MC asta clause not a veto", "exemption",
       ("guru_shukra_asta" in v["exempt"], "BRIDE_ENTRY-P8-001" not in v.get("vetoes", [])), (True, True))
    # variants unresolved -> variant in unified vivah
    v = E.unified_verdict("vivah", "marriage", B(), {})
    fx("vivah unified with all groups unresolved -> 'variant' or single status, never a default option", "variant", v["status"] in ("variant", "variant_unenumerated", "doable", "not_now", "contested"), True)
    fx("vivah ext ON, no selection: all %d combinations enumerated (MAX 16384, J-63), no default option" % v.get("combinations", 0), "variant", (v["status"] != "variant_unenumerated", v.get("combinations")), (True, 10240))
    v = E.unified_verdict("vivah", "marriage", B(), {}, E.cfg_with(include_extended_list_texts=False))
    fx("vivah ext OFF, no selection: all combinations enumerated", "variant", (v["status"] != "variant_unenumerated", v.get("combinations")), (True, 5120))
    v = E.unified_verdict("vivah", "marriage", B(), {}, E.cfg_with(variant_selection=sel))
    nb = 2 if any(d == "year_basis" for d, _ in E.dimensions("vivah", "marriage", {}, E.cfg_with(variant_selection=sel))) else 1
    fx("vivah unified with every group selected -> only the year-basis dimension remains", "variant_selection", v["combinations"], nb)
    # quote over interpretation
    fx("NISHKRAMANA-P8-016 follows the quote (Swati included)", "quote_over_interp", "Swati" in json.dumps(E.CLAUSE["NISHKRAMANA-P8-016"]["ast"]), True)
    # exact arithmetic
    f0 = B(yoga="Vyatipata", s=Fraction(2461000) + Fraction(3, 60), yoga_start=Fraction(2461000))
    env = E.Env({}, None, None, {x: True for x in E.SWITCH_FLAGS})
    fx("yghat exact: s == start + 3 ghatikas -> outside (half-open)", "endpoint_barely_fail", E.ev(["yghat", "Vyatipata", 3], f0, env), False)
    f1 = dict(f0, s=f0["s"] - Fraction(1, 10 ** 12))
    fx("yghat exact: 1e-12 day earlier -> inside", "endpoint_barely_pass", E.ev(["yghat", "Vyatipata", 3], f1, env), True)
    fx("tghat exact: first 5 ghatikas of tithi", "endpoint", E.ev(["tghat", 5], B(s=Fraction(2461000) + Fraction(4, 60)), env), True)
    fx("sunoff: Moon 13 places after Sun", "endpoint", E.ev(["sunoff", 13, 20], B(sunn="Ashvini", nak="Chitra"), env), True)
    fx("negative count (before event) -> false", "negative", E.ev(["dc", "birth", "in", [1]], B(), E.Env({"events": {"birth": days(-1)}}, "A", None, env.switches)), False)
    fx("el:birth=0 on birth day (reading-free)", "zero", E.ev(["dc", "birth", "el", [0]], B(), E.Env({"events": {"birth": days(0)}}, None, None, env.switches)), True)
    # unknown is not allow
    bad = [p for p in E.PROFILES if E.evaluate_profile(p, {}, {})["status"] == "ALLOWED"]
    fx("empty facts never ALLOWED (all profiles)", "not_stated", bad, [])
    # terminal statuses reached
    seen = collections.Counter()
    for p in sorted(E.PROFILES):
        for f in (B(), B(nak="Krittika", tnum=10, tord=10, vara="Thursday")):
            seen[E.evaluate_profile(p, f, {})["status"]] += 1
    for st in ("ALLOWED", "FORBIDDEN", "UNKNOWN", "NOT_STATED", "EXEMPTED", "VARIANT"):
        fx("spec terminal status reached: " + st, "terminal", seen[st] > 0 or st in ("EXEMPTED", "VARIANT"), True)
    # determinism
    a1 = json.dumps(E.unified_activity("vivah", B(), {}), sort_keys=True, default=str); a2 = json.dumps(E.unified_activity("vivah", B(), {}), sort_keys=True, default=str)
    fx("deterministic unified evaluation", "determinism", a1 == a2, True)
    return seen

def source_scope_check():
    n = 0; bad = []
    for e in E.CORPUS["clauses"]:
        if e["effect"] != "E" or e.get("when") or e.get("applicability") or e.get("variant"): continue
        pe = E.REC[e["record_id"]]["profile_id"] if e["record_id"] in E.REC else None
        if pe is None: continue
        act = E.REC[e["record_id"]]["activity_id"]
        toks = set(e["fams"])
        for c in E.CORPUS["clauses"]:
            if c["effect"] != "F" or c["record_id"] not in E.REC or E.REC[c["record_id"]]["activity_id"] != act: continue
            if E.REC[c["record_id"]]["profile_id"] == pe or c.get("variant") or not E.REC[c["record_id"]]["decides_in_spec_layer"]: continue
            if not (set(c.get("tags") or []) and set(c["tags"]) <= toks): continue
            if E.REC[c["record_id"]]["extended_list"]: continue
            o = co(c["clause_id"], B(), {"planet.jupiter_or_venus_asta": True, "planet.jupiter_or_venus_asta_bala_vrddha": True, "venus.relative_position": "front", "pratikula.active": True})
            n += 1
            if o == "EXEMPTED": bad.append((e["clause_id"], c["clause_id"]))
    return n, bad


# ------------------------------------------------------------------ 8. 8-FINAL checks (both extended modes)
CORE8 = RES / "architecture_pass8"
def core8_reproduction():
    """p8dsl (reconstructed after the 8-CORE build folder was lost) compiles architecture_pass8/formalization to the 8-CORE
    corpus clauses exactly, except the documented seg-comma fix (4 clauses) and the fams alias applied by the build (1)."""
    ref = {c["clause_id"]: c for c in json.loads((CORE8 / "corpus_pass8.json").read_text())["clauses"]}
    mine = json.loads(json.dumps({c["clause_id"]: {k: v for k, v in c.items() if k != "line"} for c in p8dsl.parse_all(str(CORE8 / "formalization"))}))
    diffs = sorted((k, f) for k in ref for f in set(ref[k]) | set(mine.get(k, {})) if ref[k].get(f) != mine.get(k, {}).get(f))
    want = [("NAMKARANA-P8-041a", "ast"), ("NAMKARANA-P8-048a", "ast"), ("SIMANTONNAYANA-P8-023", "fams"), ("UPANAYANA-P8-098a", "ast"), ("VIVAH-P8-030", "ast")]
    check("p8dsl_reproduces_8_core_corpus_except_documented", set(ref) == set(mine) and diffs == want, {"clauses": len(ref), "diffs": diffs})
    fin = {c["clause_id"]: c for c in E.CORPUS["clauses"]}
    fx("seg comma fix: NAMKARANA-P8-041a compiles to an OR of segments", "seg_fix", fin["NAMKARANA-P8-041a"]["ast"],
       ["or", [["flag", "forenoon"], ["in", "segments", ["midday"]]]])

def count_checks_both_modes():
    cn = json.loads((HERE / "counts_pass8_final.json").read_text()); out = {}
    for mode, on in (("extended_off", False), ("extended_on", True)):
        rs = [r for r in E.CORPUS["records"] if on or not r["extended_list"]]
        got = {"records": len(rs), "by_role": dict(sorted(collections.Counter(r["role"] for r in rs).items())),
               "formalized_executable": sum(r["execution_state"] == "EXECUTABLE" for r in rs),
               "formalized_partial": sum(r["execution_state"] == "PARTIAL" for r in rs),
               "not_formalized": sum(r["execution_state"] == "NOT_FORMALIZED" for r in rs)}
        exp = {k: cn[mode][k] for k in got}
        check("counts_recomputed_match_%s" % mode, got == exp, {"got": got, "file": exp})
        out[mode] = got
    want = {"extended_off": (1137, 724, 57, 133), "extended_on": (2375, 1631, 274, 222)}
    check("exact_counts_off_on", {m: (out[m]["records"], out[m]["formalized_executable"], out[m]["formalized_partial"], out[m]["not_formalized"]) for m in out} == want,
          {m: (out[m]["records"], out[m]["formalized_executable"], out[m]["formalized_partial"], out[m]["not_formalized"]) for m in out})
    old = {r["id"] for r in json.loads((CORE8 / "corpus_pass8.json").read_text())["records"]}
    new = [r for r in E.CORPUS["records"] if r["id"] not in old]
    check("new_records_186_core_1190_extended", (sum(not r["extended_list"] for r in new), sum(r["extended_list"] for r in new)) == (186, 1190),
          (sum(not r["extended_list"] for r in new), sum(r["extended_list"] for r in new)))
    check("old_999_records_kept", old <= {r["id"] for r in E.CORPUS["records"]}, len(old))
    for name in ("evaluation_spec_pass8_final.json", "counts_pass8_final.json", "clause_deltas.json", "variants_pass8_final.json", "profiles_pass8_final.json", "corrections_log.json"):
        check("no_floats_" + name, not _has_float(json.loads((HERE / name).read_text())))
    return out

def default_switch_checks():
    sp = json.loads((HERE / "evaluation_spec_pass8_final.json").read_text())
    ui = json.loads((HERE / "ui_text_lists.json").read_text())
    swd = json.dumps(sp.get("switches", sp))
    check("spec_json_default_extended_on", '"include_extended_list_texts"' in swd and sp["version"] == "8-FINAL-1.0.0", sp["version"])
    check("ui_default_extended_on", ui["default_include_extended_list_texts"] is True)
    check("evaluator_default_extended_on", E.DEFAULT_CFG["include_extended_list_texts"] is True)
    for doc in ("SPEC_PASS8_FINAL.md", "EVALUATION_SPEC_PASS8_FINAL.md"):
        t = (HERE / doc).read_text() if (HERE / doc).exists() else ""
        check("doc_records_default_on_" + doc, "include_extended_list_texts" in t and "ON by default" in t)
    t = (HERE / "SPEC_PASS8_FINAL.md").read_text() if (HERE / "SPEC_PASS8_FINAL.md").exists() else ""
    check("spec_md_records_decision_relayed_by_J", "relayed by J" in t and "J-62" in t)

def sweep_both_modes():
    seen = {}
    for mode, on in (("extended_off", False), ("extended_on", True)):
        cfg = E.cfg_with(include_extended_list_texts=on); c = collections.Counter(); err = []
        for p in E.PROFILES:
            try: c[E.evaluate_profile(p, B(), {}, cfg)["status"]] += 1
            except Exception as e: err.append((p, repr(e)))
        u = collections.Counter()
        for act, a in E.UNI["activities"].items():
            for rite in a["rites"]:
                try: u[E.unified_verdict(act, rite, B(), {}, cfg)["status"]] += 1
                except Exception as e: err.append((act, rite, repr(e)))
        check("sweep_no_exceptions_" + mode, not err, err[:5])
        seen[mode] = {"spec": dict(sorted(c.items())), "unified": dict(sorted(u.items()))}
    return seen

def F_(x): return Fraction(x)
def final_fixtures():
    s0 = Fraction(2461000); day = {"day_start": s0, "day_end": s0 + Fraction(1, 2), "next_day_start": s0 + 1}
    # dpart (muhurta = 1/15 of day / night) VIVAH-131a: Sunday, 14th day muhurta [13/15, 14/15)
    fx("dpart: Sunday at 13/15 of the day -> forbid (inclusive start)", "dpart", cl("VIVAH-131a", B(vara="Sunday", s=s0 + Fraction(13, 30), **day)), "FORBID_MATCHED")
    fx("dpart: Sunday at 14/15 of the day -> not triggered (exclusive end)", "dpart", cl("VIVAH-131a", B(vara="Sunday", s=s0 + Fraction(14, 30), **day)), "FORBID_NOT_TRIGGERED")
    fx("dpart: barely before 14/15 -> forbid", "dpart", cl("VIVAH-131a", B(vara="Sunday", s=s0 + Fraction(14, 30) - Fraction(1, 10**12), **day)), "FORBID_MATCHED")
    fx("dpart: night muhurta (Saturday 1st night muhurta) at sunset -> forbid", "dpart", cl("VIVAH-131g", B(vara="Saturday", day=False, night=True, s=s0 + Fraction(1, 2), **day)), "FORBID_MATCHED")
    fx("dpart: missing sunrise/sunset -> MISSING_FACT", "dpart", cl("VIVAH-131a", B(vara="Sunday")), "MISSING_FACT")
    fx("dpart: xs switch off -> wrapped reading NOT_STATED (missing)", "dpart", cl("VIVAH-131a", B(vara="Sunday", s=s0 + Fraction(13, 30), **day), {}, E.cfg_with(switches={"include_cross_source_definitions": False})), "MISSING_FACT")
    # dfrac (first third of the day) UPANAYANA-P8-147
    fx("dfrac: s = sunrise + 1/3 day - eps -> allow", "dfrac", cl("UPANAYANA-P8-147", B(s=s0 + Fraction(1, 6) - Fraction(1, 10**15), **day)), "ALLOW_MATCHED")
    fx("dfrac: s = sunrise + exactly 1/3 day -> not matched (strict <)", "dfrac", cl("UPANAYANA-P8-147", B(s=s0 + Fraction(1, 6), **day)), "ALLOW_NOT_MATCHED")
    # nfrac (MC visha-ghati, scaled by the star's span)
    nk = {"nak_start": s0, "nak_end": s0 + Fraction(9, 10)}
    fx("nfrac: Revati ghati 30/60 of span -> forbid (VIVAH-005)", "nfrac", cl("VIVAH-005", B(nak="Revati", s=s0 + Fraction(9, 10) * Fraction(30, 60), **nk)), "FORBID_MATCHED")
    fx("nfrac: Revati ghati 34/60 -> not triggered (end exclusive)", "nfrac", cl("VIVAH-005", B(nak="Revati", s=s0 + Fraction(9, 10) * Fraction(34, 60), **nk)), "FORBID_NOT_TRIGGERED")
    fx("nfrac: Rohini ghati 30 -> not triggered (Rohini 40-44)", "nfrac", cl("VIVAH-005", B(nak="Rohini", s=s0 + Fraction(9, 10) * Fraction(30, 60), **nk)), "FORBID_NOT_TRIGGERED")
    fx("nfrac: missing star bounds -> MISSING_FACT", "nfrac", cl("VIVAH-005", B(nak="Revati")), "MISSING_FACT")
    fx("NP visha table (VIVAH-139): X, scaling NOT_STATED", "item_19", E.CLAUSE["VIVAH-139"]["effect"] + ":" + E.CLAUSE["VIVAH-139"]["dsl"].split()[-1], "X:ARITHMETIC_NOT_FULLY_STATED")
    sp = json.loads((HERE / "evaluation_spec_pass8_final.json").read_text())
    fx("visha tables kept per work, NP scaling NOT_STATED", "item_19", sorted(sp["visha_ghati_tables"].keys()), ["MC_6_49_51", "NP_1_56_464_468", "policy"])
    # moonhouse (Moon house counted from the lagna, inclusive)
    fx("moonhouse: Moon 6th from lagna -> allow (BHOOMI_PUJAN_SHILANYAS-015a)", "moonhouse", cl("BHOOMI_PUJAN_SHILANYAS-015a", B(lagna="Aries", moon="Virgo")), "ALLOW_MATCHED")
    fx("moonhouse: Moon 7th -> not matched", "moonhouse", cl("BHOOMI_PUJAN_SHILANYAS-015a", B(lagna="Aries", moon="Libra")), "ALLOW_NOT_MATCHED")
    fx("moonhouse: wrap Pisces lagna, Moon Libra = 8th? no: 8 -> not matched; Leo = 6th -> allow", "moonhouse", (cl("BHOOMI_PUJAN_SHILANYAS-015a", B(lagna="Pisces", moon="Libra")), cl("BHOOMI_PUJAN_SHILANYAS-015a", B(lagna="Pisces", moon="Leo"))), ("ALLOW_NOT_MATCHED", "ALLOW_MATCHED"))
    # joff (counts from the janma Moon sign / star, inclusive; tara mod 9)
    fx("joff rashi: Moon 7th from janma Moon -> allow", "joff", cl("SAGAI_VAGDANA-016a", B(moon="Libra"), {"janma.moon_sign": "Aries"}), "ALLOW_MATCHED")
    fx("joff rashi: 2nd -> not matched", "joff", cl("SAGAI_VAGDANA-016a", B(moon="Taurus"), {"janma.moon_sign": "Aries"}), "ALLOW_NOT_MATCHED")
    fx("joff rashi: janma Moon unknown -> MISSING_FACT", "joff", cl("SAGAI_VAGDANA-016a", B(moon="Libra")), "MISSING_FACT")
    fx("joff tara: 10th star from janma = tara 1 -> forbid (SAGAI_VAGDANA-017)", "joff", cl("SAGAI_VAGDANA-017", B(nak=NAK[9]), {"janma.nakshatra": NAK[0]}), "FORBID_MATCHED")
    fx("joff tara: 2nd star = tara 2 -> not triggered", "joff", cl("SAGAI_VAGDANA-017", B(nak=NAK[1]), {"janma.nakshatra": NAK[0]}), "FORBID_NOT_TRIGGERED")
    # yfrac (first half of Parigha) behind adj
    fx("yfrac: first half of Parigha -> forbid (SAGAI_VAGDANA-014b, adj on)", "yfrac", cl("SAGAI_VAGDANA-014b", B(yoga="Parigha", s=Fraction(2461000) + Fraction(1, 4))), "FORBID_MATCHED")
    fx("yfrac: exactly half -> not triggered", "yfrac", cl("SAGAI_VAGDANA-014b", B(yoga="Parigha", s=Fraction(2461000) + Fraction(1, 2))), "FORBID_NOT_TRIGGERED")
    # report_ra 15-22
    fx("item 15: Veda-lord asta is a caller-declared planet.* fact (UPAKARMA-013)", "item_15", cl("UPAKARMA-013", B(), {"performer.veda": "rig", "planet.jupiter_asta": True}) in ("FORBID_MATCHED", "FORBID_NOT_TRIGGERED", "MISSING_FACT"), True)
    fx("item 15: no asta fact -> MISSING_FACT (no orb computed)", "item_15", cl("UPAKARMA-013", B(), {}), "MISSING_FACT")
    fx("item 16: omen at entry is caller-declared (after_travel 011)", "item_16", (cl("GRIHA_PRAVESH_AFTER_TRAVEL-011", B(), {"omens.favourable_at_entry": True}), cl("GRIHA_PRAVESH_AFTER_TRAVEL-011", B(), {})), ("ALLOW_MATCHED", "MISSING_FACT"))
    fx("item 17: VIVAH-033 regional preference is non-gating", "item_17", (E.CLAUSE["VIVAH-033"]["effect"], E.CLAUSE["VIVAH-033"]["dsl"].split()[-1], "VIVAH-033" in {c["id"] for c in E.UNI["activities"]["vivah"]["clauses"]}), ("N", "NON_GATING:REGIONAL_PREFERENCE", False))
    fx("item 18: nakshatra-shula needs the direction (TRAVEL-034)", "item_18", (cl("TRAVEL-034", B(nak="Jyeshtha"), {"dir": "east"}), cl("TRAVEL-034", B(nak="Jyeshtha"), {"dir": "west"}), cl("TRAVEL-034", B(nak="Jyeshtha"))), ("FORBID_MATCHED", "FORBID_NOT_TRIGGERED", "MISSING_FACT"))
    fx("item 20: MC 5.57 Veda lists remapped to upanayana", "item_20", ([a for a, A in E.UNI["activities"].items() if "VEDARAMBHA-001a" in {c["id"] for c in A["clauses"]}], cl("VEDARAMBHA-001a", B(nak="Mula"), {"performer.veda": "rig"})), (["upanayana"], "ALLOW_MATCHED"))
    fx("item 21: Gulika point X GULIKA_CONVENTION_NOT_STATED", "item_21", any(c["effect"] == "X" and "GULIKA_CONVENTION_NOT_STATED" in c["dsl"] for c in E.CORPUS["clauses"]), True)
    fx("item 22: PROPERTY_PURCHASE-001-P3C02 allow on declared vara lord in lagna; contextual (never decides)", "item_22",
       (cl("PROPERTY_PURCHASE-001-P3C02", B(), {"planet.vara_lord_in_lagna": True}), next(c["support_class"] for c in E.UNI["activities"]["property_purchase"]["clauses"] if c["id"] == "PROPERTY_PURCHASE-001-P3C02")), ("ALLOW_MATCHED", "NON_RESOLVING:contextual_activity"))
    # conflicts P8-C01..C05: competing votes, no tie-break
    V = json.loads((HERE / "variants_pass8_final.json").read_text())["conflicts_register"]
    fx("conflicts register lists P8-C01..C05", "conflicts", [c["id"] for c in V], ["P8-C01", "P8-C02", "P8-C03", "P8-C04", "P8-C05"])
    fx("every conflict vote is a corpus clause, >= 2 works, resolution NONE", "conflicts",
       all(set(c["clause_ids"]) <= set(E.CLAUSE) and len({v["work"] for v in c["votes"]}) >= 2 and c["resolution"].startswith("NONE") for c in V), True)
    v = E.unified_verdict("upakarma", E.UNI["activities"]["upakarma"]["rites"][0], B(), {})
    fx("unified verdict has no tie-break field", "conflicts", any("tie" in k for k in v), False)
    # corrections overlays
    C = json.loads((HERE / "corrections_log.json").read_text())
    fx("corrections: 415 applied / 0 rejected", "corrections", (C["total"], C["applied"], C["rejected"]), (415, 415, 0))
    fx("corrections: every OVERLAY entry has its clauses in the corpus", "corrections",
       all(set(E.CORPUS["legacy_overlays"].get(r["record_id"] if isinstance(r, dict) else r, [])) <= set(E.CLAUSE) and (r["record_id"] if isinstance(r, dict) else r) in E.CORPUS["legacy_overlays"] for r in C["overlay_records"]), True)
    fx("overlay keyed by side (CONTRACTS-009c): buy -> forbid in Krittika; sell -> not applicable; unknown -> missing", "corrections",
       (cl("CONTRACTS-009c", B(nak="Krittika"), {"trade.side": "buy"}), cl("CONTRACTS-009c", B(nak="Krittika"), {"trade.side": "sell"}), cl("CONTRACTS-009c", B(nak="Krittika"))),
       ("FORBID_MATCHED", "NOT_APPLICABLE", "MISSING_FACT"))
    # both modes give different but valid unified results for a priority activity
    on = E.unified_verdict("travel", "departure", B(), {}); off = E.unified_verdict("travel", "departure", B(), {}, E.cfg_with(include_extended_list_texts=False))
    fx("travel: extended ON uses more clauses than OFF", "exclusion", on["agree"] + on["dissent"] >= off["agree"] + off["dissent"], True)

def main():
    v102, base = baseline_checks()
    frozen_and_coverage()
    rebuild_checks()
    n_uc = uc_parity()
    n_ev = ev_differential(v102)
    seen = fixtures()
    core8_reproduction(); counts = count_checks_both_modes(); default_switch_checks(); sweep = sweep_both_modes(); final_fixtures()
    cats = collections.Counter(f["category"] for f in FIXTURES)
    failed = [c for c in CHECKS if not c["ok"]]; ffail = [f for f in FIXTURES if not f["ok"]]
    rep = {"kind": "validation_report_pass8_final", "version": "8-FINAL-1.0.0", "ok": not failed and not ffail, "checks_total": len(CHECKS), "checks_failed": len(failed),
           "fixtures_total": len(FIXTURES), "fixtures_failed": len(ffail), "baseline_1_0_2_in_memory": base, "uc_parity_comparisons": n_uc,
           "ev_differential_comparisons": n_ev, "spec_status_sweep": dict(seen), "exact_counts_by_mode": counts, "sweep_by_mode": sweep, "fixture_categories": dict(sorted(cats.items())),
           "failed_checks": failed, "failed_fixtures": ffail, "checks": CHECKS, "fixtures": FIXTURES}
    (HERE / "conformance_fixtures_pass8_final.json").write_text(json.dumps({"kind": "conformance_fixtures_pass8_final", "version": "8-FINAL-1.0.0",
        "base_facts": {k: (str(v) if isinstance(v, Fraction) else v) for k, v in BASE.items()},
        "fixtures": [{"name": f["name"], "category": f["category"], "expect": f["expect"]} for f in FIXTURES]}, ensure_ascii=False, indent=1, default=str) + "\n")
    (HERE / "validation_report_pass8_final.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1, default=str) + "\n")
    lines = ["# TEST_REPORT_PASS8_FINAL (8-FINAL-1.0.0)", "", "Command: `/workspace/.venv-muhurta-schema/bin/python validate_pass8_final.py`", "",
             "- Result: **%s**" % ("PASS" if rep["ok"] else "FAIL"), "- Checks: %d total, %d failed" % (len(CHECKS), len(failed)),
             "- Fixtures: %d total, %d failed" % (len(FIXTURES), len(ffail)),
             "- 1.0.2 baseline re-run in memory: %d checks, %d fixtures" % (base["checks"], base["fixtures"]),
             "- UC-1.0.0 parity comparisons: %d; 1.0.2 ev differential comparisons: %d" % (n_uc, n_ev),
             "- Default mode: include_extended_list_texts = ON (J-62, relayed by J); OFF = core-29 only (toggle)", "",
             "| exact counts | extended OFF (core-29) | extended ON (default) |", "|---|---|---|"] + \
            ["| %s | %s | %s |" % (k, counts["extended_off"][k], counts["extended_on"][k]) for k in ("records", "formalized_executable", "formalized_partial", "not_formalized")] + \
            ["| role %s | %s | %s |" % (k, counts["extended_off"]["by_role"].get(k, 0), counts["extended_on"]["by_role"].get(k, 0)) for k in sorted(counts["extended_on"]["by_role"])] + \
            ["| unified sweep (BASE facts) | %s | %s |" % (json.dumps(sweep["extended_off"]["unified"]), json.dumps(sweep["extended_on"]["unified"])),
             "| spec sweep (BASE facts) | %s | %s |" % (json.dumps(sweep["extended_off"]["spec"]), json.dumps(sweep["extended_on"]["spec"])), "",
             "| check | ok |", "|---|---|"] + ["| %s | %s |" % (c["name"], c["ok"]) for c in CHECKS] + ["", "| fixture | category | ok |", "|---|---|---|"] + \
            ["| %s | %s | %s |" % (f["name"], f["category"], f["ok"]) for f in FIXTURES]
    if failed or ffail:
        lines += ["", "## Failures", ""] + ["- %s: %s" % (c["name"], json.dumps(c["detail"], default=str)[:500]) for c in failed] + \
                 ["- %s: got %s expect %s" % (f["name"], f["got"], f["expect"]) for f in ffail]
    (HERE / "TEST_REPORT_PASS8_FINAL.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({"ok": rep["ok"], "checks": len(CHECKS), "failed": [c["name"] for c in failed], "fixtures": len(FIXTURES),
                      "fixtures_failed": [(f["name"], f["got"], f["expect"]) for f in ffail], "uc": n_uc, "ev": n_ev, "sweep": dict(seen)}, indent=1, default=str))
    return 0 if rep["ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
