"""Muhurta activity verdicts for the JSON export.

For every activity: whether it can be done at the run instant, the next
three good windows, and the reasons, each naming the text behind it. A
birth chart is used only where the default reading of the activity reads
one and the person is the one doing the activity (the configured birth
chart); child, mother, bride and groom charts are not part of the
configuration, so those activities are answered from the almanac and the
texts alone.

Results are cached on disk under ``.cache/muhurta_activities``. The key is
the activity, the place, the exact run instant, the search span, the
classifier settings, the birth chart used and the rule data, so a run with
the same inputs never searches again.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import multiprocessing
import os
import re
import sys
import types
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo

from . import panditji as pj
from . import rule_classifier as rc
from .chart_need import chart_need
from .pandit_scan import NEXT_WINDOWS, SCAN_MONTHS, pandit_scan

ROOT = Path(__file__).resolve().parents[5]
CACHE_DIR = ROOT / ".cache" / "muhurta_activities"
CACHE_VERSION = 5

_MONTH = (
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
_VERDICT = {
    "doable": "Doable",
    "doable_with_caution": "Doable with a caution",
    "not_doable": "Not doable",
}
_ZONE_LABEL = {"Asia/Kolkata": "IST", "Asia/Calcutta": "IST"}
_CAMEL = re.compile(r"(?<=[a-z])(?=[A-Z])")
# Birth input fields from the configuration; values main.py adds later
# (computed planets, date objects) are not inputs.
_BIRTH_FIELDS = (
    "year",
    "month",
    "day",
    "hour",
    "minute",
    "second",
    "microsecond",
    "timezone",
    "time_system",
    "utc_offset_seconds",
    "latitude",
    "longitude",
    "altitude",
    "sex",
)


def plain(value) -> str:
    """Display text: no underscores and no joined CamelCase words."""
    s = str(value)
    s = s.replace("_", " ")
    s = _CAMEL.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def _zone_label(tzname: str, dt: datetime.datetime) -> str:
    return _ZONE_LABEL.get(tzname) or dt.tzname() or tzname


def display_time(iso: str, tzname: str) -> str:
    """'2026-12-04T12:41:21.855350+05:30' -> '4 Dec 2026, 12:41:21 IST'."""
    if not iso:
        return ""
    dt = datetime.datetime.fromisoformat(iso)
    return (
        f"{dt.day} {_MONTH[dt.month - 1]} {dt.year}, "
        f"{dt.hour:02d}:{dt.minute:02d}:{dt.second:02d} {_zone_label(tzname, dt)}"
    )


def _why(items: list[dict]) -> list[dict]:
    out = []
    for it in items or ():
        if it.get("caution"):
            result = "Caution"
        elif it.get("ok"):
            result = "Holds"
        else:
            result = "Fails"
        row = {
            "result": result,
            "aspect": plain(it.get("dimension") or ""),
            "detail": plain(it.get("detail") or ""),
        }
        text = it.get("text") or ""
        if text:
            row["source"] = text if text == "popular almanac" else plain(text)
            if row["source"] == "popular almanac":
                row["source"] = "Popular almanac"
        out.append(row)
    return out


def _cancellations(items: list[dict]) -> list[dict]:
    out = []
    for c in items or ():
        out.append(
            {
                "title": plain(c.get("title") or ""),
                "detail": plain(c.get("detail") or ""),
                "cancelled": [
                    plain(f.replace("+", " and "))
                    for f in (c.get("cancelled_factors") or ())
                ],
                "source": str(c.get("source") or ""),
            }
        )
    return out


def _windows(windows: list[dict], tzname: str) -> list[dict]:
    out = []
    for w in windows or ():
        row = {
            "start": display_time(w.get("start_ist") or "", tzname),
            "end": display_time(w.get("end_ist") or "", tzname),
            "start_iso": w.get("start_ist") or "",
            "end_iso": w.get("end_ist") or "",
        }
        pref = [plain(p) for p in (w.get("preferred") or ())]
        if pref:
            row["almanac"] = ", ".join(pref)
        cancs = _cancellations(w.get("cancellations_applied") or [])
        if cancs:
            row["cancellations_applied"] = cancs
        out.append(row)
    return out


def _verdict(v: dict, tzname: str) -> dict:
    row = {
        "status": _VERDICT.get(v.get("status") or "", plain(v.get("status") or "")),
        "at": display_time(v.get("ist") or "", tzname),
        "why": _why(v.get("why") or []),
    }
    cancs = _cancellations(v.get("cancellations_applied") or [])
    if cancs:
        row["cancellations_applied"] = cancs
    return row


def _question_titles(missing: list[str]) -> list[str]:
    cat = pj.buckets().get("question_catalog") or {}
    out = []
    for q in missing or ():
        info = cat.get(q) or {}
        out.append(info.get("title") or plain(q))
    return out


def _people_for(activity: str, birth: dict | None) -> tuple[dict | None, dict]:
    """The configured chart for the doer slot of a chart-reading activity."""
    need = chart_need()[activity]
    reads = need["default_reading"]
    slots = pj.people_for(activity)
    info = {
        "needed": bool(reads),
        "reads": reads,
    }
    if not reads:
        info["used"] = "Not needed: no rule for this activity reads a birth chart"
        return None, info
    slot_ids = [s["id"] for s in slots]
    if birth and slot_ids == ["doer"]:
        info["used"] = "The configured birth chart (the person doing it)"
        chart_in = {k: birth[k] for k in _BIRTH_FIELDS if k in birth}
        return {"doer": chart_in}, info
    labels = [s["label"].lower() for s in slots]
    if len(labels) > 1:
        who = ", ".join(labels[:-1]) + " and " + labels[-1]
    else:
        who = labels[0] if labels else "the person"
    info["used"] = (
        f"Not used: the rules read the birth chart of {who}, which is not in the "
        "configuration. The answer comes from the almanac and the texts alone."
    )
    return None, info


def _cache_key(payload: dict) -> str:
    raw = json.dumps(payload, sort_keys=True, default=repr).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _rules_digest() -> str:
    return str(rc.U.get("inputs_sha256") or rc.U.get("version"))


def activity_entry(
    activity: str,
    place: dict,
    when: datetime.datetime,
    *,
    birth: dict | None,
    months: int,
    masa_system: str,
    cfg: dict,
    use_cache: bool = True,
) -> dict:
    tzname = place.get("timezone") or "Asia/Kolkata"
    people, chart = _people_for(activity, birth)
    key = _cache_key(
        {
            "v": CACHE_VERSION,
            "activity": activity,
            "place": place,
            "when": when.isoformat(),
            "months": months,
            "masa": masa_system,
            "cfg": cfg,
            "people": people,
            "rules": _rules_digest(),
            "buckets": pj.buckets().get("version"),
        }
    )
    path = CACHE_DIR / f"{key}.json"
    if use_cache and path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    r = pandit_scan(
        place,
        activity,
        when=when,
        people=people,
        months=months,
        limit=NEXT_WINDOWS,
        masa_system=masa_system,
        cfg=cfg,
    )
    title = next(
        (a["title"] for a in pj.buckets()["activities"] if a["id"] == activity),
        plain(activity),
    )
    entry = {
        "name": title,
        "verdict": _verdict(r["verdict"], tzname),
        "next_windows": _windows(r["windows"], tzname),
        "birth_chart": chart,
        "searched": f"{months} months from {display_time(r['now_ist'], tzname)}",
    }
    unanswered = _question_titles(r.get("missing_questions") or [])
    if unanswered:
        entry["not_answered"] = unanswered
    rites = r.get("rites") or {}
    if len(rites) > 1:
        entry["rites"] = {
            rite: {
                "name": plain(body.get("label") or rite),
                "verdict": _verdict(body["verdict"], tzname),
                "next_windows": _windows(body.get("windows") or [], tzname),
            }
            for rite, body in rites.items()
        }
    if use_cache:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(entry, ensure_ascii=False), encoding="utf-8")
    return entry


def _entry_job(job: tuple) -> tuple[str, dict]:
    act, place, when, kwargs = job
    return act, activity_entry(act, place, when, **kwargs)


def _parallel_entries(jobs: list, workers: int) -> dict:
    """Run independent activities in fresh worker processes.

    The worker function lives in this module, so workers do not need to
    import the caller's main script. Leaving that script out also lets
    scripts and interactive sessions call the export without a main guard.
    """
    ctx = multiprocessing.get_context("spawn")

    def priority(job):
        act = job[0]
        rites = list(rc.rites(act))
        clauses = sum(len(rc.plan(act, r, True, True).allc) for r in rites)
        # Start the activities with several rites and many clauses first.
        return -(len(rites) * 1000 + clauses + (1000 if act == "vivah" else 0))

    ordered = sorted(jobs, key=priority)
    main = sys.modules.get("__main__")
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as pool:
        try:
            sys.modules["__main__"] = types.ModuleType("__main__")
            futures = [pool.submit(_entry_job, job) for job in ordered]
        finally:
            if main is None:
                sys.modules.pop("__main__", None)
            else:
                sys.modules["__main__"] = main
        return dict(f.result() for f in futures)


def _workers(n_jobs: int) -> int:
    raw = os.environ.get("MUHURTA_ACTIVITY_WORKERS")
    n = int(raw) if raw else (os.cpu_count() or 1)
    return max(1, min(n, n_jobs))


def build_muhurta_activities(
    current: dict,
    birth: dict | None = None,
    *,
    months: int = SCAN_MONTHS,
    masa_system: str = "amanta",
    activities: list[str] | None = None,
    use_cache: bool = True,
) -> dict:
    """Every activity's verdict, next windows and reasons for ``current``.

    ``current`` is the run moment and place (``current_mundane`` in main.py).
    """
    tzname = current.get("timezone") or "Asia/Kolkata"
    tz = ZoneInfo(tzname)
    when = datetime.datetime(
        int(current["year"]),
        int(current["month"]),
        int(current["day"]),
        int(current.get("hour") or 0),
        int(current.get("minute") or 0),
        int(current.get("second") or 0),
        int(current.get("microsecond") or 0),
        tzinfo=tz,
    )
    place = {
        "latitude": float(current["latitude"]),
        "longitude": float(current["longitude"]),
        "altitude": float(current.get("altitude") or 0.0),
        "timezone": tzname,
    }
    cfg = pj.panditji_cfg()
    acts = activities or sorted(rc.U["activities"])
    out = {
        "Moment": {
            "at": display_time(when.isoformat(), tzname),
            "at_iso": when.isoformat(),
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "timezone": tzname,
        },
        "Method": {
            "reading": "Sage-attributed texts first; later digests do not overrule them alone",
            "almanac": "Popular almanac periods (choghadiya, rahu kaal, yamaganda, gulika, dur muhurta, varjyam, abhijit, panchak and bhadra) are applied",
            "cancellations": "Classical vivah dosha cancellations (sage-attributed texts first) are enabled by default",
            "search": f"Up to {months} months ahead; the next {NEXT_WINDOWS} good windows",
            "month_system": plain(masa_system).capitalize(),
        },
        "Activities": {},
    }
    kwargs = {
        "birth": birth,
        "months": months,
        "masa_system": masa_system,
        "cfg": cfg,
        "use_cache": use_cache,
    }
    jobs = [(act, place, when, kwargs) for act in acts]
    workers = _workers(len(jobs))
    if multiprocessing.current_process().daemon:
        workers = 1
    if workers == 1:
        results = dict(map(_entry_job, jobs))
    else:
        # Each activity's search is independent; run them side by side. Fresh
        # worker processes ("spawn"): a forked copy of a parent that holds
        # library locks can hang.
        results = _parallel_entries(jobs, workers)
    for act in acts:
        out["Activities"][act] = results[act]
    out["Summary"] = {
        "activities": len(acts),
        "doable_now": sum(
            1 for a in out["Activities"].values() if a["verdict"]["status"] == "Doable"
        ),
        "doable_with_a_caution_now": sum(
            1
            for a in out["Activities"].values()
            if a["verdict"]["status"] == "Doable with a caution"
        ),
        "not_doable_now": sum(
            1
            for a in out["Activities"].values()
            if a["verdict"]["status"] == "Not doable"
        ),
        "birth_chart_read_by": sum(
            1 for a in out["Activities"].values() if a["birth_chart"]["needed"]
        ),
    }
    return out


__all__ = ["build_muhurta_activities", "activity_entry", "display_time", "plain"]
