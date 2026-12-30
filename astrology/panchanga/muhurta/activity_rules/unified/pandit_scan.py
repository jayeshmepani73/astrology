"""Panditji 12-month search: verdict, next three windows, and Why.

Uses the supplement window scanner with [panditji_cfg] (one pinned combination),
overlays AUTO sky facts per instant, and the popular almanac layer. Times
are Julian days (UT); display strings are in the place timezone (IST for
Asia/Kolkata / Asia/Calcutta).
"""

from __future__ import annotations

import calendar
import copy
import datetime
import functools
import time
from zoneinfo import ZoneInfo

from astrology.panchanga.muhurta.activity_rules.unified import rule_classifier as rc
from astrology.panchanga.muhurta.activity_rules.unified.almanac import (
    almanac_for_day,
    clip_text_window,
)
from astrology.panchanga.muhurta.activity_rules.unified.auto_sky import sky_auto_facts
from astrology.panchanga.muhurta.activity_rules.unified.panditji import (
    _clause_index,
    build_ctx,
    ctx_from_people,
    panditji_cfg,
    questions_for,
)
from astrology.panchanga.muhurta.activity_rules.unified.rule_windows import (
    GRADE_RANK,
    RULE_STATUS_RANK,
    RuleScanner,
    fmt_local,
    rule_facts,
)
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky
from astrology.panchanga.muhurta.activity_rules.unified.vivah_cancellations import (
    apply_vivah_cancellations,
    cancellation_cuts,
    cancellation_options,
    cancellations_enabled,
)

SCAN_MONTHS = 12
NEXT_WINDOWS = 3
CHUNK_DAYS = 40
_MIN = 1.0 / 1440.0

_DIM_LABEL = {
    "tithi": "tithi",
    "tord": "tithi",
    "tnum": "tithi",
    "nakshatra": "nakshatra",
    "nak": "nakshatra",
    "yoga": "yoga",
    "karana": "karana",
    "vara": "weekday",
    "lagna": "lagna",
    "masa": "month",
    "season": "season",
    "saura": "solar month",
    "sun": "solar month",
    "sun_sign": "sun sign",
    "sun_nak": "solar nakshatra",
    "adhika": "adhika month",
    "jupiter": "Jupiter",
    "jup": "Jupiter",
    "guru_shuddhi": "Jupiter purity",
    "venus": "Venus",
    "shukra": "Venus",
    "pratishukra": "Venus",
    "planet_state": "planet state",
    "panchak": "panchak",
    "bhadra": "bhadra",
    "time": "time of day",
    "age": "age",
    "event_day": "day of the event",
    "kshaya_paksha": "kshaya paksha",
    "condition": "condition",
    "choghadiya": "choghadiya",
    "rahu_kaal": "rahu kaal",
    "yamaganda": "yamaganda",
    "gulika": "gulika",
    "dur_muhurta": "dur muhurta",
    "varjyam": "varjyam",
    "abhijit": "abhijit",
}


def _dim_label(name: str) -> str:
    if not name:
        return "condition"
    if "+" in name:
        return " and ".join(_dim_label(p) for p in name.split("+"))
    return _DIM_LABEL.get(name, name.replace("_", " "))


# Personal / standing families: a disagreement here must not veto every date.
# Some families marked personal in the schema still change with the sky
# (planet state, kshaya paksha); those stay contested so window bounds
# stay exact.
_TIME_VARYING_PERSONAL = frozenset({"planet_state", "kshaya_paksha"})
_PERSONAL = frozenset(rc.U.get("personal_families") or ()) - _TIME_VARYING_PERSONAL
# work_rank >= 4 is a later digest; Arsha-first does not let it veto alone.
_LATE_RANK = 4
_MONTH_ABBR = (
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)
_PRIVATE_KEYS = ("_facts", "_ctx", "_rows", "_cautions")


def short_ist(iso: str) -> str:
    """2026-12-04T12:41:21.855350+05:30 → '4 Dec 2026, 12:41'."""
    if not iso:
        return ""
    # keep only the civil date and hour:minute
    core = iso.replace("T", " ").split("+")[0].split("Z")[0]
    try:
        date, time = core.split(" ")
        y, mo, d = date.split("-")
        hh, mm = time.split(":")[:2]
        return f"{int(d)} {_MONTH_ABBR[int(mo) - 1]} {y}, {hh}:{mm}"
    except (ValueError, IndexError):
        return iso


def _next_time_phrase(windows: list | None) -> str:
    if not windows:
        return ""
    w = windows[0]
    a = short_ist(str(w.get("start_ist") or ""))
    b = short_ist(str(w.get("end_ist") or ""))
    if a and b:
        # same calendar day: "4 Dec 2026, 12:41 to 13:02"
        if a.rsplit(",", 1)[0] == b.rsplit(",", 1)[0] and "," in b:
            return f"{a} to {b.rsplit(', ', 1)[-1]}"
        return f"{a} to {b}"
    return a


def _plain_age(ctx: dict | None) -> str:
    ctx = ctx or {}
    bits = []
    girl = ctx.get("girl.year_ordinal_from_birth")
    groom = ctx.get("groom.year_ordinal_from_birth")
    sub = ctx.get("subject.year_ordinal_from_birth")

    def ye(n, who):
        kind = "an odd year" if int(n) % 2 else "an even year"
        return f"{kind} of the {who}"

    if girl is not None:
        bits.append(ye(girl, "bride"))
    if groom is not None:
        bits.append(ye(groom, "groom"))
    if not bits and sub is not None:
        bits.append(ye(sub, "person"))
    return " and ".join(bits)


def _plain_time_of_day(facts: dict) -> str:
    if facts.get("abhijit"):
        return "Abhijit"
    if facts.get("forenoon"):
        return "morning"
    if facts.get("afternoon"):
        return "afternoon"
    if facts.get("night"):
        return "night"
    if facts.get("day"):
        return "daytime"
    return "this time of day"


def _plain_present(factor: str, facts: dict | None, ctx: dict | None) -> str:
    """The current facts of a factor, in plain words. No snake_case keys."""
    facts = facts or {}
    ctx = ctx or {}
    bits = []
    # Weekday before time of day so we say "Friday morning", not "morning Friday".
    parts = sorted(
        factor.split("+"),
        key=lambda p: 0 if p in {"vara", "weekday"} else (1 if p == "time" else 2),
    )
    for p in parts:
        if p in {"vara", "weekday"}:
            v = facts.get("vara")
            if v:
                bits.append(str(v))
        elif p == "time":
            bits.append(_plain_time_of_day(facts))
        elif p == "age":
            a = _plain_age(ctx)
            if a:
                bits.append(a)
        elif p in {"jupiter", "jup"}:
            if facts.get("jup"):
                bits.append(f"Jupiter in {facts['jup']}")
        elif p == "season":
            if facts.get("ritu"):
                bits.append(f"the {facts['ritu']} season")
        elif p in {"masa", "month"}:
            if facts.get("masa"):
                bits.append(f"the month of {facts['masa']}")
        elif p in {"sun", "sun_sign", "saura"}:
            if facts.get("sun"):
                bits.append(f"the Sun in {facts['sun']}")
        elif p == "adhika":
            bits.append("an adhika month" if facts.get("adhika") else "this month")
        elif p in {"nakshatra", "nak"}:
            if facts.get("nak"):
                bits.append(f"nakshatra {facts['nak']}")
        elif p in {"tithi", "tnum", "tord"}:
            if facts.get("tnum") is not None:
                bits.append(f"tithi {facts['tnum']}")
        elif p == "karana":
            if facts.get("karana"):
                bits.append(f"karana {facts['karana']}")
        elif p == "lagna":
            if facts.get("lagna"):
                bits.append(f"lagna {facts['lagna']}")
        elif p == "yoga":
            if facts.get("yoga"):
                bits.append(f"yoga {facts['yoga']}")
    return " ".join(bits)


def _best_rank(works) -> int:
    from .panditji import work_rank

    ranks = [work_rank(w) for w in works if w]
    return min(ranks) if ranks else 99


def _row_key(r: dict) -> str:
    key = r.get("key")
    if isinstance(key, (list, tuple)):
        return "+".join(str(x) for x in key)
    return str(key or "")


def _is_personal_factor(fac: str) -> bool:
    return all(p in _PERSONAL for p in fac.split("+") if p)


@functools.cache
def _allow_works_on_factor(act: str, rite: str, factor: str, ext: bool, supp: bool):
    """Works that give an allow/prescribe rule on this factor (even if not live)."""
    p = rc.plan(act, rite, ext, supp)
    parts = set(factor.split("+"))
    works = set()
    for c in getattr(p, "votable", ()) or ():
        key = set(c.get("key") or ())
        if not (key & parts):
            continue
        if c.get("effect") in {"A", "R", "S", "D"}:
            works.add(c.get("voter") or c.get("work") or "")
    return frozenset(w for w in works if w)


def resolve_panditji_verdict(
    v: dict,
    rows: list | None,
    *,
    act: str = "",
    rite: str = "",
    cfg: dict | None = None,
) -> dict:
    """Arsha-first reading of a text verdict for the panditji path.

    A disagreement between texts is not a veto. The earlier / preferred
    side stands; the losing side is recorded as a caution. A later-only
    forbid on a standing personal factor (age, and the like) is treated
    the same way when other texts give a contrary allow rule. Early
    (rank 1–3) forbids still rule the date out. The RULES classifier
    output itself is left unchanged; this wraps a copy.
    """
    out = dict(v)
    rows = list(rows or ())
    by = {_row_key(r): r for r in rows}
    cfg = cfg or {}
    ext = bool(cfg.get("include_extended_list_texts", True))
    supp = bool(cfg.get("include_supplement", True))

    cautions: list[dict] = []
    kept_fails: list[str] = []
    kept_vetoes: list[str] = list(out.get("vetoes") or ())

    def _lose_ids(row: dict | None) -> list[str]:
        if not row:
            return []
        ids = []
        for _w, cids in row.get("forbid") or ():
            ids.extend(list(cids))
        return ids

    def add_caution(fac: str, row: dict | None, kind: str):
        cautions.append(
            {
                "factor": fac,
                "kind": kind,
                "losing_ids": _lose_ids(row),
                "losing_works": [
                    w for w, _ids in (row.get("forbid") if row else ()) or ()
                ],
            }
        )

    # Ties on a standing personal factor (age, and the like) never veto
    # every date: follow Arsha-first and record the losing side as a
    # caution. Time-varying ties (weekday, lagna, yoga, ...) stay
    # contested so window bounds stay exact.
    kept_contested: list[str] = []
    for fac in list(out.get("contested") or ()):
        row = by.get(fac)
        allow_w = [w for w, _ in (row.get("allow") if row else ()) or ()]
        forbid_w = [w for w, _ in (row.get("forbid") if row else ()) or ()]
        rf, ra = _best_rank(forbid_w), _best_rank(allow_w)
        if not _is_personal_factor(fac):
            if forbid_w and rf <= 3 and rf < ra:
                kept_fails.append(fac)
                kept_vetoes = list(dict.fromkeys(kept_vetoes + _lose_ids(row)))
            else:
                kept_contested.append(fac)
            continue
        if forbid_w and rf <= 3 and rf < ra:
            kept_fails.append(fac)
            kept_vetoes = list(dict.fromkeys(kept_vetoes + _lose_ids(row)))
        else:
            add_caution(fac, row, "tie")
            lose = set(_lose_ids(row))
            kept_vetoes = [i for i in kept_vetoes if i not in lose]

    # Fails: a late-only personal forbid that other texts contradict
    # (or could contradict) does not veto every date.
    for fac in list(out.get("fail_factors") or ()):
        if fac in kept_fails:
            continue
        row = by.get(fac)
        forbid_w = [w for w, _ in (row.get("forbid") if row else ()) or ()]
        allow_w = [w for w, _ in (row.get("allow") if row else ()) or ()]
        contrary = set(allow_w)
        if act and rite:
            contrary |= set(_allow_works_on_factor(act, rite, fac, ext, supp))
        late_only = (not forbid_w) or _best_rank(forbid_w) >= _LATE_RANK
        early_forbid = bool(forbid_w) and _best_rank(forbid_w) < _LATE_RANK
        if _is_personal_factor(fac) and late_only and not early_forbid and contrary:
            add_caution(fac, row, "late_personal")
            lose = set(_lose_ids(row))
            kept_vetoes = [i for i in kept_vetoes if i not in lose]
        else:
            kept_fails.append(fac)

    out["fail_factors"] = kept_fails
    out["contested"] = kept_contested
    out["vetoes"] = kept_vetoes
    out["_cautions"] = cautions
    if kept_fails:
        out["status"] = "not_now"
        out["grade"] = None
    elif kept_contested:
        out["status"] = "contested"
        out["grade"] = None
        if cautions:
            out["caution"] = True
    else:
        out["status"] = "doable"
        if out.get("grade") is None and cautions:
            out["grade"] = "C"
        if cautions:
            out["caution"] = True
    return out


def _disagreement_detail(
    fac: str,
    caution: dict,
    facts: dict | None,
    ctx: dict | None,
    next_windows: list | None,
) -> str:
    present = _plain_present(fac, facts, ctx)
    nxt = _next_time_phrase(next_windows)
    works = [w for w in (caution.get("losing_works") or ()) if w]
    # Prefer one or two named texts; otherwise "Some texts".
    if len(works) == 1:
        who = works[0]
    elif len(works) == 2:
        who = f"{works[0]} and {works[1]}"
    else:
        who = "Some texts"
    if present:
        reason = (
            f"{who} do not accept {present}"
            if who == "Some texts"
            else (
                f"{who} does not accept {present}"
                if len(works) == 1
                else f"{who} do not accept {present}"
            )
        )
    else:
        reason = (
            f"{who} differ on {_dim_label(fac)}"
            if who == "Some texts"
            else f"{who} do not accept this {_dim_label(fac)}"
        )
    if nxt:
        return f"{reason}. The next good time is {nxt}."
    return f"{reason}. This is a caution; it does not rule the date out."


def _add_months(d: datetime.date, n: int) -> datetime.date:
    y = d.year + (d.month - 1 + n) // 12
    m = (d.month - 1 + n) % 12 + 1
    return datetime.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def _jd_of(dt: datetime.datetime) -> float:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("Asia/Kolkata"))
    utc = dt.astimezone(datetime.UTC)
    return utc.timestamp() / 86400.0 + 2440587.5


def _civil_of(dt: datetime.datetime) -> datetime.date:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("Asia/Kolkata"))
    return dt.date()


def _clause(cid: str) -> dict:
    cl = _clause_index().get(cid)
    if cl:
        return cl
    for c in rc.U.get("general") or ():
        if c.get("id") == cid:
            return c
    return {}


def why_from_verdict(
    v: dict,
    *,
    facts: dict | None = None,
    ctx: dict | None = None,
    next_windows: list | None = None,
) -> list[dict]:
    """Ticks, caution marks and crosses from the text verdict.

    A textual disagreement is a caution (not a cross), worded in plain
    language that names the current facts and, when known, the next
    good time. No snake_case keys appear in the detail.
    """
    items: list[dict] = []
    seen: set[str] = set()
    facts = facts or v.get("_facts")
    ctx = ctx or v.get("_ctx")

    def add(
        ok: bool,
        cid: str | None,
        dimension: str,
        extra: str | None = None,
        caution: bool = False,
    ):
        cl = _clause(cid) if cid else {}
        dim = _dim_label(
            dimension
            or cl.get("factor")
            or (next(iter(cl["families"]), None) if cl.get("families") else None)
            or ""
        )
        work = cl.get("work_label") or cl.get("work") or ""
        detail = cl.get("text") or extra or cid or dim
        key = (ok, caution, dim, work, detail)
        if key in seen:
            return
        seen.add(key)
        items.append(
            {
                "ok": ok,
                "caution": caution,
                "dimension": dim,
                "text": work,
                "detail": detail,
                "id": cid,
            }
        )

    for cid in v.get("true") or ():
        add(True, cid, "")
    for cid in v.get("supports") or ():
        add(True, cid, "")
    for cid in v.get("default_support") or ():
        add(True, cid, "")
    for cid in v.get("vetoes") or ():
        add(False, cid, "")
    for canc in v.get("cancellations_applied") or ():
        key = (
            True,
            False,
            "cancellation",
            canc.get("source") or "",
            canc.get("detail") or "",
        )
        if key not in seen:
            seen.add(key)
            items.append(
                {
                    "ok": True,
                    "caution": False,
                    "dimension": "cancellation",
                    "text": canc.get("source") or "",
                    "detail": canc.get("detail") or canc.get("title") or "",
                    "id": None,
                }
            )

    def _bundle(fac: str) -> dict:
        # Prefer the resolve record; otherwise name veto works already listed.
        for c in v.get("_cautions") or ():
            if c.get("factor") == fac:
                return c
        works, ids = [], []
        for cid in v.get("vetoes") or ():
            cl = _clause(cid)
            fams = list(cl.get("families") or ())
            if not fams or any(
                p in fac.split("+") or _dim_label(p) == _dim_label(fac) for p in fams
            ):
                if _dim_label(fac) in (
                    _dim_label(cl.get("factor") or ""),
                    " and ".join(_dim_label(x) for x in fams),
                ) or any(p in fac.split("+") for p in fams):
                    ids.append(cid)
                    w = cl.get("work_label") or cl.get("work") or ""
                    if w and w not in works:
                        works.append(w)
        return {"factor": fac, "losing_works": works, "losing_ids": ids}

    for fac in v.get("fail_factors") or ():
        if not any(i["dimension"] == _dim_label(fac) and not i["ok"] for i in items):
            add(
                False,
                None,
                fac,
                extra=_disagreement_detail(fac, _bundle(fac), facts, ctx, next_windows),
            )
    # Standing disagreements: a caution, plus the losing text as a caution.
    for c in v.get("_cautions") or ():
        fac = c.get("factor") or ""
        detail = _disagreement_detail(fac, c, facts, ctx, next_windows)
        add(True, None, fac, extra=detail, caution=True)
        for cid in c.get("losing_ids") or ():
            add(True, cid, fac, caution=True)
    # Time-varying contested: a plain cross that names the facts and the next good time.
    for fac in v.get("contested") or ():
        if any(i["dimension"] == _dim_label(fac) and not i["ok"] for i in items):
            # already have a veto line; still add a plain summary if the
            # existing detail looks technical/generic
            continue
        add(
            False,
            None,
            fac,
            extra=_disagreement_detail(fac, _bundle(fac), facts, ctx, next_windows),
        )
    items.sort(
        key=lambda i: (
            0
            if (not i["ok"] and not i.get("caution"))
            else (1 if i.get("caution") else 2),
            i["dimension"],
            i["detail"],
            i.get("id") or "",
            i.get("text") or "",
        )
    )
    return items


def _almanac_cancelled_kinds(v: dict) -> set[str]:
    kinds: set[str] = set()
    for canc in v.get("cancellations_applied") or ():
        cf = set(canc.get("cancelled_factors") or ())
        if cf & {"karana", "karana+tithi"}:
            kinds.add("bhadra")
        if cf & {"time", "time+vara"}:
            kinds.add("dur_muhurta")
    return kinds


def why_from_almanac(
    day: dict, jd: float, *, cancelled_kinds: set[str] | None = None
) -> list[dict]:
    items: list[dict] = []
    skip = set(cancelled_kinds or ())
    for r in day.get("intervals") or ():
        if r["start"] <= jd < r["end"]:
            kind = r["kind"]
            if kind in skip:
                continue
            if kind == "panchak":
                ok = False
            elif kind in {
                "rahu_kaal",
                "yamaganda",
                "gulika",
                "dur_muhurta",
                "varjyam",
                "bhadra",
            }:
                ok = False
            elif kind in {"abhijit", "choghadiya"}:
                ok = bool(r.get("good"))
            else:
                continue
            items.append(
                {
                    "ok": ok,
                    "dimension": _dim_label(kind),
                    "text": "popular almanac",
                    "detail": r["name"],
                    "id": kind,
                }
            )
    return items


def _ctx_at(
    ctx: dict,
    sky: Sky,
    s: float,
    masa: str,
    cache: dict | None = None,
) -> tuple[dict, dict]:
    facts_cache = getattr(sky, "_scan_facts", None)
    if facts_cache is None:
        facts_cache = {}
        sky._scan_facts = facts_cache
    fk = (s, masa)
    cached_f = facts_cache.get(fk)
    if cached_f is None:
        cached_f = rule_facts(sky, s, masa)
        if len(facts_cache) >= 20000:
            facts_cache.clear()
        facts_cache[fk] = cached_f
    f = dict(cached_f)
    rise, sset, nxt, civil = sky.day_of(s)
    cache = cache if cache is not None else {}
    auto = cache.get(civil)
    if auto is None:
        auto_cache = getattr(sky, "_scan_auto", None)
        if auto_cache is None:
            auto_cache = {}
            sky._scan_auto = auto_cache
        auto = auto_cache.get(fk)
        if auto is None:
            auto = sky_auto_facts(sky, s, f)
            if len(auto_cache) >= 5000:
                auto_cache.clear()
            auto_cache[fk] = auto
        cache[civil] = auto
    merged = dict(auto)
    if sset is not None:
        merged["sun.has_risen"] = rise <= s < sset
    elif nxt is not None:
        merged["sun.has_risen"] = rise <= s < nxt
    merged.update(ctx)
    return f, merged


# Families that are piecewise constant for days or months, not hours.
_COARSE_FACTORS = frozenset(
    {
        "season",
        "jupiter",
        "jup",
        "masa",
        "month",
        "sun",
        "sun_sign",
        "saura",
        "adhika",
        "ayana",
        "hari",
    }
)
# Fact keys whose next change is already in the coarse timelines.
_COARSE_FIELDS = frozenset(
    {
        "masa",
        "adhika",
        "hari",
        "ayana",
        "ritu",
        "sun",
        "jup",
        "jupnav",
        "jupq",
        "jupnavidx",
        "sunn",
        "masa.is_kshaya",
        "sun.has_risen",
    }
)
_STANDING_FIELD_PREFIXES = (
    "travel.",
    "region.",
    "girl.",
    "groom.",
    "subject.",
    "child.",
    "circumstance.",
    "marriage.",
    "pregnancy.",
    "doer.",
    "mother.",
    "couple.",
    "birth.",
    "janma.",
    "events.",
)


def _ast_fields(node, out=None):
    out = set() if out is None else out
    if isinstance(node, (list, tuple)):
        if (
            len(node) >= 2
            and isinstance(node[0], str)
            and isinstance(node[1], str)
            and node[0] in {"in", "flag", "cmp", "not_in"}
        ):
            out.add(node[1])
        for x in node:
            _ast_fields(x, out)
    return out


def _uses_jup_pada(act: str, rite: str, cfg: dict) -> bool:
    p = rc.plan(
        act,
        rite,
        bool(cfg.get("include_extended_list_texts", True)),
        cfg.get("include_supplement", True),
    )
    fields: set[str] = set()
    for cl in p.allc:
        _ast_fields(cl.get("ast"), fields)
        _ast_fields(cl.get("when"), fields)
    return bool(fields & {"jupnav", "jupq", "jupnavidx"})


def _field_is_standing_or_coarse(name: str) -> bool:

    if name in _COARSE_FIELDS or name in _COARSE_FACTORS:
        return True
    return name.startswith(_STANDING_FIELD_PREFIXES)


def _is_coarse_factor(fac: str) -> bool:
    return all(p in _COARSE_FACTORS for p in fac.split("+") if p)


def _coarse_blocks(v: dict) -> bool:
    """True when a coarse factor is still fail or contested.

    A doable instant cannot appear until that factor's value changes, even
    if tithi or weekday also fail at this cut. Skipping to the next sun,
    Jupiter, or month change is therefore exact for the doable windows.
    """
    for fac in list(v.get("fail_factors") or ()) + list(v.get("contested") or ()):
        if _is_coarse_factor(fac):
            return True
    return False


def _exemptions_block_skip(act: str, rite: str, cfg: dict) -> bool:
    """True when a time-varying exemption could lift a coarse veto mid-span."""
    p = rc.plan(
        act,
        rite,
        bool(cfg.get("include_extended_list_texts", True)),
        cfg.get("include_supplement", True),
    )
    for cl in getattr(p, "exempt", ()) or ():
        fams = set(cl.get("families") or ())
        # Empty families: a standing blanket, already decided at this instant.
        # Only a time-varying when/applicability can lift a veto later.
        fields = set()
        _ast_fields(cl.get("when"), fields)
        _ast_fields(cl.get("applicability"), fields)
        if not fields:
            continue
        if fams and not (
            fams
            & (
                _COARSE_FACTORS
                | {"adhika", "masa", "ritu", "sun_sign", "jupiter", "hari", "ayana"}
            )
        ):
            continue
        if any(not _field_is_standing_or_coarse(f) for f in fields):
            return True
    return False


def _next_after(tl, jd: float):
    for t, _ in tl:
        if t > jd + 1e-12:
            return t
    return None


def _next_value_change(tl, jd: float):
    """Next instant after jd at which the timeline value differs."""
    cur = None
    seen = False
    for t, val in tl:
        if t <= jd + 1e-12:
            cur = val
            seen = True
            continue
        if not seen:
            cur = val
            seen = True
            continue
        if val != cur:
            return t
    return None


def _hari_of(month_val, tnum: int) -> bool:
    am, _pm, adhika = month_val
    if adhika:
        return am in (4, 5, 6, 7)
    return (am == 3 and tnum >= 11) or am in (4, 5, 6) or (am == 7 and tnum <= 10)


class _Coarse:
    """Sun, Jupiter and month timelines over the whole search, cached."""

    def __init__(self, place: dict, start_jd: float, end_jd: float):
        from astrology.panchanga.muhurta.activity_rules.unified.sky import (
            HOUR,
            JUP_PADA,
            JUP_SIGN,
            SUN_SIGN,
            TITHI,
            _timeline,
            month_values,
        )

        a = start_jd - 1.0
        b = end_jd + 1.0
        self.sun_sign = _timeline(SUN_SIGN, a, b, 1.0)
        self.jup_sign = _timeline(JUP_SIGN, a, b, 1.0)
        self.jup_pada = _timeline(JUP_PADA, a, b, 1.0)
        self.tithi = _timeline(TITHI, a, b, HOUR)
        self.month = month_values(self.tithi, b)

    def next_change(
        self, jd: float, end: float, *, use_jup_pada: bool = True
    ) -> float | None:
        cands = []
        tls = (
            (self.sun_sign, self.jup_sign, self.jup_pada)
            if use_jup_pada
            else (self.sun_sign, self.jup_sign)
        )
        for tl in tls:
            t = _next_after(tl, jd)
            if t is not None and t <= end + 1e-12:
                cands.append(t)
        t = _next_value_change(self.month, jd)
        if t is not None and t <= end + 1e-12:
            cands.append(t)
        # hari can flip at tithi 11 of month 3 or 7 without a month change
        if self.month and self.tithi:
            from astrology.panchanga.muhurta.activity_rules.unified.sky import (
                Sky as _Sky,
            )

            mv = _Sky.at(self.month, jd)
            # tnum from tithi timeline
            tn = _Sky.at(self.tithi, jd)
            cur = _hari_of(mv, tn)
            for t, tn2 in self.tithi:
                if t <= jd + 1e-12:
                    continue
                if t > end + 1e-12:
                    break
                mv2 = _Sky.at(self.month, t)
                if _hari_of(mv2, tn2) != cur:
                    cands.append(t)
                    break
        return min(cands) if cands else None


_COARSE_CACHE: dict = {}
_SCAN_CACHE: dict = {}
_SKY_CACHE: dict = {}


def _sky_of(place: dict, start: datetime.date, days: int) -> Sky:
    """One sky per place and span, shared by every activity and rite.

    A Sky is complete when built and never changed afterwards.
    """
    key = (
        float(place["latitude"]),
        float(place["longitude"]),
        float(place.get("altitude", 0.0)),
        place.get("timezone"),
        start,
        days,
    )
    hit = _SKY_CACHE.get(key)
    if hit is None:
        hit = _SKY_CACHE[key] = Sky(place, start, days)
    return hit


def _coarse_of(place: dict, start_jd: float, end_jd: float) -> _Coarse:
    key = (
        round(float(place["latitude"]), 6),
        round(float(place["longitude"]), 6),
        place.get("timezone") or "Asia/Kolkata",
        round(start_jd, 5),
        round(end_jd, 5),
    )
    hit = _COARSE_CACHE.get(key)
    if hit is None:
        hit = _COARSE_CACHE[key] = _Coarse(place, start_jd, end_jd)
    return hit


class _LazyCoarse(_Coarse):
    """Whole-search coarse timelines, built only when a scan needs to jump."""

    def __init__(self, place: dict, start_jd: float, end_jd: float):
        self._args = (place, start_jd, end_jd)
        self._built: _Coarse | None = None

    def next_change(
        self, jd: float, end: float, *, use_jup_pada: bool = True
    ) -> float | None:
        if self._built is None:
            self._built = _coarse_of(*self._args)
        return self._built.next_change(jd, end, use_jup_pada=use_jup_pada)


def _next_coarse_from_sky(
    sky, jd: float, end: float, *, use_jup_pada: bool = True
) -> float | None:
    cands = []
    tls = (
        (sky.sun_sign, sky.jup_sign, sky.jup_pada)
        if use_jup_pada
        else (sky.sun_sign, sky.jup_sign)
    )
    for tl in tls:
        t = _next_after(tl, jd)
        if t is not None and t <= end + 1e-12:
            cands.append(t)
    month = getattr(sky, "month", None)
    if month:
        t = _next_value_change(month, jd)
        if t is not None and t <= end + 1e-12:
            cands.append(t)
    tithi = getattr(sky, "tithi", None)
    if month and tithi:
        mv = sky.at(month, jd)
        tn = sky.at(tithi, jd)
        cur = _hari_of(mv, tn)
        for t, tn2 in tithi:
            if t <= jd + 1e-12:
                continue
            if t > end + 1e-12:
                break
            if _hari_of(sky.at(month, t), tn2) != cur:
                cands.append(t)
                break
    return min(cands) if cands else None


def _windows_of(
    sky: Sky,
    act: str,
    rite: str,
    ctx: dict,
    cfg: dict,
    masa: str,
    cache: dict | None = None,
    *,
    skip_coarse: bool = False,
    scan_end: float | None = None,
    coarse: _Coarse | None = None,
    skip_to: list | None = None,
    resume_from: float | None = None,
) -> list[dict]:
    sc = RuleScanner(sky, masa, ctx, cfg)
    p = sc.plan(act, rite)
    ps = sc.scan_of(p)
    cuts = sc.cuts(ps)
    edges = [
        jd
        for jd, kind, _ in sky.events
        if kind in ("rise", "set") and cuts[0] < jd < cuts[-1]
    ]
    if act == "vivah" and cancellations_enabled(cfg):
        edges.extend(cancellation_cuts(sky, cuts[0], cuts[-1], cfg))
    cuts = sorted(set(cuts + edges))
    out: list[dict] = []
    cache = cache if cache is not None else {}
    memo: dict = {}

    def key_of(v: dict):
        cautions = tuple(
            (c.get("factor"), c.get("kind")) for c in (v.get("_cautions") or ())
        )
        cancs = tuple(
            (c.get("title"), tuple(c.get("cancelled_factors") or ()))
            for c in (v.get("cancellations_applied") or ())
        )
        return (
            v["status"],
            v.get("grade"),
            tuple(v.get("conditions") or ()),
            tuple(v.get("variant_statuses") or ()),
            tuple(v.get("deciding_dimensions") or ()),
            tuple(v.get("fail_factors") or ()),
            cautions,
            cancs,
        )

    safe_skip = (
        skip_coarse
        and coarse is not None
        and not _exemptions_block_skip(act, rite, cfg)
    )
    use_jup_pada = _uses_jup_pada(act, rite, cfg) if safe_skip else False
    i = 0
    if resume_from is not None:
        while i < len(cuts) - 1 and cuts[i] < resume_from - 1e-12:
            i += 1
    while i < len(cuts) - 1:
        a, b = cuts[i], cuts[i + 1]
        if b - a < 1e-12:
            i += 1
            continue
        f, ctx_s = _ctx_at(ctx, sky, a, masa, cache)
        mk = (ps.memo_key(f), sky.day_of(a)[3], ctx_s.get("sun.has_risen"))
        v = memo.get(mk)
        if v is None:
            raw, rows = rc.unified_verdict_explained(act, rite, f, ctx_s, cfg)
            v = resolve_panditji_verdict(raw, rows, act=act, rite=rite, cfg=cfg)
            memo[mk] = v
        if act == "vivah":
            v = apply_vivah_cancellations(v, facts=f, ctx=ctx_s, sky=sky, jd=a, cfg=cfg)
        if (
            safe_skip
            and v.get("status") in {"not_now", "contested"}
            and _coarse_blocks(v)
        ):
            limit = scan_end if scan_end is not None else cuts[-1]
            t = _next_coarse_from_sky(sky, a, cuts[-1], use_jup_pada=use_jup_pada)
            if t is None or t >= cuts[-1] - 1e-12:
                t2 = coarse.next_change(a, limit, use_jup_pada=use_jup_pada)
                if t2 is not None and (t is None or t2 < t):
                    t = t2
            if t is not None and t > b + 1e-12:
                # Jump to the first cut at or after t, or the end of this chunk.
                j = i + 1
                while j < len(cuts) - 1 and cuts[j] < t - 1e-12:
                    j += 1
                if t <= cuts[-1] + 1e-12:
                    b = cuts[j]
                else:
                    b = cuts[-1]
                    j = len(cuts) - 1
                    if skip_to is not None:
                        prev = skip_to[0]
                        skip_to[0] = t if prev is None else min(prev, t)
                i = j - 1  # loop increments to j
        k = key_of(v)
        sc_pair = (v.get("agree", 0), v.get("dissent", 0))
        if out and out[-1]["_key"] == k and abs(out[-1]["end"] - a) < 1e-12:
            w = out[-1]
            w["end"] = b
            w["true"] = sorted(set(w["true"]) | set(v.get("true") or ()))
            i += 1
            continue
        out.append(
            {
                "start": a,
                "end": b,
                "status": v["status"],
                "grade": v.get("grade"),
                "conditions": list(v.get("conditions") or ()),
                "notes": list(v.get("notes") or ()),
                "true": list(v.get("true") or ()),
                "vetoes": list(v.get("vetoes") or ()),
                "contested": list(v.get("contested") or ()),
                "fail_factors": list(v.get("fail_factors") or ()),
                "supports": list(v.get("supports") or ()),
                "default_support": list(v.get("default_support") or ()),
                "cancellations_applied": list(v.get("cancellations_applied") or ()),
                "rite": rite,
                "support": list(sc_pair),
                "_key": k,
            }
        )
        i += 1
    for w in out:
        del w["_key"]
    return out


def _merge_cancellations(*lists) -> list[dict]:
    by_key: dict[tuple, dict] = {}
    order: list[tuple] = []
    for lst in lists:
        for c in lst or ():
            k = (c.get("title"), c.get("source"))
            if k not in by_key:
                row = dict(c)
                row["cancelled_factors"] = list(
                    dict.fromkeys(c.get("cancelled_factors") or ())
                )
                by_key[k] = row
                order.append(k)
            else:
                cur = by_key[k]["cancelled_factors"]
                for f in c.get("cancelled_factors") or ():
                    if f not in cur:
                        cur.append(f)
    return [by_key[k] for k in order]


def _intersect(groups: list[list[dict]]) -> list[dict]:
    if not groups:
        return []
    acc = [dict(w) for w in groups[0]]
    for other in groups[1:]:
        nxt = []
        for a in acc:
            for b in other:
                s, e = max(a["start"], b["start"]), min(a["end"], b["end"])
                if e - s < _MIN:
                    continue
                grade = a.get("grade")
                if GRADE_RANK.get(b.get("grade"), 3) > GRADE_RANK.get(grade, 3):
                    grade = b.get("grade")
                status = a["status"]
                if RULE_STATUS_RANK.get(b["status"], 9) > RULE_STATUS_RANK.get(
                    status, 9
                ):
                    status = b["status"]
                nxt.append(
                    {
                        "start": s,
                        "end": e,
                        "status": status,
                        "grade": grade,
                        "conditions": list(
                            dict.fromkeys(
                                list(a.get("conditions") or ())
                                + list(b.get("conditions") or ())
                            )
                        ),
                        "notes": list(
                            dict.fromkeys(
                                list(a.get("notes") or ()) + list(b.get("notes") or ())
                            )
                        ),
                        "true": sorted(
                            set(a.get("true") or ()) | set(b.get("true") or ())
                        ),
                        "vetoes": list(
                            dict.fromkeys(
                                list(a.get("vetoes") or ())
                                + list(b.get("vetoes") or ())
                            )
                        ),
                        "contested": list(
                            dict.fromkeys(
                                list(a.get("contested") or ())
                                + list(b.get("contested") or ())
                            )
                        ),
                        "fail_factors": list(
                            dict.fromkeys(
                                list(a.get("fail_factors") or ())
                                + list(b.get("fail_factors") or ())
                            )
                        ),
                        "supports": list(
                            dict.fromkeys(
                                list(a.get("supports") or ())
                                + list(b.get("supports") or ())
                            )
                        ),
                        "default_support": list(
                            dict.fromkeys(
                                list(a.get("default_support") or ())
                                + list(b.get("default_support") or ())
                            )
                        ),
                        "cancellations_applied": _merge_cancellations(
                            a.get("cancellations_applied") or (),
                            b.get("cancellations_applied") or (),
                        ),
                        "rite": "whole",
                        "support": a.get("support") or b.get("support") or [0, 0],
                    }
                )
        acc = nxt
    return acc


def _almanac_quality(sub: dict) -> tuple:
    if sub.get("almanac_good") is True:
        pref = sub.get("preferred") or []
        # Abhijit first, then any preferred choghadiya
        score = 0
        if "Abhijit" in pref:
            score -= 2
        if pref:
            score -= 1
        return (0, score)
    if sub.get("almanac_good") is None:
        return (1, 0)
    return (2, 0)


def _decorate(skies, windows: list[dict], on: bool) -> list[dict]:
    if not windows:
        return []
    if isinstance(skies, Sky):
        skies = [skies]
    cache: dict = {}
    out = []
    for w in windows:
        mid = (w["start"] + w["end"]) / 2
        sky = _sky_for(skies, mid)
        civil = sky.day_of(mid)[3]
        day = cache.get(civil)
        if day is None:
            day = almanac_for_day(sky, mid)
            cache[civil] = day
        subs = clip_text_window(
            w["start"],
            w["end"],
            day,
            on=on,
            cancelled_kinds=_almanac_cancelled_kinds(w),
        )
        row = dict(w)
        row["start_ist"] = fmt_local(sky, w["start"])
        row["end_ist"] = fmt_local(_sky_for(skies, w["end"]), w["end"])
        row["almanac_on"] = on
        row["subwindows"] = [
            dict(
                s,
                start_ist=fmt_local(sky, s["start"]),
                end_ist=fmt_local(_sky_for(skies, s["end"]), s["end"]),
            )
            for s in subs
        ]
        row["why"] = why_from_verdict(w)
        out.append(row)
    return out


def _pick_next(
    skies, windows: list[dict], now_jd: float, on: bool, limit: int
) -> list[dict]:
    if isinstance(skies, Sky):
        skies = [skies]
    cands: list[dict] = []
    for w in windows:
        if w.get("status") != "doable":
            continue
        if w["end"] <= now_jd + _MIN:
            continue
        if on:
            for s in w.get("subwindows") or ():
                if s.get("almanac_good") is not True:
                    continue
                if s["end"] <= now_jd + _MIN:
                    continue
                start = max(s["start"], now_jd)
                if s["end"] - start < _MIN:
                    continue
                cands.append(
                    {
                        **w,
                        "start": start,
                        "end": s["end"],
                        "start_ist": fmt_local(_sky_for(skies, start), start),
                        "end_ist": fmt_local(_sky_for(skies, s["end"]), s["end"]),
                        "almanac_good": True,
                        "preferred": s.get("preferred") or [],
                        "panchak": s.get("panchak"),
                        "almanac_quality": _almanac_quality(s),
                    }
                )
        else:
            start = max(w["start"], now_jd)
            if w["end"] - start < _MIN:
                continue
            cands.append(
                {
                    **w,
                    "start": start,
                    "end": w["end"],
                    "start_ist": fmt_local(_sky_for(skies, start), start),
                    "end_ist": fmt_local(_sky_for(skies, w["end"]), w["end"]),
                    "almanac_good": None,
                    "preferred": [],
                    "almanac_quality": (1, 0),
                }
            )
    cands.sort(
        key=lambda w: (
            GRADE_RANK.get(w.get("grade"), 3),
            w.get("almanac_quality") or (1, 0),
            w["start"],
        )
    )
    # chronological among the ranked set: take earliest after sort by quality
    # Design: "ranked by grade, then by almanac quality, and return the next three"
    # so quality first, not purely chronological. But "next 3" implies
    # upcoming, already filtered end>now. Keep quality rank, then start.
    return cands[:limit]


def _verdict_label(status: str, caution: bool) -> str:
    if status == "doable" and caution:
        return "doable_with_caution"
    if status == "doable":
        return "doable"
    return "not_doable"


def _at(
    sky: Sky,
    act: str,
    rite: str,
    jd: float,
    ctx: dict,
    cfg: dict,
    masa: str,
    cache: dict | None = None,
) -> dict:
    f, ctx_s = _ctx_at(ctx, sky, jd, masa, cache)
    v, rows = rc.unified_verdict_explained(act, rite, f, ctx_s, cfg)
    v = resolve_panditji_verdict(v, rows, act=act, rite=rite, cfg=cfg)
    if act == "vivah":
        v = apply_vivah_cancellations(v, facts=f, ctx=ctx_s, sky=sky, jd=jd, cfg=cfg)
    v["_facts"] = f
    v["_ctx"] = ctx_s
    return dict(v, rite=rite)


def _sky_for(skies: list, jd: float):
    for sk in skies:
        if sk.start_jd - 0.6 <= jd < sk.end_jd + 0.6:
            return sk
    return skies[-1]


def pandit_scan(
    place: dict,
    activity: str,
    *,
    when: datetime.datetime | None = None,
    now_jd: float | None = None,
    people: dict | None = None,
    genuine: dict | None = None,
    almanac_on: bool = True,
    months: int = SCAN_MONTHS,
    limit: int = NEXT_WINDOWS,
    masa_system: str = "amanta",
    cfg: dict | None = None,
    sky: Sky | None = None,
    skip_coarse: bool = True,
    cancellations_on: bool | None = None,
) -> dict:
    """Verdict at [when] / now, the next [limit] IST windows, and Why.

    Searches forward up to [months] months. For multi-rite activities the
    result includes the whole event (intersection of every rite) and each
    rite on its own. When [skip_coarse] is true (the default), spans that
    a standing coarse veto already blocks — Jupiter sign, season, month,
    sun sign — are jumped in one step. The doable windows match a full
    cut-by-cut scan.
    """
    t0 = time.perf_counter()
    cfg = dict(cfg) if cfg is not None else panditji_cfg()
    if cancellations_on is not None:
        cfg["cancellations_on"] = bool(cancellations_on)
    tzname = place.get("timezone") or "Asia/Kolkata"
    tz = ZoneInfo(tzname)
    if when is None:
        if now_jd is not None:
            # reconstruct a local datetime from JD
            epoch = (now_jd - 2440587.5) * 86400.0
            when = datetime.datetime.fromtimestamp(epoch, tz=datetime.UTC).astimezone(
                tz
            )
        else:
            when = datetime.datetime.now(tz)
    elif when.tzinfo is None:
        when = when.replace(tzinfo=tz)
    now = now_jd if now_jd is not None else _jd_of(when)
    start_date = _civil_of(when.astimezone(tz))
    end_date = _add_months(start_date, months)
    total_days = (end_date - start_date).days + 1
    _cache_key = (
        activity,
        months,
        limit,
        almanac_on,
        skip_coarse,
        masa_system,
        round(now, 8),
        round(float(place.get("latitude") or 0), 6),
        round(float(place.get("longitude") or 0), 6),
        place.get("timezone") or "Asia/Kolkata",
        repr(people or None),
        repr(genuine or None),
        cancellations_enabled(cfg),
        repr(sorted(cancellation_options(cfg).items())),
    )
    # A caller-supplied sky may cover only a few days; do not cache it
    # under the default 12-month key.
    hit = None if sky is not None else _SCAN_CACHE.get(_cache_key)
    if hit is not None:
        return copy.deepcopy(hit)

    if people:
        ctx = ctx_from_people(
            activity,
            people,
            genuine=genuine,
            place=place,
            civil=tuple(start_date.timetuple()[:3]),
        )
    else:
        ctx = build_ctx(
            activity,
            place=place,
            genuine=genuine,
            civil=tuple(start_date.timetuple()[:3]),
        )
    has_person = bool(people) and any(people.values())
    missing = [q for q in questions_for(activity) if not _answered(genuine or {}, q)]
    rites = list(rc.rites(activity))
    labels = (rc.U.get("rite_labels") or {}).get(activity) or {}

    sky_ms = 0.0
    scan_ms = 0.0
    collected: dict[str, list[dict]] = {r: [] for r in rites}
    days_done = 0
    chunks = 0
    verdicts = None
    used_sky = sky
    skies: list = []
    auto_cache: dict = {}
    # Coarse sun / Jupiter / month timelines over the whole search, cached.
    end_jd_scan = _jd_of(
        datetime.datetime.combine(end_date, datetime.time(), tzinfo=tz)
    )
    coarse = (
        _LazyCoarse(place, now, end_jd_scan) if skip_coarse and sky is None else None
    )
    skip_to: list = [None]
    resume_from: float | None = None
    while days_done < total_days:
        # Stay on the 40-day grid so early-stop covers the same span as a
        # full scan. Whole chunks that a coarse veto already blocks are
        # skipped without building a Sky; a chunk that contains the
        # resume instant is built and cut-scanning starts there.
        if skip_to[0] is not None and skip_coarse:
            resume_from = skip_to[0]
            skip_to[0] = None
            while days_done < total_days:
                n_peek = min(CHUNK_DAYS, total_days - days_done)
                chunk_end = start_date + datetime.timedelta(days=days_done + n_peek)
                chunk_end_jd = _jd_of(
                    datetime.datetime.combine(chunk_end, datetime.time(), tzinfo=tz)
                )
                if resume_from >= chunk_end_jd - 1e-12:
                    days_done += n_peek
                    continue
                break
            if days_done >= total_days:
                break
        remaining = total_days - days_done
        n = (
            remaining
            if used_sky is not None and days_done == 0
            else min(CHUNK_DAYS, remaining)
        )
        chunk_start = start_date + datetime.timedelta(days=days_done)
        t_sky = time.perf_counter()
        if used_sky is not None and days_done == 0:
            chunk = used_sky
            n = min(
                used_sky.end_jd - used_sky.start_jd, remaining
            )  # days already in sky
            # use provided sky as the first (or only) span
            chunk_days = int(round(used_sky.end_jd - used_sky.start_jd))
            n = min(chunk_days if chunk_days > 0 else remaining, remaining)
        else:
            chunk = _sky_of(place, chunk_start, n)
        sky_ms += (time.perf_counter() - t_sky) * 1000
        skies.append(chunk)
        if days_done == 0:
            used_sky = chunk
            verdicts = {
                r: _at(chunk, activity, r, now, ctx, cfg, masa_system, auto_cache)
                for r in rites
            }
        t_sc = time.perf_counter()
        for r in rites:
            collected[r].extend(
                _windows_of(
                    chunk,
                    activity,
                    r,
                    ctx,
                    cfg,
                    masa_system,
                    auto_cache,
                    skip_coarse=skip_coarse and coarse is not None,
                    scan_end=end_jd_scan,
                    coarse=coarse,
                    skip_to=skip_to,
                    resume_from=resume_from,
                )
            )
        resume_from = None
        scan_ms += (time.perf_counter() - t_sc) * 1000
        chunks += 1
        days_done += n
        # Early stop once every rite (and the whole event) has `limit` future windows
        # after decorating. Check after first chunk always continues if needed.
        if days_done >= total_days:
            break
        if used_sky is sky and sky is not None:
            # caller-supplied sky: do not invent more days beyond it
            break
        # peek whether we already have enough upcoming doable text windows
        if _enough(collected, now, limit, rites):
            break

    assert used_sky is not None and verdicts is not None
    # merge windows that abut across chunks
    for r in rites:
        collected[r] = _merge_abutting(collected[r])

    decorated = {r: _decorate(skies, collected[r], almanac_on) for r in rites}
    whole_text = (
        _intersect([collected[r] for r in rites])
        if len(rites) > 1
        else list(collected[rites[0]])
    )
    if len(rites) > 1:
        for w in whole_text:
            w["rite"] = "whole"
    whole_dec = _decorate(skies, whole_text, almanac_on)

    next_whole = _pick_next(skies, whole_dec, now, almanac_on, limit)
    rites_out = {}
    for r in rites:
        v = verdicts[r]
        rite_windows = _pick_next(skies, decorated[r], now, almanac_on, limit)
        caution, vwhy = _caution_and_why(
            skies, v, now, almanac_on, has_person, missing, rite_windows
        )
        rites_out[r] = {
            "id": r,
            "label": labels.get(r) or r.replace("_", " "),
            "verdict": {
                "status": _verdict_label(v["status"], caution),
                "text_status": v["status"],
                "grade": v.get("grade"),
                "caution": caution,
                "why": vwhy,
                "cancellations_applied": list(v.get("cancellations_applied") or ()),
                "ist": fmt_local(skies[0], now),
            },
            "windows": rite_windows,
        }

    if len(rites) == 1:
        whole_v = verdicts[rites[0]]
        whole_caution, whole_why = _caution_and_why(
            skies, whole_v, now, almanac_on, has_person, missing, next_whole
        )
        whole_status = whole_v["status"]
        whole_grade = whole_v.get("grade")
        whole_cancs = list(whole_v.get("cancellations_applied") or ())
    else:
        # whole event at the instant: worst rite
        worst = max(
            verdicts.values(),
            key=lambda v: (
                RULE_STATUS_RANK.get(v["status"], 9),
                GRADE_RANK.get(v.get("grade"), 3),
            ),
        )
        whole_status = worst["status"]
        whole_grade = worst.get("grade")
        # merge why of every rite
        caution_any = False
        why_all: list[dict] = []
        seen = set()
        for r, v in verdicts.items():
            c, items = _caution_and_why(
                skies, v, now, almanac_on, has_person, missing, next_whole
            )
            caution_any = caution_any or c
            for it in items:
                k = (it["ok"], it["dimension"], it["text"], it["detail"])
                if k in seen:
                    continue
                seen.add(k)
                why_all.append(it)
        whole_caution, whole_why = caution_any, why_all
        whole_cancs = _merge_cancellations(
            *(v.get("cancellations_applied") or () for v in verdicts.values())
        )
        # if any rite is not doable, the whole event is not
        if any(v["status"] != "doable" for v in verdicts.values()):
            whole_status = next(
                v["status"] for v in verdicts.values() if v["status"] != "doable"
            )

    total_ms = (time.perf_counter() - t0) * 1000
    result = {
        "activity": activity,
        "civil": (start_date.year, start_date.month, start_date.day),
        "now_jd": now,
        "now_ist": fmt_local(skies[0], now),
        "almanac_on": almanac_on,
        "has_person": has_person,
        "add_birth_details": not has_person,
        "missing_questions": missing,
        "months_searched": months,
        "days_scanned": days_done,
        "verdict": {
            "status": _verdict_label(whole_status, whole_caution),
            "text_status": whole_status,
            "grade": whole_grade,
            "caution": whole_caution,
            "why": whole_why,
            "cancellations_applied": whole_cancs,
            "ist": fmt_local(skies[0], now),
        },
        "windows": next_whole,
        "rites": rites_out,
        "timings": {
            "sky_ms": round(sky_ms, 1),
            "scan_ms": round(scan_ms, 1),
            "total_ms": round(total_ms, 1),
            "chunks": chunks,
        },
    }
    if sky is None:
        _SCAN_CACHE[_cache_key] = result
    return copy.deepcopy(result)


def _answered(genuine: dict, q: str) -> bool:
    if q == "death":
        return (
            genuine.get("death.in_family_within_a_year") is not None
            or genuine.get("death") is not None
        )
    if q == "direction":
        return bool(
            genuine.get("dir")
            or genuine.get("travel.direction")
            or genuine.get("destination_city")
            or genuine.get("_destination_city")
        )
    if q == "pregnancy":
        ev = genuine.get("events") or {}
        return (
            genuine.get("pregnancy.month_ordinal") is not None
            or ev.get("due") is not None
        )
    if q == "marriage_date":
        ev = genuine.get("events") or {}
        return (
            ev.get("marriage") is not None or genuine.get("marriage_date") is not None
        )
    if q == "depart_return":
        ev = genuine.get("events") or {}
        return ev.get("departure") is not None or ev.get("return") is not None
    return genuine.get(q) is not None


def _caution_and_why(
    skies,
    v: dict,
    jd: float,
    on: bool,
    has_person: bool,
    missing: list[str],
    next_windows: list | None = None,
) -> tuple[bool, list[dict]]:
    items = why_from_verdict(v, next_windows=next_windows)
    caution = bool(v.get("caution") or v.get("_cautions"))
    if on and v.get("status") == "doable":
        day = almanac_for_day(
            _sky_for(skies if not isinstance(skies, Sky) else [skies], jd), jd
        )
        items.extend(
            why_from_almanac(day, jd, cancelled_kinds=_almanac_cancelled_kinds(v))
        )
        # instant inside a subtracted almanac period?
        if any(
            not i["ok"]
            and i.get("id")
            in {"rahu_kaal", "yamaganda", "gulika", "dur_muhurta", "varjyam", "bhadra"}
            for i in items
        ):
            caution = True
    if v.get("status") == "doable" and missing:
        # doable in general when a genuine life fact was not answered
        caution = True
    return caution, items


def _enough(
    collected: dict[str, list[dict]], now: float, limit: int, rites: list[str]
) -> bool:
    def n_doable(ws):
        return sum(
            1 for w in ws if w.get("status") == "doable" and w["end"] > now + _MIN
        )

    if any(n_doable(collected[r]) < limit for r in rites):
        return False
    if len(rites) > 1:
        whole = _intersect([collected[r] for r in rites])
        if n_doable(whole) < limit:
            return False
    return True


def _merge_abutting(windows: list[dict]) -> list[dict]:
    if not windows:
        return []
    windows = sorted(windows, key=lambda w: (w["start"], w["end"]))
    out = [dict(windows[0])]
    for w in windows[1:]:
        prev = out[-1]
        same = (
            prev["status"] == w["status"]
            and prev.get("grade") == w.get("grade")
            and prev.get("fail_factors") == w.get("fail_factors")
            and prev.get("cancellations_applied") == w.get("cancellations_applied")
        )
        if same and abs(prev["end"] - w["start"]) < 1e-9:
            prev["end"] = max(prev["end"], w["end"])
            prev["true"] = sorted(
                set(prev.get("true") or ()) | set(w.get("true") or ())
            )
            continue
        if w["start"] < prev["end"] and same:
            prev["end"] = max(prev["end"], w["end"])
            continue
        out.append(dict(w))
    return out


__all__ = ["pandit_scan", "why_from_verdict", "why_from_almanac"]
