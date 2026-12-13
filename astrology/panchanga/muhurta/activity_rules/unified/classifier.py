"""Unified per-activity classifier: one merged gate pipeline per activity.

Every clause of the activity (explicit and implicit records, hand
formalizations and spec models) plus the general muhurta rules is grouped by
the *factor* it reads (nakshatra, tithi, weekday, lagna, ...; a clause that
reads several factors forms its own compound factor).  At one instant each
*work* (text) that speaks on a factor casts one vote:

* forbid - one of its prohibitions on the factor is true, or it gives a list
  for the factor and the current value is not in it;
* allow  - the current value is in its list, or it only prohibits other
  values;
* unknown - its clause needs a fact about the person that was not supplied.

Gate order (Chandra-Darshana style, first failure decides):

1. exemptions (E): clauses of exempted families are switched off;
2. override (O, Narada: Abhijit when not going south) cancels failures of
   pure panchanga factors;
3. per factor: no forbid -> unanimous; allow > forbid -> majority;
   allow == forbid -> texts disagree; allow < forbid -> not now;
4. grade: A every factor unanimous, B every factor has a majority,
   C only the general muhurta rules speak for this activity.

Facts about the person (pregnancy month, day from birth, direction ...) are
evaluated when supplied; otherwise the factor is reported as a condition of
the window instead of blocking it.  Three-valued logic: True/False/None.
"""

from __future__ import annotations

import functools
import json
from pathlib import Path

from .exact import lt_part, lt_sum

DATA = Path(__file__).resolve().parent / "data" / "unified_classifier.json"
UC = json.loads(DATA.read_text(encoding="utf-8"))
ACTIVITIES = sorted(UC["activities"])
PERSONAL_FAMILIES = frozenset(
    {"pregnancy", "birth_day", "journey_day", "direction", "condition"}
)
PANCHANGA_FAMILIES = frozenset({"nakshatra", "tithi", "vara", "yoga", "karana"})
# Factors a text may restrict through different but overlapping vocabularies
# vote together: the time of year (month, ayana, season, Sun sign, Jupiter
# sign, adhika month, Vishnu's sleep), the lunar day (paksha and tithi) and
# the rising sign (lagna and its navamsha).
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
DAY_COUNT_FIELDS = frozenset({"bday", "tdep", "tret"})
PERSONAL_FIELDS = frozenset({"pm", "first", "bday", "bel", "tdep", "tret", "dir"})


# ----------------------------------------------------------- evaluation
def ev(ast, facts, ctx):
    t = ast[0]
    if t == "and":
        res = True
        for a in ast[1]:
            v = ev(a, facts, ctx)
            if v is False:
                return False
            if v is None:
                res = None
        return res
    if t == "or":
        res = False
        for a in ast[1]:
            v = ev(a, facts, ctx)
            if v is True:
                return True
            if v is None:
                res = None
        return res
    if t == "not":
        v = ev(ast[1], facts, ctx)
        return None if v is None else not v
    if t == "in":
        f = ast[1]
        v = (ctx if f in PERSONAL_FIELDS else facts).get(f)
        if v is None:
            return None
        return v in ast[2]
    if t == "flag":
        if ast[1] == "first":
            return ctx.get("first")
        return facts[ast[1]]
    if t == "yghat":
        if facts["yoga"] != ast[1]:
            return False
        return lt_sum(facts["s"], facts["yoga_start"], ast[2], 60)
    if t == "yfrac":
        if facts["yoga"] != ast[1]:
            return False
        return lt_part(
            facts["s"], facts["yoga_start"], facts["yoga_end"], ast[2], ast[3]
        )
    if t == "true":
        return True
    if t == "false":
        return False
    return None  # cond, undef


def _uses(ast, fields: frozenset) -> bool:
    t = ast[0]
    if t in ("and", "or"):
        return any(_uses(a, fields) for a in ast[1])
    if t == "not":
        return _uses(ast[1], fields)
    if t in ("in", "flag"):
        return ast[1] in fields
    return False


class Plan:
    """The clause plan of one activity and rite."""

    def __init__(self, act: str, rite: str):
        a = UC["activities"][act]
        self.act, self.rite = act, rite
        own = [c for c in a["clauses"] if c["rites"] is None or rite in c["rites"]]
        exempt: set[str] = set()
        for c in own:
            if c["effect"] == "E":
                exempt |= (
                    {"masa", "adhika"} if c["ast"] == ["flag", "masa"] else {"adhika"}
                )
        self.exempt = frozenset(exempt)
        allc = [dict(c, general=False) for c in own] + [
            dict(c, general=True) for c in UC["general"]
        ]
        for c in allc:
            fam = set(c["families"]) - {"undefined"}
            c["personal"] = bool(fam & PERSONAL_FAMILIES)
            c["key"] = tuple(sorted({FACTOR_OF_FAMILY.get(x, x) for x in fam}))
            c["fam"] = frozenset(fam)
            c["voter"] = c["work"] + (" (general rule)" if c["general"] else "")
        self.clauses = {c["id"]: c for c in allc}

        def live(c):
            return c["key"] and not c["fam"] <= self.exempt

        self.overrides = [c for c in allc if c["effect"] == "O"]
        self.supports = [c for c in allc if c["effect"] == "S"]
        voting = []
        for c in allc:
            if c["effect"] not in ("A", "R", "F") or not live(c):
                continue
            # A praise of a moment of the day (Abhijit, forenoon, night ...) is a
            # recommendation, not a list over the factor: it counts as support.
            if c["effect"] == "A" and "time" in c["key"]:
                self.supports.append(c)
                continue
            voting.append(c)
        factors: dict[tuple, dict[str, list]] = {}
        for c in voting:
            factors.setdefault(c["key"], {}).setdefault(c["voter"], []).append(c)
        self.factors = sorted((k, sorted(v.items())) for k, v in factors.items())
        self.own_factor_keys = {c["key"] for c in voting if not c["general"]}
        self.day_count = any(_uses(c["ast"], DAY_COUNT_FIELDS) for c in allc)


@functools.cache
def plan(act: str, rite: str) -> Plan:
    return Plan(act, rite)


def rites(act: str) -> list[str]:
    return list(UC["activities"][act]["rites"])


def _vote(cs, facts, ctx):
    """One work's vote on one factor.

    ``forbid``: a prohibition is true or the value misses a list the text
    states as the only one (R); ``allow``: the value is in one of its lists,
    or the text only prohibits other values; ``unlisted``: the text praises
    other values (A) without forbidding this one; ``unknown``: a fact about
    the person is missing.
    """
    pos = [c for c in cs if c["effect"] != "F"]
    neg = [c for c in cs if c["effect"] == "F"]
    neg_true, neg_unknown = [], []
    for c in neg:
        v = ev(c["ast"], facts, ctx)
        if v is True:
            neg_true.append(c["id"])
        elif v is None and c["personal"]:
            neg_unknown.append(c["id"])
    if neg_true:
        return "forbid", neg_true
    if pos:
        pt, pu, rmiss, amiss = [], [], [], []
        for c in pos:
            v = ev(c["ast"], facts, ctx)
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


def verdict(p: Plan, facts: dict, ctx: dict) -> dict:
    """Evaluate one activity plan at one sky segment."""
    rows = []
    for key, voters in p.factors:
        allow, forbid, unknown, unlisted = [], [], [], []
        for work, cs in voters:
            kind, ids = _vote(cs, facts, ctx)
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
        elif f == 0:
            result = "majority"
        elif a > f:
            result = "majority"
        elif a == f:
            result = "tie"
        else:
            result = "fail"
        if result is None:
            continue
        rows.append(
            {
                "key": key,
                "result": result,
                "allow": allow,
                "forbid": forbid,
                "unknown": unknown,
                "unlisted": unlisted,
            }
        )
    override = None
    for c in p.overrides:
        v = ev(c["ast"], facts, ctx)
        if v is True:
            override = True
        elif v is None and override is None:
            override = None if not c["personal"] else "unknown"
    conditions: list[str] = []

    def blocked(rows_, apply_override):
        out = []
        for r in rows_:
            if r["result"] in ("fail", "tie"):
                if apply_override and set(r["key"]) <= PANCHANGA_FAMILIES:
                    continue
                out.append(r)
        return out

    bad = blocked(rows, override is True)
    if bad and override == "unknown" and not blocked(rows, True):
        bad = []
        conditions.append(p.overrides[0]["id"])
    fails = [r for r in bad if r["result"] == "fail"]
    ties = [r for r in bad if r["result"] == "tie"]
    for r in rows:
        if r["unknown"] and r["result"] in ("condition", "unanimous", "majority"):
            conditions.append("|".join(i for _, ids in r["unknown"] for i in ids))
    own = [
        r for r in rows if r["key"] in p.own_factor_keys and r["result"] != "condition"
    ]
    agree = sum(len(r["allow"]) for r in own)
    dissent = sum(len(r["forbid"]) + len(r["unlisted"]) for r in own)
    supports = [c["id"] for c in p.supports if ev(c["ast"], facts, ctx) is True]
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
    return {
        "status": status,
        "grade": grade,
        "agree": agree,
        "dissent": dissent,
        "true": sorted({i for r in rows for _, ids in r["allow"] for i in ids}),
        "supports": supports,
        "vetoes": sorted({i for r in fails for _, ids in r["forbid"] for i in ids}),
        "fail_factors": ["+".join(r["key"]) for r in fails],
        "contested": ["+".join(r["key"]) for r in ties],
        "dissent_ids": sorted(
            {
                i
                for r in rows
                if r["result"] in ("majority", "tie")
                for _, ids in r["forbid"]
                for i in ids
            }
        ),
        "conditions": conditions,
        "unlisted": ["+".join(r["key"]) for r in own if r["result"] == "unlisted"],
    }
