"""supplement unified classifier (8-CORE-1.0.0): UC-1.0.0 plus the core-29 texts.

One combined classifier per activity and rite: the UC-1.0.0 clauses
(verbatim) plus the supplement clauses of the build
(``data/muhurta_activity_rules_base.json``, vendored by ``scripts/muhurta_unified/
build_rules.py``), under the UC-1.0.0 merge policy (``classifier.py``:
factor keys, one vote per work per key, unanimous / majority / tie / fail,
override, grade A/B/C).  The semantics are those of the reference
``evaluator_rules_base.unified_verdict``; the parity test compares this module
with the reference output on a sky sweep.

supplement constructs
-----------------
* caller-declared facts (performer varna / veda, birth order, sex, entry
  type, kshaya paksha day count, pratikula embargo, Venus direction, planet
  states, event dates ...) are *personal*: when missing the clause is a
  condition of the window ("doable if your details fit"), never a pass or
  a fail (note 42);
* E exemptions with tags and ``@when`` (evaluated per instant, note 37), global
  per activity as in UC (note 38);
* W suspending windows (bride entry, namakarana prescribed day, cradling):
  while the window holds, clauses whose families all lie in ``@suspends``
  are off;
* primary / fallback windows: a fallback clause is off while a same-work
  primary holds and otherwise needs ``primary_window_impossible`` (note 51);
* D default support (Taittiriya Brahmana deva / yama stars, Khadira and
  Apastamba general rules) never votes; it is listed only where the
  activity has no own clause on that factor (note 39);
* stages (note 45), extended-list clauses only with
  ``include_extended_list_texts`` (default on since RULES, note 62; off runs
  the core-29 texts only);
* variant groups, the dual day-count reading (A: event day = day 1, B: day
  0) and an unstated year basis are enumerated (cap 16384, note 63); when the outcome
  differs the status is ``variant`` with the deciding dimensions (no default
  option, note 47).

Exact arithmetic: ghatika portions and yoga fractions are compared exactly
(``exact.py``), rational inputs are ``Fraction``.

Speed: the reference enumerates every combination (2560 for vivah) at every
instant.  Here the combination space is split: groups that change the
exemptions, suspensions, overrides or primary windows ("outer") are
enumerated with the day-count reading and the year basis; every other group
only adds or removes votes on its own factor keys, so groups sharing keys
form clusters that are enumerated on their own and combined through
boolean summaries.  The result (status, grade, conditions, notes, variant
statuses, deciding dimensions) is the reference's; the parity test checks
it.
"""

from __future__ import annotations

import datetime
import functools
import itertools
import json
from fractions import Fraction
from pathlib import Path

from .exact import lt_part, lt_sum

# RULES-1.0.0 (the 8-CORE file ``muhurta_activity_rules_base.json`` stays vendored beside it).
DATA = Path(__file__).resolve().parent / "data" / "muhurta_activity_rules.json"
U = json.loads(DATA.read_text(encoding="utf-8"))
VERSION = U["version"]
ACTIVITIES = sorted(U["activities"])
GROUPS = {g["id"]: g for g in U["groups"]}
SWITCH_FLAGS = list(U["switch_flags"])
MAX_COMBINATIONS = int(U["max_combinations"])
NAK = [
    "Ashvini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "PurvaPhalguni",
    "UttaraPhalguni", "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha",
    "Jyeshtha", "Mula", "PurvaAshadha", "UttaraAshadha", "Shravana",
    "Dhanishtha", "Shatabhisha", "PurvaBhadrapada", "UttaraBhadrapada",
    "Revati",
]  # fmt: skip
NAK_INDEX = {n: i for i, n in enumerate(NAK)}
SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio",
    "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]  # fmt: skip
SIGN_INDEX = {n: i for i, n in enumerate(SIGNS)}
PANCHANGA_FAMILIES = frozenset({"nakshatra", "tithi", "vara", "yoga", "karana"})
FACTOR_OF_FAMILY = {
    "masa": "season",
    "adhika": "season",
    "hari": "season",
    "ayana": "season",
    "ritu": "season",
    "sun_sign": "season",
    "jupiter": "season",
    "paksha": "tithi",
    "navamsha": "lagna",
}
PERSONAL_FAMILIES = frozenset(U["personal_families"])
SKY_FIELDS = frozenset(
    {
        "nak", "nq", "panchaka", "tord", "tnum", "paksha", "karana", "yoga",
        "masa", "sun", "ayana", "ritu", "jup", "vara", "lagna", "nav", "sunn",
        "moon", "jupnav", "jupnavidx", "jupq",
    }
)  # fmt: skip
TAG_NAMES = frozenset(
    {
        "guru_shukra_asta", "guru_vakra", "jupiter_leo", "janma", "pratikula",
        "pratishukra", "asaucha", "galagraha", "sopapada", "guru_shuddhi",
    }
)  # fmt: skip
EVENT_OF_UC = {"bday": "birth", "bel": "birth", "tdep": "departure", "tret": "return"}
JANMA_PAIRS = {
    "nak": ("janma.nakshatra", "nak"),
    "tithi": ("janma.tithi_number", "tnum"),
    "rashi": ("janma.moon_sign", "moon"),
    "masa": ("janma.masa", "masa"),
}


def default_cfg() -> dict:
    return {
        "switches": {f: True for f in SWITCH_FLAGS},
        "include_extended_list_texts": True,  # note 62: extended list on by default
        "include_supplement": True,
        "variant_selection": {},
    }


DEFAULT_CFG = default_cfg()


def cfg_with(**kw) -> dict:
    c = default_cfg()
    for k, v in kw.items():
        if k == "switches":
            c["switches"].update(v)
        else:
            c[k] = v
    return c


# ------------------------------------------------------------- evaluation
def F(x) -> Fraction:  # noqa: N802 - the reference name
    if isinstance(x, Fraction):
        return x
    if isinstance(x, dict):
        return Fraction(int(x["numerator"]), int(x["denominator"]))
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return Fraction(x)
    raise TypeError(x)


def _date(s) -> datetime.date:
    if isinstance(s, (list, tuple)):
        return datetime.date(*s)
    if isinstance(s, datetime.date):
        return s
    return datetime.date(int(s[0:4]), int(s[5:7]), int(s[8:10]))


def _cmp(v, op, q) -> bool:
    a, b = F(v), F(q)
    if op == "<":
        return a < b
    if op == "<=":
        return a <= b
    if op == ">":
        return a > b
    return a >= b


def _lt_sum(s, base, num, den) -> bool:
    if type(s) is float and type(base) is float:
        return lt_sum(s, base, num, den)
    return F(s) < F(base) + Fraction(num, den)


def _le(a, b) -> bool:
    return a <= b if type(a) is float and type(b) is float else F(a) <= F(b)


def _lt(a, b) -> bool:
    return a < b if type(a) is float and type(b) is float else F(a) < F(b)


def _lt_part(s, a, b, num, den) -> bool:
    if type(s) is float and type(a) is float and type(b) is float:
        return lt_part(s, a, b, num, den)
    fa = F(a)
    return F(s) < fa + (F(b) - fa) * Fraction(num, den)


class Env:
    __slots__ = (
        "ctx", "reading", "basis", "switches", "prescribed", "events", "memo",
    )  # fmt: skip

    def __init__(self, ctx, reading, basis, switches, prescribed=None, memo=None):
        self.ctx, self.reading, self.basis, self.switches = (
            ctx,
            reading,
            basis,
            switches,
        )
        self.prescribed = prescribed
        self.events = ctx.get("events") or {}
        self.memo = memo  # clause values shared by the combinations of one verdict


def _elapsed(env: Env, facts, ev_name):
    e = env.events.get(ev_name)
    c = facts.get("civil")
    if e is None or c is None:
        return None
    return (_date(c) - _date(e)).days


# Person fields that change with the sky: computed from the birth chart
# (janma Moon sign, nakshatra and lagna) and the instant's Moon sign,
# nakshatra and lagna when the context carries the doer's computed birth
# chart (JANMA_FROM_CHART), unless the caller states them. Without a computed
# chart they stay caller-declared, as in the rule specification.
JANMA_FROM_CHART = "janma.from_birth_chart"
DERIVED_JANMA = {
    "janma.chandrashtama": "moon",
    "janma.moon_gocara_weak": "moon",
    "janma.star_count_from_birth_star": "nak",
    "janma.lagna_is_upacaya_from_birth": "lagna",
}
UPACAYA = (3, 6, 10, 11)


def _derived_janma(f, facts, env: Env):
    from astrology.panchanga.muhurta import calculate_chandrabala, calculate_tarabala

    if f == "janma.star_count_from_birth_star":
        b, n = env.ctx.get("janma.nakshatra"), facts.get("nak")
        if b is None or n is None:
            return None
        return calculate_tarabala(NAK_INDEX[b], NAK_INDEX[n])["count"]
    if f == "janma.lagna_is_upacaya_from_birth":
        b, lg = env.ctx.get("janma.lagna"), facts.get("lagna")
        if b is None or lg is None:
            return None
        return (SIGN_INDEX[lg] - SIGN_INDEX[b]) % 12 + 1 in UPACAYA
    b, m = env.ctx.get("janma.moon_sign"), facts.get("moon")
    if b is None or m is None:
        return None
    cb = calculate_chandrabala(SIGN_INDEX[b], SIGN_INDEX[m])
    if f == "janma.chandrashtama":
        return cb["is_ashtama_chandra"]
    return not cb["is_chandrabala_good"]


def _field(f, facts, env: Env):
    if f in SKY_FIELDS:
        return facts.get(f)
    if f in DERIVED_JANMA and env.ctx.get(f) is None and env.ctx.get(JANMA_FROM_CHART):
        return _derived_janma(f, facts, env)
    if f in EVENT_OF_UC:
        d = _elapsed(env, facts, EVENT_OF_UC[f])
        if d is None:
            return None
        if f == "bel":
            return d
        if env.reading is None:
            return None
        return d + (1 if env.reading == "A" else 0)
    return env.ctx.get(f)


def ev(ast, facts, env: Env):
    """Three-valued: True / False / None (unknown)."""
    if isinstance(ast, str):
        ast = [ast]
    t = ast[0]
    if t == "and":
        res = True
        for a in ast[1]:
            v = ev(a, facts, env)
            if v is False:
                return False
            if v is None:
                res = None
        return res
    if t == "or":
        res = False
        for a in ast[1]:
            v = ev(a, facts, env)
            if v is True:
                return True
            if v is None:
                res = None
        return res
    if t == "not":
        v = ev(ast[1], facts, env)
        return None if v is None else not v
    if t == "in":
        v = _field(ast[1], facts, env)
        if v is None:
            return None
        if ast[1] == "segments":
            return any(x in v for x in ast[2])
        tv = type(v)
        choices = ast[2]
        if len(choices) > 4 and (tv is str or tv is int):
            i = id(ast)
            indexed = _MEMBERSHIP.get(i)
            if indexed is None:
                try:
                    indexed = (
                        ast,
                        frozenset(x for x in choices if type(x) is str),
                        frozenset(x for x in choices if type(x) is int),
                    )
                except TypeError:
                    indexed = (ast, None, None)
                _MEMBERSHIP[i] = indexed
            if tv is str and indexed[1] is not None:
                return v in indexed[1]
            if tv is int and indexed[2] is not None:
                return v in indexed[2]
        return any(type(x) is tv and v == x for x in choices)
    if t == "flag":
        if ast[1] == "first":
            return env.ctx.get("first")
        return facts.get(ast[1])
    if t == "cmp":
        v = _field(ast[1], facts, env)
        return None if v is None else _cmp(v, ast[2], ast[3])
    if t == "par":
        v = _field(ast[1], facts, env)
        return None if v is None else (v % 2 == 0) == (ast[2] == "even")
    if t == "dc":
        d = _elapsed(env, facts, ast[1])
        if d is None:
            return None
        if d < 0:
            return False  # note 44: before the event no day count holds
        if ast[2] == "el":
            return d in ast[3]
        if env.reading is None:
            return None
        n = d + 1 if env.reading == "A" else d
        if ast[2] == "in":
            return n in ast[3]
        if ast[2] == "par":
            return (n % 2 == 0) == (ast[3] == "even")
        return _cmp(n, ast[3][0], ast[3][1])
    if t == "yr":
        who, basis, kind, arg = ast[1:]
        if basis == "either":
            vs = [
                ev(["yr", who, b, kind, arg], facts, env)
                for b in ("birth", "conception")
            ]
            return True if True in vs else (None if None in vs else False)
        if basis == "unstated":
            basis = env.basis
        if basis is None:
            return None
        v = env.ctx.get(f"{who}.year_ordinal_from_{basis}")
        if v is None:
            return None
        if kind == "in":
            return v in arg
        if kind == "par":
            return (v % 2 == 0) == (arg == "even")
        return _cmp(v, arg[0], arg[1])
    if t == "janma":
        k = ast[1]
        if k == "day":
            return env.ctx.get("janma.is_birthday")
        a, b = JANMA_PAIRS[k]
        x, y = env.ctx.get(a), facts.get(b)
        return None if x is None or y is None else x == y
    if t == "yghat":
        if facts.get("yoga") is None:
            return None
        if facts["yoga"] != ast[1]:
            return False
        return _lt_sum(facts["s"], facts["yoga_start"], ast[2], 60)
    if t == "yfrac":
        if facts.get("yoga") is None:
            return None
        if facts["yoga"] != ast[1]:
            return False
        return _lt_part(
            facts["s"], facts["yoga_start"], facts["yoga_end"], ast[2], ast[3]
        )
    if t == "tghat":
        if facts.get("tithi_start") is None:
            return None
        return _lt_sum(facts["s"], facts["tithi_start"], ast[1], 60)
    if t == "sunoff":
        if facts.get("sunn") is None or facts.get("nak") is None:
            return None
        off = (NAK_INDEX[facts["nak"]] - NAK_INDEX[facts["sunn"]]) % 27
        return ast[1] <= off <= ast[2]
    if t == "dfrac":  # first n/d of the day (sunrise to sunset)
        r, e = facts.get("day_start"), facts.get("day_end")
        if r is None or e is None:
            return None
        x = facts["s"]
        return _le(r, x) and _lt_part(x, r, e, ast[1], ast[2])
    if t == "dpart":  # [a/d, b/d) of the day or the night (note 61 muhurtas)
        ka, kb = (
            ("day_start", "day_end")
            if ast[1] == "day"
            else ("day_end", "next_day_start")
        )
        r, e = facts.get(ka), facts.get(kb)
        if r is None or e is None:
            return None
        x = facts["s"]
        if not (_le(r, x) and _lt(x, e)):
            return False
        return (not _lt_part(x, r, e, ast[2], ast[4])) and _lt_part(
            x, r, e, ast[3], ast[4]
        )
    if t == "nfrac":  # ghatikas a..b of 60 over the nakshatra's span
        if facts.get("nak") is None:
            return None
        if facts["nak"] != ast[1]:
            return False
        ns, ne = facts.get("nak_start"), facts.get("nak_end")
        if ns is None or ne is None:
            return None
        x = facts["s"]
        return (not _lt_part(x, ns, ne, ast[2], 60)) and _lt_part(x, ns, ne, ast[3], 60)
    if t == "moonhouse":
        m, lg = facts.get("moon"), facts.get("lagna")
        if m is None or lg is None:
            return None
        return (SIGN_INDEX[m] - SIGN_INDEX[lg]) % 12 + 1 in ast[1]
    if t == "joff":
        if ast[1] == "rashi":
            b, m = env.ctx.get("janma.moon_sign"), facts.get("moon")
            if b is None or m is None:
                return None
            return (SIGN_INDEX[m] - SIGN_INDEX[b]) % 12 + 1 in ast[2]
        b, m = env.ctx.get("janma.nakshatra"), facts.get("nak")
        if b is None or m is None:
            return None
        return ((NAK_INDEX[m] - NAK_INDEX[b]) % 27) % 9 + 1 in ast[2]
    if t == "prescribed":
        return env.prescribed
    if t == "switch":
        return ev(ast[2] if env.switches[ast[1]] else ast[3], facts, env)
    if t == "true":
        return True
    if t == "false":
        return False
    return None  # undef, cond


_DEPS: dict = {}
_MEMBERSHIP: dict = {}


def _cev(ast, facts, env: Env):
    """``ev`` of a clause's own condition, memoised within one verdict on the
    parts of the environment it reads (day-count reading, year basis,
    prescribed window); every other input is fixed for the verdict."""
    memo = env.memo
    if memo is None:
        return ev(ast, facts, env)
    i = id(ast)
    d = _DEPS.get(i)
    if d is None:
        d = _DEPS[i] = (
            ast,  # keeps the id alive and unique
            _uses(ast, {"dc", "bday", "tdep", "tret"}),
            _uses(ast, {"yr_unstated"}),
            _uses(ast, {"prescribed"}),
        )
    k = (
        i,
        env.reading if d[1] else None,
        env.basis if d[2] else None,
        env.prescribed if d[3] else None,
    )
    try:
        return memo[k]
    except KeyError:
        v = memo[k] = ev(ast, facts, env)
        return v


def _has_year_ordinals(ctx) -> bool:
    """Whether an unstated year basis can matter: without any
    ``*.year_ordinal_from_*`` fact every ``yr`` node is unknown either way."""
    return any(".year_ordinal_from_" in k for k in ctx)


def _and3(a, b):
    if a is False or b is False:
        return False
    return None if a is None or b is None else True


def _uses(ast, kinds) -> bool:
    if ast is None:
        return False
    if isinstance(ast, str):
        return ast in kinds
    if ast[0] in kinds:
        return True
    if ast[0] in ("in", "cmp", "par") and ast[1] in kinds:
        return True
    if ast[0] in ("and", "or"):
        return any(_uses(a, kinds) for a in ast[1])
    if ast[0] == "not":
        return _uses(ast[1], kinds)
    if ast[0] == "switch":
        return _uses(ast[2], kinds) or _uses(ast[3], kinds)
    if ast[0] == "yr":
        return "yr_unstated" in kinds and ast[2] == "unstated"
    return False


def asts(c) -> list:
    return [c.get(k) for k in ("ast", "when", "applicability") if c.get(k) is not None]


# ------------------------------------------------------------------ plan
def _annotate(c, general, idx):
    fam = set(c.get("families") or []) - {"undefined"}
    c = dict(c, general=general)
    c["personal"] = bool(fam & PERSONAL_FAMILIES) or c.get("window") == "fallback"
    c["key"] = tuple(sorted({FACTOR_OF_FAMILY.get(x, x) for x in fam}))
    c["fam"] = frozenset(fam)
    c["tagset"] = frozenset(c.get("tags") or [])
    c["voter"] = c["work"] + (" (general rule)" if general else "")
    c["idx"] = idx
    return c


class Plan:
    """The clauses of one activity and rite under one extended / supplement mode."""

    def __init__(self, act: str, rite: str, ext: bool, supp: bool = True):
        a = U["activities"][act]
        self.act, self.rite, self.ext, self.supp = act, rite, ext, supp
        own = [
            c
            for c in a["clauses"]
            if (c["rites"] is None or rite in c["rites"])
            and (ext or not c.get("extended"))
            and (supp or not str(c.get("origin", "")).startswith("supplement"))
        ]
        raw = [(c, False) for c in own] + [(c, True) for c in U["general"]]
        self.allc = [_annotate(c, g, i) for i, (c, g) in enumerate(raw)]
        self.by_id = {c["id"]: c for c in self.allc}
        self.groups = sorted(
            {c["variant"]["group"] for c in self.allc if c.get("variant")}
        )
        outer = set()
        for c in self.allc:
            v = c.get("variant")
            if v and (c["effect"] in ("E", "W", "O") or c.get("window") == "primary"):
                outer.add(v["group"])
        self.outer = frozenset(outer)
        self.uses_reading = any(
            _uses(x, {"dc", "bday", "tdep", "tret"}) for c in self.allc for x in asts(c)
        )
        self.uses_yr = any(
            _uses(x, {"yr_unstated"}) for c in self.allc for x in asts(c)
        )
        self.primary = [
            c
            for c in self.allc
            if c.get("window") == "primary" and c["effect"] in ("A", "R")
        ]
        self.exempt = [c for c in self.allc if c["effect"] == "E"]
        self.votable = [c for c in self.allc if c["effect"] in ("A", "R", "F")]
        self.overriding = [c for c in self.allc if c["effect"] == "O"]
        self.suspend = [c for c in self.allc if c["effect"] == "W"]
        # what the votes (A / R / F / O clauses) read of the outer choice
        votes = [c for c in self.allc if c["effect"] in ("A", "R", "F", "O")]
        self.vote_outer = tuple(
            sorted({c["variant"]["group"] for c in votes if c.get("variant")} & outer)
        )
        self.vote_reading = any(
            _uses(x, {"dc", "bday", "tdep", "tret"}) for c in votes for x in asts(c)
        )
        self.vote_basis = any(_uses(x, {"yr_unstated"}) for c in votes for x in asts(c))


@functools.cache
def plan(act: str, rite: str, ext: bool = False, supp: bool = True) -> Plan:
    return Plan(act, rite, ext, supp)


def rites(act: str) -> list[str]:
    return list(U["activities"][act]["rites"])


def dimensions(p: Plan, ctx: dict, cfg: dict) -> list:
    dims = []
    if (ctx.get("events") or {}) and p.uses_reading:
        r = cfg.get("reading")
        dims.append(("reading", [r] if r else ["A", "B"]))
    if p.uses_yr:
        y = cfg.get("year_basis")
        dims.append(("year_basis", [y] if y else ["birth", "conception"]))
    sel = cfg.get("variant_selection") or {}
    for g in p.groups:
        opts = [o["id"] for o in GROUPS[g]["options"]]
        dims.append(("variant:" + g, [sel[g]] if g in sel else opts))
    return dims


def _off(c, efams, etags) -> bool:
    if "*" in efams:
        return True
    if c["fam"] and c["fam"] <= efams:
        return True
    return bool(c["tagset"] and c["tagset"] <= etags)


def _ev_clause(c, facts, env: Env, presc):
    env.prescribed = presc.get(c["work"])
    if c.get("window") == "fallback":
        d = env.ctx.get("primary_window_impossible")
        g = None if d is None else bool(d)
        if g is False:
            return False
        v = _cev(c["ast"], facts, env)
        return None if (v is True and g is None) else v
    if c.get("applicability") is not None and c["effect"] == "F":
        return _and3(_cev(c["applicability"], facts, env), _cev(c["ast"], facts, env))
    return _cev(c["ast"], facts, env)


def _vote_vals(cs):
    """UC-1.0.0 classifier._vote over precomputed (clause, value) pairs."""
    neg_true, neg_unknown = [], []
    has_pos = False
    for c, v in cs:
        if c["effect"] == "F":
            if v is True:
                neg_true.append(c["id"])
            elif v is None and c["personal"]:
                neg_unknown.append(c["id"])
        else:
            has_pos = True
    if neg_true:
        return "forbid", neg_true
    if has_pos:
        pt, pu, rmiss, amiss = [], [], [], []
        for c, v in cs:
            if c["effect"] == "F":
                continue
            if v is True:
                pt.append(c["id"])
            elif v is None:
                if c["personal"]:
                    pu.append(c["id"])
            elif c["effect"] == "R":
                rmiss.append(c["id"])
            else:
                amiss.append(c["id"])
        if pt:
            return "allow", pt
        if pu:
            return "unknown", pu + neg_unknown
        if rmiss:
            return "forbid", rmiss
        if amiss:
            return "unlisted", amiss
        return None, []
    if neg_unknown:
        return "unknown", neg_unknown
    return "allow", []


def _row(key, voters):
    """voters: [(work, [(clause, value)])] sorted by work -> row or None."""
    allow, forbid, unknown, unlisted = [], [], [], []
    for work, cs in voters:
        kind, ids = _vote_vals(cs)
        if kind == "allow":
            allow.append((work, ids))
        elif kind == "forbid":
            forbid.append((work, ids))
        elif kind == "unknown":
            unknown.append((work, ids))
        elif kind == "unlisted":
            unlisted.append((work, ids))
    a, f = len(allow), len(forbid)
    if a + f == 0:
        result = "condition" if unknown else ("unlisted" if unlisted else None)
    elif f == 0 and not unlisted:
        result = "unanimous"
    elif f == 0 or a > f:
        result = "majority"
    elif a == f:
        result = "tie"
    else:
        result = "fail"
    if result is None:
        return None
    return {
        "key": key,
        "result": result,
        "allow": allow,
        "forbid": forbid,
        "unknown": unknown,
        "unlisted": unlisted,
    }


class _Outer:
    """Everything fixed by the outer dimensions at one instant."""

    __slots__ = (
        "env", "presc", "efams", "etags", "suspended", "notes", "override",
        "voting", "supports", "cl", "bkey", "cached", "na", "live_notes",
        "incl", "plan", "rows",
    )  # fmt: skip


def _cl(o) -> list:
    """The clauses of this outer choice, in clause order."""
    if o.cl is None:
        o.cl = [c for c in o.plan.allc if o.incl(c)]
    return o.cl


def _outer(
    p: Plan, facts, ctx, cfg, combo, reading, basis, inner: frozenset, memo=None
):
    """Exemptions, suspensions, primary windows, override and the clause
    values for the outer choice ``combo``; clauses of ``inner`` groups are
    kept with all their options (tagged by their variant)."""
    o = _Outer()
    env = Env(ctx, reading, basis, cfg["switches"], memo=memo)
    o.env = env
    notes: list[str] = []

    def incl(c):
        v = c.get("variant")
        return not v or v["group"] in inner or combo.get(v["group"]) == v["option"]

    o.incl = incl
    o.plan = p
    o.rows = None
    selected = getattr(p, "_selected", None)
    if selected is None:
        selected = p._selected = {}
    try:
        sel_key = (tuple(combo.items()), inner)
        sel = selected.get(sel_key)
    except TypeError:
        sel_key = None
        sel = None
    if sel is None:
        sel = tuple(
            [c for c in group if incl(c)]
            for group in (
                p.primary,
                p.exempt,
                p.suspend,
                p.votable,
                p.overriding,
                p.allc,
            )
        )
        if sel_key is not None:
            if len(selected) >= 64:
                selected.clear()
            selected[sel_key] = sel
    primary, exempt, suspend, votable, overriding, included = sel
    o.cl = included
    presc: dict = {}
    for c in primary:
        env.prescribed = None
        v = _cev(c["ast"], facts, env)
        w = c["work"]
        presc[w] = (
            True
            if (v is True or presc.get(w) is True)
            else (None if (v is None or (w in presc and presc[w] is None)) else False)
        )
    efams, etags = set(), set()
    for c in exempt:
        if c.get("origin") in ("dsl", "spec_model"):
            efams |= {"masa", "adhika"} if c["ast"] == ["flag", "masa"] else {"adhika"}
            continue
        if c.get("applicability") is not None:
            av = _cev(c["applicability"], facts, env)
            if av is False:
                continue
            if av is None:
                notes.append(f"exemption {c['id']} applies if its condition holds")
                continue
        if c.get("when") is not None:
            env.prescribed = presc.get(c["work"])
            v = _cev(c["when"], facts, env)
            if v is None:
                notes.append(f"exemption {c['id']} applies if its condition holds")
                continue
            if v is False:
                continue
        split = c.get("_exemption_split")
        if split is None:
            toks = set(c["fams"])
            tags = {x for x in toks if x in TAG_NAMES}
            split = c["_exemption_split"] = (frozenset(toks - tags), frozenset(tags))
        efams |= split[0]
        etags |= split[1]
    suspended: set = set()
    for c in suspend:
        env.prescribed = presc.get(c["work"])
        v = _cev(c["ast"], facts, env)
        if v is True:
            suspended |= set(c["suspends"])
            notes.append(f"suspension {c['id']} active: {','.join(c['suspends'])}")
        elif v is None:
            notes.append(f"suspension {c['id']} applies if its condition holds")

    o.presc, o.efams, o.etags, o.suspended = presc, efams, etags, suspended
    o.notes, o.cached, o.bkey, o.na = notes, None, None, len(notes)
    if memo is not None and inner:
        # the votes below depend only on this (the inner space is cached on it)
        o.bkey = (
            inner,
            tuple(combo.get(g) for g in p.vote_outer),
            reading if p.vote_reading else None,
            basis if p.vote_basis and _has_year_ordinals(ctx) else None,
            frozenset(efams),
            frozenset(etags),
            frozenset(suspended),
            tuple(sorted(presc.items())),
        )
        o.cached = memo.get(o.bkey)
        if o.cached is not None:
            return o

    def live(c):
        if not c["key"] or _off(c, efams, etags):
            return False
        if suspended and c["fam"] and c["fam"] <= suspended:
            return False
        if c.get("window") == "fallback" and presc.get(c["work"]) is True:
            return False
        if c.get("applicability") is not None and c["effect"] in ("A", "R"):
            av = _cev(c["applicability"], facts, env)
            if av is not True:
                if av is None:
                    n = f"clause {c['id']} applies if its condition holds"
                    notes.append(n)
                    live_notes.append((c, n))
                return False
        return True

    live_notes: list = []
    o.live_notes = live_notes
    voting, supports = [], []
    for c in votable:
        if not live(c):
            continue
        if c["effect"] == "A" and "time" in c["key"]:
            supports.append(c)
            continue
        voting.append((c, _ev_clause(c, facts, env, presc)))
    override = None
    for c in overriding:
        v = _ev_clause(c, facts, env, presc)
        if v is True:
            override = True
        elif v is None and override is None:
            override = None if not c["personal"] else "unknown"
    o.presc, o.efams, o.etags, o.suspended = presc, efams, etags, suspended
    o.notes, o.override, o.voting, o.supports = notes, override, voting, supports
    return o


def _status(rows, own_keys, override, ov_id):
    """UC status / grade / conditions from factor rows."""
    conditions = []

    def blocked(apply_override):
        out = []
        for r in rows:
            if r["result"] in ("fail", "tie"):
                if apply_override and set(r["key"]) <= PANCHANGA_FAMILIES:
                    continue
                out.append(r)
        return out

    bad = blocked(override is True)
    if bad and override == "unknown" and not blocked(True):
        bad = []
        conditions.append(ov_id)
    fails = [r for r in bad if r["result"] == "fail"]
    ties = [r for r in bad if r["result"] == "tie"]
    for r in rows:
        if r["unknown"] and r["result"] in ("condition", "unanimous", "majority"):
            conditions.append("|".join(i for _, ids in r["unknown"] for i in ids))
    own = [r for r in rows if r["key"] in own_keys and r["result"] != "condition"]
    if fails:
        status, grade = "not_now", None
    elif ties:
        status, grade = "contested", None
    else:
        status = "doable"
        if not own or any(r["result"] == "unlisted" for r in own):
            grade = "C"
        elif all(r["result"] == "unanimous" for r in own):
            grade = "A"
        else:
            grade = "B"
    return status, grade, conditions, fails, ties, own


def _restrict(o: _Outer, assign: dict) -> _Outer:
    """The outer evaluation of one full combination, from the evaluation
    that kept every option of the inner groups: inner groups have no E / W /
    O / primary clauses, so exemptions, suspensions, primary windows and the
    override are the same; only their clauses, votes, supports and notes are
    narrowed to the chosen options."""

    def keep(c):
        v = c.get("variant")
        return not v or v["group"] not in assign or assign[v["group"]] == v["option"]

    r = _Outer()
    r.env, r.presc, r.efams, r.etags = o.env, o.presc, o.efams, o.etags
    r.rows = None
    r.suspended, r.override = o.suspended, o.override
    r.cl = [c for c in _cl(o) if keep(c)]
    r.voting = [(c, v) for c, v in o.voting if keep(c)]
    r.supports = [c for c in o.supports if keep(c)]
    r.notes = o.notes[: o.na] + [n for c, n in o.live_notes if keep(c)]
    return r


def _verdict_one(p: Plan, facts, ctx, cfg, combo, reading, basis, memo=None) -> dict:
    """One combination (the reference ``_verdict_one``)."""
    o = _outer(p, facts, ctx, cfg, combo, reading, basis, frozenset(), memo)
    return _verdict_of(p, facts, o)


def _rows_of(o: _Outer) -> tuple[list, set]:
    """Voting rows and the set of activity-owned factor keys."""
    if o.rows is not None:
        return o.rows
    factors: dict = {}
    for c, v in o.voting:
        factors.setdefault(c["key"], {}).setdefault(c["voter"], []).append((c, v))
    own_keys = {c["key"] for c, _ in o.voting if not c["general"]}
    rows = []
    for key in sorted(factors):
        r = _row(key, sorted(factors[key].items()))
        if r is not None:
            rows.append(r)
    o.rows = (rows, own_keys)
    return o.rows


def _verdict_of(p: Plan, facts, o: _Outer) -> dict:
    rows, own_keys = _rows_of(o)
    overrides = [c for c in _cl(o) if c["effect"] == "O"]
    ov_id = overrides[0]["id"] if overrides else None
    status, grade, conditions, fails, ties, own = _status(
        rows, own_keys, o.override, ov_id
    )
    env, presc = o.env, o.presc
    agree = sum(len(r["allow"]) for r in own)
    dissent = sum(len(r["forbid"]) + len(r["unlisted"]) for r in own)
    # S clauses first, then the time praises (reference order)
    sup = [
        c["id"]
        for c in _cl(o)
        if c["effect"] == "S" and _ev_clause(c, facts, env, presc) is True
    ] + [c["id"] for c in o.supports if _ev_clause(c, facts, env, presc) is True]
    defaults = [
        c["id"]
        for c in _cl(o)
        if c["effect"] == "D"
        and c["key"]
        and c["key"] not in own_keys
        and _ev_clause(c, facts, env, presc) is True
    ]
    return {
        "status": status,
        "grade": grade,
        "agree": agree,
        "dissent": dissent,
        "true": sorted({i for r in rows for _, ids in r["allow"] for i in ids}),
        "supports": sup,
        "default_support": sorted(defaults),
        "vetoes": sorted({i for r in fails for _, ids in r["forbid"] for i in ids}),
        "fail_factors": ["+".join(r["key"]) for r in fails],
        "contested": ["+".join(r["key"]) for r in ties],
        "conditions": conditions,
        "notes": sorted(set(o.notes)),
        "unlisted": ["+".join(r["key"]) for r in own if r["result"] == "unlisted"],
        "exempt": sorted(o.efams | o.etags),
        "suspended": sorted(o.suspended),
    }


# ----------------------------------------------------- combination space
# summary flags of a set of rows, one bit each (OR of row sets = bitwise OR)
_FP, _FN, _TP, _TN, _OWN, _UNL, _NONU, _COND = (1 << i for i in range(8))


def _summary(rows, own_keys):
    fl = 0
    conds = set()
    for r in rows:
        res = r["result"]
        panch = set(r["key"]) <= PANCHANGA_FAMILIES
        if res == "fail":
            fl |= _FP if panch else _FN
        elif res == "tie":
            fl |= _TP if panch else _TN
        if r["key"] in own_keys and res != "condition":
            fl |= _OWN
            if res == "unlisted":
                fl |= _UNL
            if res != "unanimous":
                fl |= _NONU
        if r["unknown"] and res in ("condition", "unanimous", "majority"):
            fl |= _COND
            conds.add("|".join(i for _, ids in r["unknown"] for i in ids))
    return fl, conds


@functools.cache
def key_of(fl: int, override):
    """(status, grade, has conditions), and whether the override condition fires."""
    b0 = bool(fl & (_FP | _FN | _TP | _TN))
    b1 = bool(fl & (_FN | _TN))
    ovc = False
    if override is True:
        fails, ties = fl & _FN, fl & _TN
    elif b0 and override == "unknown" and not b1:
        fails = ties = False
        ovc = True
    else:
        fails, ties = fl & (_FP | _FN), fl & (_TP | _TN)
    if fails:
        st, gr = "not_now", None
    elif ties:
        st, gr = "contested", None
    elif not fl & _OWN or fl & _UNL:
        st, gr = "doable", "C"
    elif not fl & _NONU:
        st, gr = "doable", "A"
    else:
        st, gr = "doable", "B"
    return (st, gr, ovc or bool(fl & _COND)), ovc


def _ors(sets) -> set:
    """Every bitwise OR of one element from each set (closure, small)."""
    acc = {0}
    for s in sets:
        acc = {a | x for a in acc for x in s}
    return acc


class _Space:
    """Outer evaluation + inner clusters for one outer choice."""

    __slots__ = ("override", "ov_id", "fixed", "fixed_conds", "clusters", "notes", "o")


def _space(
    p: Plan, facts, ctx, cfg, combo, reading, basis, inner_opts: dict, memo=None
) -> _Space:
    inner = frozenset(inner_opts)
    o = _outer(p, facts, ctx, cfg, combo, reading, basis, inner, memo)
    if o.cached is not None:
        c_sp, notes_b = o.cached
        sp = _Space()
        sp.override, sp.ov_id = c_sp.override, c_sp.ov_id
        sp.fixed, sp.fixed_conds, sp.clusters = (
            c_sp.fixed,
            c_sp.fixed_conds,
            c_sp.clusters,
        )
        sp.notes = set(o.notes) | notes_b
        sp.o = None
        return sp
    sp = _Space()
    sp.o = o
    overrides = [c for c in p.overriding if o.incl(c)]
    sp.override = o.override
    sp.ov_id = overrides[0]["id"] if overrides else None
    sp.notes = set(o.notes)
    # factor keys -> voters -> [(clause, value)] in clause order
    factors: dict = {}
    key_groups: dict = {}
    for c, v in o.voting:
        factors.setdefault(c["key"], {}).setdefault(c["voter"], []).append((c, v))
        var = c.get("variant")
        if var and var["group"] in inner:
            key_groups.setdefault(c["key"], set()).add(var["group"])
    # union-find of inner groups over shared keys
    parent = {g: g for gs in key_groups.values() for g in gs}

    def find(g):
        while parent[g] != g:
            parent[g] = parent[parent[g]]
            g = parent[g]
        return g

    for gs in key_groups.values():
        gs = sorted(gs)
        for g in gs[1:]:
            ra, rb = find(gs[0]), find(g)
            if ra != rb:
                parent[rb] = ra
    clusters: dict = {}
    for k, gs in key_groups.items():
        r = find(next(iter(gs)))
        cg, ck = clusters.setdefault(r, (set(), set()))
        cg |= gs
        ck.add(k)

    def rows_for(keys, assign):
        rows, own = [], set()
        for key in sorted(keys):
            voters = []
            for work in sorted(factors[key]):
                cs = [
                    (c, v)
                    for c, v in factors[key][work]
                    if not c.get("variant")
                    or c["variant"]["group"] not in inner
                    or assign.get(c["variant"]["group"]) == c["variant"]["option"]
                ]
                if cs:
                    voters.append((work, cs))
                    if any(not c["general"] for c, _ in cs):
                        own.add(key)
            if voters:
                r = _row(key, voters)
                if r is not None:
                    rows.append(r)
        return rows, own

    fixed_keys = [k for k in factors if k not in key_groups]
    rows, own = rows_for(fixed_keys, {})
    sp.fixed, sp.fixed_conds = _summary(rows, own)
    sp.clusters = []
    for r in sorted(clusters):
        gs, ks = clusters[r]
        gs = sorted(gs)
        table = {}
        for vals in itertools.product(*[inner_opts[g] for g in gs]):
            rows, own = rows_for(ks, dict(zip(gs, vals, strict=True)))
            table[vals] = _summary(rows, own)
        sp.clusters.append((tuple(gs), table))
    if o.bkey is not None:
        memo[o.bkey] = (sp, set(o.notes[o.na :]))
    return sp


def _pair_ors(sp_a, sp_b, inner_opts) -> set:
    """Every (flags in ``sp_a``, flags in ``sp_b``) pair over one shared inner
    assignment.  Clusters of the two spaces are merged where they share a
    group; each merged cluster is enumerated over its own groups only."""
    tabs = [(gs, t, 0) for gs, t in sp_a.clusters] + [
        (gs, t, 1) for gs, t in sp_b.clusters
    ]
    parent = list(range(len(tabs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    owner: dict = {}
    for i, (gs, _, _) in enumerate(tabs):
        for g in gs:
            if g in owner:
                ra, rb = find(owner[g]), find(i)
                if ra != rb:
                    parent[rb] = ra
            else:
                owner[g] = i
    merged: dict = {}
    for i in range(len(tabs)):
        merged.setdefault(find(i), []).append(tabs[i])
    acc = {(0, 0)}
    for parts in merged.values():
        gs = sorted({g for p_gs, _, _ in parts for g in p_gs})
        pairs = set()
        for vals in itertools.product(*[inner_opts[g] for g in gs]):
            asg = dict(zip(gs, vals, strict=True))
            fa = fb = 0
            for p_gs, t, side in parts:
                f = t[tuple(asg[g] for g in p_gs)][0]
                if side:
                    fb |= f
                else:
                    fa |= f
            pairs.add((fa, fb))
        acc = {(a | x, b | y) for a, b in acc for x, y in pairs}
    return acc


def _deciding(spaces, outer_names, names, inner_opts) -> list:
    """Dimensions along which two otherwise equal combinations differ in
    (status, grade, has conditions): the reference ``_deciding`` over every
    combination, computed per dimension from the cluster tables."""
    res = []
    by_d = {tuple(d[k] for k in outer_names): sp for d, sp in spaces}
    for name in names:
        hit = False
        if name in outer_names:
            i = outer_names.index(name)
            for dk, sp in by_d.items():
                if hit:
                    break
                for dk2, sp2 in by_d.items():
                    if dk2 <= dk or dk2[:i] + dk2[i + 1 :] != dk[:i] + dk[i + 1 :]:
                        continue
                    if (
                        sp2.clusters is sp.clusters
                        and sp2.fixed == sp.fixed
                        and sp2.override == sp.override
                    ):
                        continue  # the same votes: equal keys everywhere
                    for fa, fb in _pair_ors(sp, sp2, inner_opts):
                        if (
                            key_of(sp.fixed | fa, sp.override)[0]
                            != key_of(sp2.fixed | fb, sp2.override)[0]
                        ):
                            hit = True
                            break
                    if hit:
                        break
        else:
            g = name[8:]
            for _, sp in spaces:
                if hit:
                    break
                for ci, (gs, table) in enumerate(sp.clusters):
                    if g not in gs:
                        continue
                    j = gs.index(g)
                    rest = _ors(
                        {fl for fl, _ in t.values()}
                        for cj, (_, t) in enumerate(sp.clusters)
                        if cj != ci
                    )
                    by_rest: dict = {}
                    for vals, (fl, _) in table.items():
                        by_rest.setdefault(vals[:j] + vals[j + 1 :], set()).add(fl)
                    for fls in by_rest.values():
                        if len(fls) < 2:
                            continue
                        for r in rest:
                            if (
                                len(
                                    {
                                        key_of(sp.fixed | f | r, sp.override)[0]
                                        for f in fls
                                    }
                                )
                                > 1
                            ):
                                hit = True
                                break
                        if hit:
                            break
                    break
        if hit:
            res.append(name)
    return res


def unified_verdict(act: str, rite: str, facts: dict, ctx=None, cfg=None) -> dict:
    """One combined verdict for an activity / rite at one instant."""
    ctx = ctx or {}
    cfg = cfg or DEFAULT_CFG
    p = plan(
        act,
        rite,
        bool(cfg["include_extended_list_texts"]),
        cfg.get("include_supplement", True),
    )
    dims = dimensions(p, ctx, cfg)
    names = [k for k, _ in dims]
    n = 1
    for _, o in dims:
        n *= len(o)
    if n > MAX_COMBINATIONS:
        return {
            "status": "variant_unenumerated",
            "grade": None,
            "combinations": n,
            "dimensions": names,
        }
    d0 = {k: o[0] for k, o in dims}
    combo0 = {k[8:]: v for k, v in d0.items() if k.startswith("variant:")}
    if n == 1:
        v0 = _verdict_one(
            p, facts, ctx, cfg, combo0, d0.get("reading"), d0.get("year_basis")
        )
        return dict(v0, rite=rite, combinations=n, dimensions=names)
    memo: dict = {}
    outer_dims = [
        (k, o) for k, o in dims if not k.startswith("variant:") or k[8:] in p.outer
    ]
    inner_opts = {
        k[8:]: o for k, o in dims if k.startswith("variant:") and k[8:] not in p.outer
    }
    spaces = []
    # without any year-ordinal fact the year basis changes nothing (every
    # ``yr`` node is unknown either way): one space serves both bases
    basis_matters = _has_year_ordinals(ctx)
    seen: dict = {}
    for vals in itertools.product(*[o for _, o in outer_dims]):
        d = dict(zip([k for k, _ in outer_dims], vals, strict=True))
        combo = {k[8:]: v for k, v in d.items() if k.startswith("variant:")}
        sk = tuple((k, v) for k, v in d.items() if basis_matters or k != "year_basis")
        if sk in seen:
            spaces.append((d, seen[sk]))
            continue
        sp = seen[sk] = _space(
            p,
            facts,
            ctx,
            cfg,
            combo,
            d.get("reading"),
            d.get("year_basis"),
            inner_opts,
            memo,
        )
        spaces.append((d, sp))
    # the first combination (every dimension's first option) is the first
    # outer choice narrowed to the inner groups' first options
    o0 = spaces[0][1].o
    v0 = _verdict_of(p, facts, _restrict(o0, {g: o[0] for g, o in inner_opts.items()}))
    base = dict(v0, rite=rite, combinations=n, dimensions=names)
    keyset, conds, notes = set(), set(), set()
    for _, sp in spaces:
        notes |= sp.notes
        conds |= sp.fixed_conds
        for _, table in sp.clusters:
            for _, cc in table.values():
                conds |= cc
        distinct = [
            sorted({fl for fl, _ in table.values()}) for _, table in sp.clusters
        ]
        for x in _ors(distinct):
            k, ovc = key_of(sp.fixed | x, sp.override)
            keyset.add(k)
            if ovc:
                conds.add(sp.ov_id)
    if len(keyset) == 1:
        base["conditions"] = sorted(conds)
        base["notes"] = sorted(notes)
        return base
    # the combinations disagree: statuses and deciding dimensions
    outer_names = [k for k, _ in outer_dims]
    return dict(
        base,
        status="variant",
        grade=None,
        variant_statuses=sorted({k[0] for k in keyset}),
        deciding_dimensions=_deciding(spaces, outer_names, names, inner_opts),
    )


def unified_verdict_explained(act, rite, facts, ctx=None, cfg=None):
    """``unified_verdict`` plus the voting rows of a unique combination.

    Rows are empty when the combination space is unenumerated or when
    variants still disagree. The panditji path pins every group, so a
    typical call has rows. The verdict of a unique combination matches
    ``unified_verdict``.
    """
    ctx = ctx or {}
    cfg = cfg or DEFAULT_CFG
    p = plan(
        act,
        rite,
        bool(cfg["include_extended_list_texts"]),
        cfg.get("include_supplement", True),
    )
    dims = dimensions(p, ctx, cfg)
    names = [k for k, _ in dims]
    n = 1
    for _, opts in dims:
        n *= len(opts)
    if n > MAX_COMBINATIONS:
        return {
            "status": "variant_unenumerated",
            "grade": None,
            "combinations": n,
            "dimensions": names,
        }, []
    if n != 1:
        return unified_verdict(act, rite, facts, ctx, cfg), []
    d0 = {k: o[0] for k, o in dims}
    combo0 = {k[8:]: val for k, val in d0.items() if k.startswith("variant:")}
    o = _outer(
        p,
        facts,
        ctx,
        cfg,
        combo0,
        d0.get("reading"),
        d0.get("year_basis"),
        frozenset(),
        {},
    )
    v = _verdict_of(p, facts, o)
    rows, _ = _rows_of(o)
    return dict(v, rite=rite, combinations=n, dimensions=names), rows


def unified_activity(act: str, facts: dict, ctx=None, cfg=None) -> dict:
    return {r: unified_verdict(act, r, facts, ctx, cfg) for r in rites(act)}
