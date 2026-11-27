#!/usr/bin/env python3
"""Pass-8 FINAL reference evaluator (8-FINAL-1.0.0; 8-CORE-1.0.0 semantics kept, new nodes added).

Two layers over the built artifacts of this directory:

* spec layer  - evaluate_profile / evaluate_activity_spec: one source profile at a time; only
  direct_activity gating records decide (1.0.2 convention); exemptions, suspensions and fallbacks
  act inside their own source only; priority FORBIDDEN > UNKNOWN > ALLOWED > EXEMPTED > NOT_STATED.
* unified layer - unified_verdict: one combined classifier per activity: UC-1.0.0 clauses
  (verbatim) + pass-8 clauses, under the UC-1.0.0 classifier.py merge policy (ported unchanged:
  per-factor votes per work, override, grade), with the pass-8 constructs added.

Three-valued logic (True / False / None=unknown). Exact arithmetic: int and Fraction only; JD
doubles are converted with Fraction(x), which is exact. No defaults: a missing fact is unknown.
"""
from __future__ import annotations
import datetime, functools, itertools, json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
def _load(n): return json.loads((HERE / n).read_text(encoding="utf-8"))
UNI = _load("unified_pass8_final.json"); CORPUS = _load("corpus_pass8_final.json"); PROFILES = {p["id"]: p for p in _load("profiles_pass8_final.json")["profiles"]}
GROUPS = {g["id"]: g for g in _load("variants_pass8_final.json")["groups"]}
REC = {r["id"]: r for r in CORPUS["records"]}
CLAUSE = {c["clause_id"]: c for c in CORPUS["clauses"]}
SWITCH_FLAGS = ["include_adjacent_verse_tags", "include_cross_source_definitions", "include_cross_source_readings", "include_synonym_gloss_decodings"]
MAX_COMBINATIONS = 16384   # 8-FINAL J-63: raised from 4096 so vivah (10240 ON / 5120 OFF) stays fully enumerated
NAK = ["Ashvini","Bharani","Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","PurvaPhalguni",
       "UttaraPhalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Mula","PurvaAshadha","UttaraAshadha","Shravana",
       "Dhanishtha","Shatabhisha","PurvaBhadrapada","UttaraBhadrapada","Revati"]
# --- verbatim from UC-1.0.0 classifier.py
UC_PERSONAL_FAMILIES = frozenset({"pregnancy", "birth_day", "journey_day", "direction", "condition"})
PANCHANGA_FAMILIES = frozenset({"nakshatra", "tithi", "vara", "yoga", "karana"})
FACTOR_OF_FAMILY = {"masa": "season", "adhika": "season", "hari": "season", "ayana": "season", "ritu": "season",
                    "sun_sign": "season", "jupiter": "season", "paksha": "tithi", "navamsha": "lagna"}
# --- pass-8 additions (caller-declared families are personal: unknown -> condition, never false)
PERSONAL_FAMILIES = frozenset(UNI["personal_families"])
SKY_FIELDS = frozenset({"nak", "nq", "panchaka", "tord", "tnum", "paksha", "karana", "yoga", "masa", "sun", "ayana", "ritu", "jup",
                        "vara", "lagna", "nav", "sunn", "moon", "jupnav", "jupnavidx", "jupq"})
TAG_NAMES = frozenset({"guru_shukra_asta", "guru_vakra", "jupiter_leo", "janma", "pratikula", "pratishukra", "asaucha", "galagraha",
                       "sopapada", "guru_shuddhi"})
SIGNS = ["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]
EVENT_OF_UC = {"bday": "birth", "bel": "birth", "tdep": "departure", "tret": "return"}

# 8-FINAL (J-62, relayed by J): extended-list texts ON by default; pass include_extended_list_texts=False for core-29 only
DEFAULT_CFG = {"switches": {f: True for f in SWITCH_FLAGS}, "include_extended_list_texts": True, "include_pass8": True,
               "include_modern_and_documentary_profiles": False, "variant_selection": {}}
def cfg_with(**kw):
    c = json.loads(json.dumps(DEFAULT_CFG))
    for k, v in kw.items():
        if k == "switches": c["switches"].update(v)
        else: c[k] = v
    return c

def F(x):
    if isinstance(x, Fraction): return x
    if isinstance(x, dict): return Fraction(int(x["numerator"]), int(x["denominator"]))
    if isinstance(x, (int, float)) and not isinstance(x, bool): return Fraction(x)
    raise TypeError(x)

def _date(s):
    if isinstance(s, (list, tuple)): return datetime.date(*s)
    if isinstance(s, datetime.date): return s
    return datetime.date(int(s[0:4]), int(s[5:7]), int(s[8:10]))

def _cmp(v, op, q):
    a, b = F(v), F(q)
    return {"<": a < b, "<=": a <= b, ">": a > b, ">=": a >= b}[op]

class Env:
    __slots__ = ("ctx", "reading", "basis", "switches", "prescribed")
    def __init__(self, ctx, reading, basis, switches, prescribed=None):
        self.ctx, self.reading, self.basis, self.switches = ctx, reading, basis, switches
        self.prescribed = prescribed

def _elapsed(env, facts, ev):
    e = (env.ctx.get("events") or {}).get(ev); c = facts.get("civil")
    if e is None or c is None: return None
    return (_date(c) - _date(e)).days

def _field(f, facts, env):
    if f in SKY_FIELDS: return facts.get(f)
    if f in EVENT_OF_UC:   # UC-1.0.0 personal day-count fields, computed as windows.personal_ctx does
        d = _elapsed(env, facts, EVENT_OF_UC[f])
        if d is None: return None
        if f == "bel": return d
        if env.reading is None: return None
        return d + (1 if env.reading == "A" else 0)
    return env.ctx.get(f)

def ev(ast, facts, env):
    if isinstance(ast, str): ast = [ast]
    t = ast[0]
    if t == "and":
        res = True
        for a in ast[1]:
            v = ev(a, facts, env)
            if v is False: return False
            if v is None: res = None
        return res
    if t == "or":
        res = False
        for a in ast[1]:
            v = ev(a, facts, env)
            if v is True: return True
            if v is None: res = None
        return res
    if t == "not":
        v = ev(ast[1], facts, env); return None if v is None else not v
    if t == "in":
        v = _field(ast[1], facts, env)
        if v is None: return None
        if ast[1] == "segments": return any(x in v for x in ast[2])
        return any(type(v) is type(x) and v == x for x in ast[2])
    if t == "flag":
        if ast[1] == "first": return env.ctx.get("first")
        return facts.get(ast[1])
    if t == "cmp":
        v = _field(ast[1], facts, env); return None if v is None else _cmp(v, ast[2], ast[3])
    if t == "par":
        v = _field(ast[1], facts, env); return None if v is None else (v % 2 == 0) == (ast[2] == "even")
    if t == "dc":
        d = _elapsed(env, facts, ast[1])
        if d is None: return None
        if d < 0: return False                      # J-44: before the event no day count holds
        if ast[2] == "el": return d in ast[3]
        if env.reading is None: return None
        n = d + 1 if env.reading == "A" else d
        if ast[2] == "in": return n in ast[3]
        if ast[2] == "par": return (n % 2 == 0) == (ast[3] == "even")
        return _cmp(n, ast[3][0], ast[3][1])
    if t == "yr":
        who, basis, kind, arg = ast[1:]
        if basis == "either":
            vs = [ev(["yr", who, b, kind, arg], facts, env) for b in ("birth", "conception")]
            return True if True in vs else (None if None in vs else False)
        if basis == "unstated": basis = env.basis
        if basis is None: return None
        v = env.ctx.get("%s.year_ordinal_from_%s" % (who, basis))
        if v is None: return None
        if kind == "in": return v in arg
        if kind == "par": return (v % 2 == 0) == (arg == "even")
        return _cmp(v, arg[0], arg[1])
    if t == "janma":
        k = ast[1]; jc = env.ctx
        pairs = {"nak": ("janma.nakshatra", "nak"), "tithi": ("janma.tithi_number", "tnum"), "rashi": ("janma.moon_sign", "moon"), "masa": ("janma.masa", "masa")}
        if k == "day": return jc.get("janma.is_birthday")
        a, b = pairs[k]; x, y = jc.get(a), facts.get(b)
        return None if x is None or y is None else x == y
    if t == "yghat":
        if facts.get("yoga") is None: return None
        if facts["yoga"] != ast[1]: return False
        return F(facts["s"]) < F(facts["yoga_start"]) + Fraction(ast[2], 60)
    if t == "yfrac":
        if facts.get("yoga") is None: return None
        if facts["yoga"] != ast[1]: return False
        ys, ye = F(facts["yoga_start"]), F(facts["yoga_end"])
        return F(facts["s"]) < ys + (ye - ys) * Fraction(ast[2], ast[3])
    if t == "tghat":
        if facts.get("tithi_start") is None: return None
        return F(facts["s"]) < F(facts["tithi_start"]) + Fraction(ast[1], 60)
    if t == "sunoff":
        if facts.get("sunn") is None or facts.get("nak") is None: return None
        off = (NAK.index(facts["nak"]) - NAK.index(facts["sunn"])) % 27
        return ast[1] <= off <= ast[2]
    if t == "dfrac":
        if facts.get("day_start") is None or facts.get("day_end") is None: return None
        r, e = F(facts["day_start"]), F(facts["day_end"]); x = F(facts["s"])
        return r <= x < r + (e - r) * Fraction(ast[1], ast[2])
    if t == "dpart":
        a_, b_ = ("day_start", "day_end") if ast[1] == "day" else ("day_end", "next_day_start")
        if facts.get(a_) is None or facts.get(b_) is None: return None
        r, e = F(facts[a_]), F(facts[b_]); x = F(facts["s"])
        if not (r <= x < e): return False
        return r + (e - r) * Fraction(ast[2], ast[4]) <= x < r + (e - r) * Fraction(ast[3], ast[4])
    if t == "nfrac":
        if facts.get("nak") is None: return None
        if facts["nak"] != ast[1]: return False
        if facts.get("nak_start") is None or facts.get("nak_end") is None: return None
        ns, ne = F(facts["nak_start"]), F(facts["nak_end"]); x = F(facts["s"])
        return ns + (ne - ns) * Fraction(ast[2], 60) <= x < ns + (ne - ns) * Fraction(ast[3], 60)
    if t == "moonhouse":
        if facts.get("moon") is None or facts.get("lagna") is None: return None
        return (SIGNS.index(facts["moon"]) - SIGNS.index(facts["lagna"])) % 12 + 1 in ast[1]
    if t == "joff":
        if ast[1] == "rashi":
            b, m = env.ctx.get("janma.moon_sign"), facts.get("moon")
            if b is None or m is None: return None
            return (SIGNS.index(m) - SIGNS.index(b)) % 12 + 1 in ast[2]
        b, m = env.ctx.get("janma.nakshatra"), facts.get("nak")
        if b is None or m is None: return None
        return ((NAK.index(m) - NAK.index(b)) % 27) % 9 + 1 in ast[2]
    if t == "prescribed": return env.prescribed
    if t == "switch": return ev(ast[2] if env.switches[ast[1]] else ast[3], facts, env)
    if t == "true": return True
    if t == "false": return False
    return None   # undef, cond

def _uses(ast, kinds):
    if ast is None: return False
    if isinstance(ast, str): return ast in kinds
    if ast[0] in kinds: return True
    if ast[0] in ("in", "cmp", "par") and ast[1] in kinds: return True
    if ast[0] in ("and", "or"): return any(_uses(a, kinds) for a in ast[1])
    if ast[0] == "not": return _uses(ast[1], kinds)
    if ast[0] == "switch": return _uses(ast[2], kinds) or _uses(ast[3], kinds)
    if ast[0] == "yr": return ("yr_unstated" in kinds and ast[2] == "unstated")
    return False

def _asts(c): return [c.get(k) for k in ("ast", "when", "applicability") if c.get(k) is not None]

# ======================================================================= unified layer
def _annotate(c, general):
    fam = set(c.get("families") or []) - {"undefined"}
    c = dict(c, general=general)
    c["personal"] = bool(fam & PERSONAL_FAMILIES) or c.get("window") == "fallback"   # J-51: fallback needs the caller's word
    c["key"] = tuple(sorted({FACTOR_OF_FAMILY.get(x, x) for x in fam}))
    c["fam"] = frozenset(fam)
    c["tagset"] = frozenset(c.get("tags") or [])
    c["voter"] = c["work"] + (" (general rule)" if general else "")
    return c

def _split_tokens(tokens):
    tags = {x for x in tokens if x in TAG_NAMES}
    return set(tokens) - tags, tags

@functools.lru_cache(maxsize=None)
def _base(act, rite, ext, p8=True):
    a = UNI["activities"][act]
    own = [c for c in a["clauses"] if (c["rites"] is None or rite in c["rites"]) and (ext or not c.get("extended"))
           and (p8 or not str(c.get("origin", "")).startswith("pass8"))]
    allc = [_annotate(c, False) for c in own] + [_annotate(c, True) for c in UNI["general"]]
    groups = sorted({c["variant"]["group"] for c in allc if c.get("variant")})
    return allc, groups

def _off(c, efams, etags):
    if "*" in efams: return True
    if c["fam"] and c["fam"] <= efams: return True
    if c["tagset"] and c["tagset"] <= etags: return True
    return False

def _vote(cs, facts, env, presc):
    """UC-1.0.0 classifier._vote, unchanged except the evaluator (exact, pass-8 nodes)."""
    pos = [c for c in cs if c["effect"] != "F"]; neg = [c for c in cs if c["effect"] == "F"]
    neg_true, neg_unknown = [], []
    for c in neg:
        v = _ev_clause(c, facts, env, presc)
        if v is True: neg_true.append(c["id"])
        elif v is None and c["personal"]: neg_unknown.append(c["id"])
    if neg_true: return "forbid", neg_true
    if pos:
        pt, pu, rmiss, amiss = [], [], [], []
        for c in pos:
            v = _ev_clause(c, facts, env, presc)
            if v is True: pt.append(c["id"])
            elif v is None:
                if c["personal"]: pu.append(c["id"])
            elif c["effect"] == "R": rmiss.append(c["id"])
            else: amiss.append(c["id"])
        if pt: return "allow", pt
        if pu: return "unknown", pu + neg_unknown
        if rmiss: return "forbid", rmiss
        if amiss: return "unlisted", amiss
        return None, []
    if neg_unknown: return "unknown", neg_unknown
    return "allow", []

def _fallback_gate(c, env):
    """J-51: a fallback clause holds only if the caller declares the primary window impossible; undeclared -> unknown."""
    d = env.ctx.get("primary_window_impossible")
    return None if d is None else bool(d)

def _ev_clause(c, facts, env, presc):
    env.prescribed = presc.get(c["work"])
    if c.get("window") == "fallback":
        g = _fallback_gate(c, env)
        if g is False: return False
        v = ev(c["ast"], facts, env)
        return None if (v is True and g is None) else v
    if c.get("applicability") is not None and c["effect"] == "F":
        return ev(["and", [c["applicability"], c["ast"]]], facts, env)
    return ev(c["ast"], facts, env)

def _verdict_one(act, rite, facts, ctx, cfg, combo, reading, basis):
    ext = cfg["include_extended_list_texts"]
    allc, _ = _base(act, rite, ext, cfg.get("include_pass8", True))
    env = Env(ctx, reading, basis, cfg["switches"])
    notes = []
    # variant filter
    cl = [c for c in allc if not c.get("variant") or combo.get(c["variant"]["group"]) == c["variant"]["option"]]
    # primary windows (per work): prescribed = some primary clause true
    presc = {}
    for c in cl:
        if c.get("window") == "primary" and c["effect"] in ("A", "R"):
            env.prescribed = None
            v = ev(c["ast"], facts, env)
            w = c["work"]
            presc[w] = True if (v is True or presc.get(w) is True) else (None if (v is None or w in presc and presc[w] is None) else False)
    # exemptions: UC verbatim (presence) + pass-8 unconditional / conditional
    efams, etags = set(), set()
    for c in cl:
        if c["effect"] != "E": continue
        if c.get("origin") in ("dsl", "spec_model"):
            efams |= {"masa", "adhika"} if c["ast"] == ["flag", "masa"] else {"adhika"}
            continue
        if c.get("applicability") is not None:
            av = ev(c["applicability"], facts, env)
            if av is False: continue
            if av is None: notes.append("exemption %s applies if its condition holds" % c["id"]); continue
        if c.get("when") is not None:
            env.prescribed = presc.get(c["work"])
            v = ev(c["when"], facts, env)
            if v is None: notes.append("exemption %s applies if its condition holds" % c["id"]); continue
            if v is False: continue
        f_, t_ = _split_tokens(c["fams"]); efams |= f_; etags |= t_
    # suspensions (W): while the window holds, clauses whose families all lie in @suspends are off
    suspended = set()
    for c in cl:
        if c["effect"] != "W": continue
        env.prescribed = presc.get(c["work"])
        v = ev(c["ast"], facts, env)
        if v is True:
            suspended |= set(c["suspends"]); notes.append("suspension %s active: %s" % (c["id"], ",".join(c["suspends"])))
        elif v is None:
            notes.append("suspension %s applies if its condition holds" % c["id"])
    def live(c):
        if not c["key"] or _off(c, efams, etags): return False
        if suspended and c["fam"] and c["fam"] <= suspended: return False
        if c.get("window") == "fallback" and presc.get(c["work"]) is True: return False
        if c.get("applicability") is not None and c["effect"] in ("A", "R"):
            av = ev(c["applicability"], facts, env)
            if av is not True:
                if av is None: notes.append("clause %s applies if its condition holds" % c["id"])
                return False
        return True
    overrides = [c for c in cl if c["effect"] == "O"]
    supports = [c for c in cl if c["effect"] == "S"]
    voting = []
    for c in cl:
        if c["effect"] not in ("A", "R", "F") or not live(c): continue
        if c["effect"] == "A" and "time" in c["key"]: supports.append(c); continue
        voting.append(c)
    factors = {}
    for c in voting: factors.setdefault(c["key"], {}).setdefault(c["voter"], []).append(c)
    factors = sorted((k, sorted(v.items())) for k, v in factors.items())
    own_keys = {c["key"] for c in voting if not c["general"]}
    rows = []
    for key, voters in factors:
        allow, forbid, unknown, unlisted = [], [], [], []
        for work, cs in voters:
            kind, ids = _vote(cs, facts, env, presc)
            {"allow": allow, "forbid": forbid, "unknown": unknown, "unlisted": unlisted}.get(kind, []).append((work, ids))
        a, f = len(allow), len(forbid)
        if a + f == 0: result = "condition" if unknown else ("unlisted" if unlisted else None)
        elif f == 0 and not unlisted: result = "unanimous"
        elif f == 0: result = "majority"
        elif a > f: result = "majority"
        elif a == f: result = "tie"
        else: result = "fail"
        if result is None: continue
        rows.append({"key": key, "result": result, "allow": allow, "forbid": forbid, "unknown": unknown, "unlisted": unlisted})
    override = None
    for c in overrides:
        v = _ev_clause(c, facts, env, presc)
        if v is True: override = True
        elif v is None and override is None: override = None if not c["personal"] else "unknown"
    conditions = []
    def blocked(rows_, apply_override):
        out = []
        for r in rows_:
            if r["result"] in ("fail", "tie"):
                if apply_override and set(r["key"]) <= PANCHANGA_FAMILIES: continue
                out.append(r)
        return out
    bad = blocked(rows, override is True)
    if bad and override == "unknown" and not blocked(rows, True):
        bad = []; conditions.append(overrides[0]["id"])
    fails = [r for r in bad if r["result"] == "fail"]; ties = [r for r in bad if r["result"] == "tie"]
    for r in rows:
        if r["unknown"] and r["result"] in ("condition", "unanimous", "majority"):
            conditions.append("|".join(i for _, ids in r["unknown"] for i in ids))
    own = [r for r in rows if r["key"] in own_keys and r["result"] != "condition"]
    agree = sum(len(r["allow"]) for r in own); dissent = sum(len(r["forbid"]) + len(r["unlisted"]) for r in own)
    sup = [c["id"] for c in supports if _ev_clause(c, facts, env, presc) is True]
    defaults = []
    for c in cl:
        if c["effect"] == "D" and c["key"] and c["key"] not in own_keys and _ev_clause(c, facts, env, presc) is True: defaults.append(c["id"])
    if fails: status, grade = "not_now", None
    elif ties: status, grade = "contested", None
    else:
        status = "doable"
        if not own or any(r["result"] == "unlisted" for r in own): grade = "C"
        elif all(r["result"] == "unanimous" for r in own): grade = "A"
        else: grade = "B"
    return {"status": status, "grade": grade, "agree": agree, "dissent": dissent,
            "true": sorted({i for r in rows for _, ids in r["allow"] for i in ids}), "supports": sup, "default_support": sorted(defaults),
            "vetoes": sorted({i for r in fails for _, ids in r["forbid"] for i in ids}),
            "fail_factors": ["+".join(r["key"]) for r in fails], "contested": ["+".join(r["key"]) for r in ties],
            "conditions": conditions, "notes": sorted(set(notes)),
            "unlisted": ["+".join(r["key"]) for r in own if r["result"] == "unlisted"],
            "exempt": sorted(efams | etags), "suspended": sorted(suspended)}

def dimensions(act, rite, ctx, cfg):
    allc, groups = _base(act, rite, cfg["include_extended_list_texts"], cfg.get("include_pass8", True))
    dims = []
    events = ctx.get("events") or {}
    if events and any(_uses(a, {"dc", "bday", "tdep", "tret"}) for c in allc for a in _asts(c)): dims.append(("reading", ["A", "B"]))
    if any(_uses(a, {"yr_unstated"}) for c in allc for a in _asts(c)): dims.append(("year_basis", ["birth", "conception"]))
    sel = cfg.get("variant_selection") or {}
    for g in groups:
        opts = [o["id"] for o in GROUPS[g]["options"]]
        dims.append(("variant:" + g, [sel[g]] if g in sel else opts))
    return dims

def unified_verdict(act, rite, facts, ctx=None, cfg=None):
    """One combined verdict for an activity/rite at one instant. Dual readings, unstated year bases and
    unselected variant groups are enumerated; differing outcomes -> status 'variant' (no default option)."""
    ctx = ctx or {}; cfg = cfg or DEFAULT_CFG
    dims = dimensions(act, rite, ctx, cfg)
    n = 1
    for _, o in dims: n *= len(o)
    if n > MAX_COMBINATIONS:
        return {"status": "variant_unenumerated", "grade": None, "combinations": n, "dimensions": [d for d, _ in dims]}
    outs = []
    for vals in itertools.product(*[o for _, o in dims]):
        d = dict(zip([k for k, _ in dims], vals))
        combo = {k[8:]: v for k, v in d.items() if k.startswith("variant:")}
        v = _verdict_one(act, rite, facts, ctx, cfg, combo, d.get("reading"), d.get("year_basis"))
        outs.append((d, v))
    keyset = {(v["status"], v["grade"], bool(v["conditions"])) for _, v in outs}
    base = dict(outs[0][1], rite=rite, combinations=len(outs), dimensions=[k for k, _ in dims])
    if len(keyset) == 1:
        if len(outs) > 1:   # same status/grade under every combination: report the union of conditions/notes
            base["conditions"] = sorted({x for _, v in outs for x in v["conditions"]})
            base["notes"] = sorted({x for _, v in outs for x in v["notes"]})
        return base
    by = {}
    for d, v in outs: by.setdefault("%s/%s" % (v["status"], v["grade"]), []).append(d)
    statuses = sorted({v["status"] for _, v in outs})
    return dict(base, status="variant", grade=None, variant_statuses=statuses,
                outcomes={k: {"count": len(v), "examples": v[:3]} for k, v in sorted(by.items())},
                deciding_dimensions=_deciding(outs, dims))

def _deciding(outs, dims):
    """Dimensions whose value changes the outcome with all other dimensions fixed."""
    res = []
    for i, (name, opts) in enumerate(dims):
        if len(opts) < 2: continue
        seen = {}
        for d, v in outs:
            rest = tuple((k, x) for k, x in d.items() if k != name)
            seen.setdefault(rest, set()).add((v["status"], v["grade"], bool(v.get("conditions"))))
        if any(len(s) > 1 for s in seen.values()): res.append(name)
    return res

def unified_activity(act, facts, ctx=None, cfg=None):
    return {r: unified_verdict(act, r, facts, ctx, cfg) for r in UNI["activities"][act]["rites"]}

# ======================================================================= spec layer
def _spec_outcome(c, facts, env):
    eff = c["effect"]
    if c.get("applicability") is not None:
        av = ev(c["applicability"], facts, env)
        if av is False: return "NOT_APPLICABLE"
        if av is None: return "MISSING_FACT"
    v = ev(c["ast"], facts, env)
    if c.get("window") == "fallback":
        g = env.ctx.get("primary_window_impossible")
        if g is False: return "NOT_APPLICABLE"
        if v is True and g is None: return "MISSING_FACT"
    if v is None: return "MISSING_FACT"
    if eff == "F": return "FORBID_MATCHED" if v else "FORBID_NOT_TRIGGERED"
    if eff == "R": return "REQUIREMENT_MET" if v else "REQUIREMENT_UNMET"
    return "ALLOW_MATCHED" if v else "ALLOW_NOT_MATCHED"

def _spec_clauses(prof, cfg):
    ext = cfg["include_extended_list_texts"]
    out = []
    for rid in prof["gating_record_ids"]:
        r = REC[rid]
        if r["extended_list"] and not ext: continue
        for cid in r["clause_ids"]:
            c = CLAUSE[cid]
            if c["effect"] in ("A", "R", "F", "E", "W", "O"): out.append(c)
    return out

def _spec_one(prof, cs, facts, ctx, cfg, combo, reading, basis):
    env = Env(ctx, reading, basis, cfg["switches"])
    cs = [c for c in cs if not c.get("variant") or combo.get(c["variant"]["group"]) == c["variant"]["option"]]
    presc = None
    prim = [c for c in cs if c.get("window") == "primary" and c["effect"] in ("A", "R")]
    if prim:
        vs = [ev(c["ast"], facts, env) for c in prim]
        presc = True if True in vs else (None if None in vs else False)
    env.prescribed = presc
    efams, etags, susp, notes = set(), set(), set(), []
    for c in cs:
        if c["effect"] == "E":
            ok = True
            for k in ("applicability", "when"):
                if c.get(k) is not None:
                    v = ev(c[k], facts, env)
                    if v is None: notes.append("exemption %s applies if its condition holds" % c["clause_id"]); ok = False
                    elif v is False: ok = False
            if ok:
                f_, t_ = _split_tokens(c["fams"]); efams |= f_; etags |= t_
        elif c["effect"] == "W":
            v = ev(c["ast"], facts, env)
            if v is True: susp |= set(c["suspends"])
            elif v is None: notes.append("suspension %s applies if its condition holds" % c["clause_id"])
    outs = {}
    for c in cs:
        if c["effect"] not in ("A", "R", "F"): continue
        st = REC[c["record_id"]]["execution_state_by_switch"]["".join("1" if cfg["switches"][f] else "0" for f in SWITCH_FLAGS)]
        if st == "NOT_FORMALIZED": continue
        fam = set(c.get("families") or []) - {"undefined"}
        o = _spec_outcome(c, facts, env)
        off = ("*" in efams or (fam and fam <= efams) or (c.get("tags") and set(c["tags"]) <= etags) or (fam and fam <= susp)
               or (c.get("window") == "fallback" and presc is True))
        if off: o = "EXEMPTED" if o in ("FORBID_MATCHED", "REQUIREMENT_UNMET") else "NOT_APPLICABLE"
        outs[c["clause_id"]] = o
    vals = [v for v in outs.values() if v != "NOT_APPLICABLE"]
    if not vals: st, rs = "NOT_STATED", "NO_APPLICABLE_RULE"
    elif any(v in ("FORBID_MATCHED", "REQUIREMENT_UNMET") for v in vals): st, rs = "FORBIDDEN", "FORBID_MATCHED" if "FORBID_MATCHED" in vals else "REQUIREMENT_UNMET"
    elif "MISSING_FACT" in vals: st, rs = "UNKNOWN", "MISSING_FACT"
    elif any(v in ("ALLOW_MATCHED", "REQUIREMENT_MET") for v in vals): st, rs = "ALLOWED", "ALLOW_OR_REQUIREMENT_SATISFIED"
    elif "EXEMPTED" in vals: st, rs = "EXEMPTED", "PROHIBITION_EXEMPTED_IN_SOURCE"
    else: st, rs = "NOT_STATED", "ALL_APPLICABLE_RULES_SILENT"
    return {"status": st, "reason": rs, "clause_outcomes": dict(sorted(outs.items())), "notes": sorted(set(notes))}

def evaluate_profile(pid, facts, ctx=None, cfg=None):
    ctx = ctx or {}; cfg = cfg or DEFAULT_CFG
    prof = PROFILES[pid]
    key = "".join("1" if cfg["switches"][f] else "0" for f in SWITCH_FLAGS)
    cert = prof["certificate_by_switch"]["extended_on" if cfg["include_extended_list_texts"] else "extended_off"][key]
    base = {"profile_id": pid, "certificate": cert, "switch_key": key}
    if cert in ("EXCLUDED_EXTENDED_LIST_OFF",): return dict(base, status="NOT_STATED", reason="PROFILE_EXCLUDED_BY_FLAG")
    if cert.startswith("NO_"): return dict(base, status="NOT_STATED", reason="PROFILE_HAS_NO_DECIDING_GATING_CONDITION")
    if cert == "UNRESOLVED": return dict(base, status="NOT_STATED", reason="PROFILE_UNRESOLVED_NOT_FORMALIZED")
    cs = _spec_clauses(prof, cfg)
    dims = []
    if (ctx.get("events") or {}) and any(_uses(a, {"dc"}) for c in cs for a in _asts(c)): dims.append(("reading", ["A", "B"]))
    if any(_uses(a, {"yr_unstated"}) for c in cs for a in _asts(c)): dims.append(("year_basis", ["birth", "conception"]))
    sel = cfg.get("variant_selection") or {}
    for g in sorted({c["variant"]["group"] for c in cs if c.get("variant")}):
        dims.append(("variant:" + g, [sel[g]] if g in sel else [o["id"] for o in GROUPS[g]["options"]]))
    outs = []
    for vals in itertools.product(*[o for _, o in dims]):
        d = dict(zip([k for k, _ in dims], vals))
        combo = {k[8:]: v for k, v in d.items() if k.startswith("variant:")}
        outs.append((d, _spec_one(prof, cs, facts, ctx, cfg, combo, d.get("reading"), d.get("year_basis"))))
    sts = {(v["status"], v["reason"]) for _, v in outs}
    r = dict(base, **outs[0][1], combinations=len(outs), dimensions=[k for k, _ in dims])
    if len(sts) == 1: return r
    return dict(r, status="VARIANT", reason="OUTCOMES_DIFFER_ACROSS_UNRESOLVED_DIMENSIONS",
                variant_outcomes=sorted({"%s/%s" % s for s in sts}), deciding_dimensions=_deciding(
                    [(d, {"status": v["status"], "grade": v["reason"]}) for d, v in outs], dims))

def evaluate_activity_spec(act, facts, ctx=None, cfg=None):
    return {pid: evaluate_profile(pid, facts, ctx, cfg) for pid in sorted(PROFILES) if PROFILES[pid]["activity_id"] == act}

def evaluate_clause(cid, facts, ctx=None, cfg=None):
    """One clause on its own (1.0.2 evaluate_rule analogue): dual reading / unstated year basis enumerated;
    outcomes differ -> VARIANT with the per-dimension outcomes. Exemptions and votes are not applied here."""
    ctx = ctx or {}; cfg = cfg or DEFAULT_CFG; c = CLAUSE[cid]
    if c["effect"] not in ("A", "R", "F"): return {"clause_id": cid, "outcome": "NOT_A_GATE", "effect": c["effect"]}
    dims = []
    if (ctx.get("events") or {}) and any(_uses(a, {"dc"}) for a in _asts(c)): dims.append(("reading", ["A", "B"]))
    if any(_uses(a, {"yr_unstated"}) for a in _asts(c)): dims.append(("year_basis", ["birth", "conception"]))
    outs = {}
    for vals in itertools.product(*[o for _, o in dims]):
        d = dict(zip([k for k, _ in dims], vals))
        env = Env(ctx, d.get("reading"), d.get("year_basis"), cfg["switches"])
        outs[vals] = _spec_outcome(c, facts, env)
    s = set(outs.values())
    res = {"clause_id": cid, "effect": c["effect"], "dimensions": [k for k, _ in dims]}
    if len(s) == 1: return dict(res, outcome=s.pop())
    return dict(res, outcome="VARIANT", outcomes={"/".join(k): v for k, v in sorted(outs.items())})
