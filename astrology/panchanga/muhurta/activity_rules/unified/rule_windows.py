"""Exact time windows from the supplement unified classifier (``rule_classifier``).

Per activity and rite the range is cut only at the transitions the rite's
clauses can see (``rule_plan_kinds``: the elements, sky flags, ghatika and
fraction cut points its clauses read), so the classifier runs once per
segment boundary instead of once per instant; inside a segment every fact
it reads is constant.  Verdicts are memoised on exactly those facts.
Neighbouring segments with the same outcome are merged into ``[start,
end)`` windows (Julian days, UT).

Caller facts (``ctx``) follow the supplement evaluation spec: flat keys such as
``performer.varna`` or ``paksha_days`` plus ``events`` (civil dates of
birth, marriage, upanayana, departure, return ...); ``personal_to_ctx``
maps the older UC personal dict onto it.
"""

from __future__ import annotations

import datetime
from fractions import Fraction

from . import rule_classifier as rc
from .sky import Sky
from .windows import KINDS_OF_FIELD, NAK, SIGNS, _idx, facts_at, fmt_local

RULE_STATUS_RANK = {
    "doable": 0,
    "variant": 1,
    "contested": 2,
    "not_now": 3,
    "variant_unenumerated": 4,
}
GRADE_RANK = {"A": 0, "B": 1, "C": 2, None: 3}
RULE_KINDS = dict(KINDS_OF_FIELD)
RULE_KINDS.update(
    {
        "sunn": {"sun_nak"},
        "moon": {"pada"},
        "jupnav": {"jup_pada"},
        "jupnavidx": {"jup_pada"},
        "jupq": {"jup_pada"},
        "civil": {"sun_events"},
    }
)
_EXACT_FACT_KEYS = (
    "s",
    "yoga_start",
    "yoga_end",
    "tithi_start",
    "day_start",
    "day_end",
    "next_day_start",
    "nak_start",
    "nak_end",
)
FRAC_NODES = ("dfrac", "dpart", "nfrac")


def rule_facts(sky: Sky, s: float, masa_system: str) -> dict:
    """UC facts plus the supplement sky fields (note 48)."""
    f = facts_at(sky, s, masa_system)
    f["sunn"] = NAK[Sky.at(sky.sun_nak, s)]
    f["moon"] = SIGNS[Sky.at(sky.pada, s) // 9]
    jp = Sky.at(sky.jup_pada, s)
    f["jupnav"] = SIGNS[jp % 12]
    f["jupnavidx"] = f"{SIGNS[jp // 9]}:{jp % 9 + 1}"
    f["jupq"] = f"{NAK[jp // 4]}:{jp % 4 + 1}"
    f["tithi_start"] = sky.tithi[_idx(sky.tithi, s)][0]
    f["civil"] = tuple(f["civil"])
    # RULES: the sunrise-day and the nakshatra span holding s
    f["day_start"], f["day_end"], f["next_day_start"] = sky.day_of(s)[:3]
    ns, ne = sky.nak_span(s)
    if ns is not None:
        f["nak_start"], f["nak_end"] = ns, ne
    return f


class PlanScan:
    """What one plan reads from the sky: fields, exact atoms, cut kinds."""

    def __init__(self, p: rc.Plan):
        fields: set[str] = set()
        atoms: set[tuple] = set()
        yg: set[int] = set()
        yfr: set[tuple[int, int]] = set()
        tg: set[int] = set()
        frac: set[tuple] = set()

        def walk(a):
            if a is None:
                return
            if isinstance(a, str):
                a = [a]
            t = a[0]
            if t in ("and", "or"):
                for x in a[1]:
                    walk(x)
            elif t == "not":
                walk(a[1])
            elif t == "switch":
                walk(a[2])
                walk(a[3])
            elif t in ("in", "cmp", "par", "flag"):
                fields.add(a[1])
                if a[1] in rc.DERIVED_JANMA:
                    fields.add(rc.DERIVED_JANMA[a[1]])
            elif t == "dc":
                fields.add("civil")
            elif t == "janma":
                if a[1] != "day":
                    fields.add(rc.JANMA_PAIRS[a[1]][1])
            elif t == "sunoff":
                fields.update(("nak", "sunn"))
            elif t == "yghat":
                fields.add("yoga")
                yg.add(a[2])
                atoms.add(("yghat", a[1], a[2]))
            elif t == "yfrac":
                fields.add("yoga")
                yfr.add((a[2], a[3]))
                atoms.add(("yfrac", a[1], a[2], a[3]))
            elif t == "tghat":
                tg.add(a[1])
                atoms.add(("tghat", a[1]))
            elif t in FRAC_NODES:
                atoms.add(tuple(a))
                if t == "nfrac":
                    fields.add("nak")
                    frac.add(("nfrac", NAK.index(a[1]), a[2], a[3]))
                else:
                    frac.add(tuple(a))
            elif t == "moonhouse":
                fields.update(("moon", "lagna"))
            elif t == "joff":
                fields.add("moon" if a[1] == "rashi" else "nak")

        for c in p.allc:
            for x in rc.asts(c):
                walk(x)
        if fields & set(rc.EVENT_OF_UC):
            fields.add("civil")
        kinds: set[str] = {"karana", "yoga"}
        for f in fields:
            kinds |= RULE_KINDS.get(f, set())
        if yg or yfr:
            kinds.add("yoga_parts")
        if tg:
            kinds.add("tithi_parts")
        self.kinds = kinds
        self.yghat = tuple(sorted(yg))
        self.yfrac = tuple(sorted(yfr))
        self.tghat = tuple(sorted(tg))
        self.frac = tuple(sorted(frac, key=repr))
        if frac:
            kinds.add("sun_events")
        self.fields = tuple(sorted(f for f in fields if f not in _EXACT_FACT_KEYS))
        self.atoms = [list(a) for a in sorted(atoms)]

    def memo_key(self, f: dict) -> tuple:
        env = rc.Env({}, None, None, {})
        return tuple(f.get(x) for x in self.fields) + tuple(
            rc.ev(a, f, env) for a in self.atoms
        )


def personal_to_ctx(personal: dict | None) -> dict:
    """The UC personal dict (birth_date, pregnancy_month ...) as supplement ctx."""
    personal = dict(personal or {})
    ctx: dict = {}
    events = dict(personal.pop("events", None) or {})
    for k, e in (
        ("birth_date", "birth"),
        ("departure_date", "departure"),
        ("return_date", "return"),
    ):
        v = personal.pop(k, None)
        if v:
            events[e] = tuple(v)
    if personal.get("pregnancy_month") is not None:
        ctx["pm"] = int(personal.pop("pregnancy_month"))
    else:
        personal.pop("pregnancy_month", None)
    if personal.get("pregnancy_first") is not None:
        ctx["first"] = bool(personal.pop("pregnancy_first"))
    else:
        personal.pop("pregnancy_first", None)
    if personal.get("direction"):
        ctx["dir"] = personal.pop("direction")
    else:
        personal.pop("direction", None)
    ctx.update({k: v for k, v in personal.items() if v is not None})
    if events:
        ctx["events"] = {k: tuple(v) for k, v in events.items()}
    return ctx


def _key(v):
    return (
        v["status"],
        v["grade"],
        tuple(v.get("conditions") or ()),
        tuple(v.get("variant_statuses") or ()),
        tuple(v.get("deciding_dimensions") or ()),
    )


def _ratio_lt(a, b):
    return a[0] * (b[0] + b[1]) < b[0] * (a[0] + a[1])


class RuleScanner:
    def __init__(self, sky: Sky, masa_system: str = "amanta", ctx=None, cfg=None):
        self.sky = sky
        self.masa_system = masa_system
        self.ctx = ctx or {}
        self.cfg = cfg or rc.DEFAULT_CFG
        self._facts: dict[float, dict] = {}
        self._scans: dict = {}
        self.evaluations = 0

    def facts(self, s: float) -> dict:
        f = self._facts.get(s)
        if f is None:
            f = rule_facts(self.sky, s, self.masa_system)
            self._facts[s] = f
        return f

    def plan(self, act, rite) -> rc.Plan:
        return rc.plan(
            act,
            rite,
            bool(self.cfg["include_extended_list_texts"]),
            self.cfg.get("include_supplement", True),
        )

    def scan_of(self, p: rc.Plan) -> PlanScan:
        ps = self._scans.get(id(p))
        if ps is None:
            ps = getattr(p, "_scan", None)
            if ps is None:
                ps = PlanScan(p)
                p._scan = ps
            self._scans[id(p)] = ps
        return ps

    def cuts(self, ps: PlanScan) -> list[float]:
        cache = getattr(self.sky, "_cuts_cache", None)
        if cache is None:
            cache = {}
            self.sky._cuts_cache = cache
        key = (frozenset(ps.kinds), ps.yghat, ps.yfrac, ps.tghat, ps.frac)
        hit = cache.get(key)
        if hit is None:
            hit = (
                [self.sky.start_jd]
                + self.sky.boundaries(ps.kinds, ps.yghat, ps.yfrac, ps.tghat, ps.frac)
                + [self.sky.end_jd]
            )
            cache[key] = hit
        return list(hit)

    def windows(self, act: str, rite: str) -> list[dict]:
        p = self.plan(act, rite)
        ps = self.scan_of(p)
        cuts = self.cuts(ps)
        memo: dict = {}
        out: list[dict] = []
        for i in range(len(cuts) - 1):
            a, b = cuts[i], cuts[i + 1]
            f = self.facts(a)
            mk = ps.memo_key(f)
            v = memo.get(mk)
            if v is None:
                v = rc.unified_verdict(act, rite, f, self.ctx, self.cfg)
                self.evaluations += 1
                memo[mk] = v
            k = _key(v)
            sc = (v.get("agree", 0), v.get("dissent", 0))
            if out and out[-1]["_key"] == k and out[-1]["end"] == a:
                w = out[-1]
                w["end"] = b
                w["true"] = sorted(set(w["true"]) | set(v.get("true", [])))
                if _ratio_lt(sc, w["_score"]):
                    w["_score"] = sc
                for x in v.get("vetoes", []):
                    if x not in w["vetoes"]:
                        w["vetoes"].append(x)
                for x in v.get("contested", []):
                    if x not in w["contested"]:
                        w["contested"].append(x)
                continue
            out.append(
                {
                    "start": a,
                    "end": b,
                    "status": v["status"],
                    "grade": v["grade"],
                    "conditions": list(v.get("conditions", [])),
                    "notes": list(v.get("notes", [])),
                    "variant_statuses": list(v.get("variant_statuses") or []),
                    "deciding_dimensions": list(v.get("deciding_dimensions") or []),
                    "true": list(v.get("true", [])),
                    "vetoes": list(v.get("vetoes", [])),
                    "contested": list(v.get("contested", [])),
                    "fail_factors": list(v.get("fail_factors", [])),
                    "supports": list(v.get("supports", [])),
                    "default_support": list(v.get("default_support", [])),
                    "exempt": list(v.get("exempt", [])),
                    "suspended": list(v.get("suspended", [])),
                    "rite": rite,
                    "_key": k,
                    "_score": sc,
                }
            )
        for w in out:
            w["support"] = list(w.pop("_score"))
            del w["_key"]
        return out

    def activity(self, act: str) -> dict:
        res = []
        for rite in rc.rites(act):
            res.extend(self.windows(act, rite))
        res.sort(
            key=lambda w: (
                w["start"],
                RULE_STATUS_RANK[w["status"]],
                GRADE_RANK[w["grade"]],
                w["rite"],
            )
        )
        return {"activity": act, "windows": res}

    def at(self, act: str, jd: float) -> dict:
        """Best verdict over rites for the instant ``jd``."""
        best = None
        for rite in rc.rites(act):
            p = self.plan(act, rite)
            cuts = self.cuts(self.scan_of(p))[:-1]
            lo, hi = 0, len(cuts)
            while lo < hi:
                mid = (lo + hi) // 2
                if cuts[mid] <= jd:
                    lo = mid + 1
                else:
                    hi = mid
            f = self.facts(cuts[lo - 1])
            v = dict(rc.unified_verdict(act, rite, f, self.ctx, self.cfg), rite=rite)
            if best is None or _rank(v) < _rank(best):
                best = v
        return best


def _rank(v):
    return (
        RULE_STATUS_RANK[v["status"]],
        GRADE_RANK[v["grade"]],
        len(v.get("conditions") or ()),
        -len(v.get("true") or ()),
    )


def best_upcoming(windows: list[dict], limit: int = 5) -> list[dict]:
    """Doable windows: unconditional first, then grade, exact support share,
    length and start."""
    ok = [w for w in windows if w["status"] == "doable"]

    def score(w):
        t, f = w["support"]
        share = Fraction(t, t + f) if t + f else Fraction(0)
        return (
            len(w["conditions"]) > 0,
            GRADE_RANK[w["grade"]],
            -share,
            -(w["end"] - w["start"]),
            w["start"],
        )

    return sorted(ok, key=score)[:limit]


def scan(
    place: dict,
    start_date: datetime.date,
    days: int,
    masa_system="amanta",
    ctx=None,
    cfg=None,
    activities=None,
) -> dict:
    sky = Sky(place, start_date, days)
    sc = RuleScanner(sky, masa_system, ctx, cfg)
    acts = activities or rc.ACTIVITIES
    return {"sky": sky, "scanner": sc, "activities": {a: sc.activity(a) for a in acts}}


__all__ = [
    "RuleScanner",
    "best_upcoming",
    "rule_facts",
    "fmt_local",
    "personal_to_ctx",
    "scan",
]
