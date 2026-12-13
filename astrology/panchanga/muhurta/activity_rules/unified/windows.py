"""Concrete time windows for every activity from the unified classifier.

``scan(place, start_date, days, ...)`` builds the sky timelines once
(``sky.Sky``), cuts the range at every transition an activity's clauses can
see, evaluates the activity's merged gate pipeline once per segment (facts
are constant inside a segment) and merges neighbouring segments with the
same outcome into windows: ``[start, end)`` Julian days (UT) with grade,
reasons, conditions and the rite / day-count reading they belong to.
Times are formatted only for display (``fmt_local``).
"""

from __future__ import annotations

import datetime
from fractions import Fraction

from astronomy.sun_times import _jd_ut_to_datetime

from . import classifier as uc
from .exact import lt_part
from .sky import Sky

NAK = [
    "Ashvini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "PurvaPhalguni",
    "UttaraPhalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "PurvaAshadha",
    "UttaraAshadha",
    "Shravana",
    "Dhanishtha",
    "Shatabhisha",
    "PurvaBhadrapada",
    "UttaraBhadrapada",
    "Revati",
]
SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]
VARA = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MASA = [
    "Chaitra",
    "Vaishakha",
    "Jyeshtha",
    "Ashadha",
    "Shravana",
    "Bhadrapada",
    "Ashvina",
    "Kartika",
    "Margashirsha",
    "Pausha",
    "Magha",
    "Phalguna",
]
RITU = ["Vasanta", "Grishma", "Varsha", "Sharad", "Hemanta", "Shishira"]
# sidereal Sun sign -> ritu (repo RITU_MONTH_MAPPING)
RITU_OF_SIGN = [0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 0]
YOGA = [
    "Vishkambha",
    "Priti",
    "Ayushman",
    "Saubhagya",
    "Shobhana",
    "Atiganda",
    "Sukarma",
    "Dhriti",
    "Shula",
    "Ganda",
    "Vriddhi",
    "Dhruva",
    "Vyaghata",
    "Harshana",
    "Vajra",
    "Siddhi",
    "Vyatipata",
    "Variyan",
    "Parigha",
    "Shiva",
    "Siddha",
    "Sadhya",
    "Shubha",
    "Shukla",
    "Brahma",
    "Indra",
    "Vaidhriti",
]
CHARA = ["Bava", "Balava", "Kaulava", "Taitila", "Gara", "Vanija", "Vishti"]
STHIRA = {1: "Kimstughna", 58: "Shakuni", 59: "Chatushpada", 60: "Naga"}
STATUS_RANK = {"doable": 0, "contested": 1, "not_now": 2}
GRADE_RANK = {"A": 0, "B": 1, "C": 2, None: 3}

KINDS_OF_FIELD = {
    "nak": {"pada"},
    "nq": {"pada"},
    "panchaka": {"pada"},
    "tord": {"tithi"},
    "tnum": {"tithi"},
    "ama": {"tithi"},
    "pur": {"tithi"},
    "paksha": {"tithi"},
    "sankranti": {"sun", "sun_events"},
    "vara": {"sun_events"},
    "masa": {"month"},
    "adhika": {"month"},
    "hari": {"month", "tithi"},
    "yoga": {"yoga"},
    "yghat": {"yoga", "yoga_parts"},
    "yfrac": {"yoga", "yoga_parts"},
    "karana": {"karana"},
    "lagna": {"lagna"},
    "nav": {"navamsha"},
    "ayana": {"sun"},
    "ritu": {"sun"},
    "sun": {"sun"},
    "jup": {"jup"},
    "day": {"sun_events"},
    "night": {"sun_events"},
    "forenoon": {"day_parts"},
    "afternoon": {"day_parts"},
    "abhijit": {"day_parts"},
    "bday": {"sun_events"},
    "bel": {"sun_events"},
    "tdep": {"sun_events"},
    "tret": {"sun_events"},
}


def _fields(ast, out):
    t = ast[0]
    if t in ("and", "or"):
        for a in ast[1]:
            _fields(a, out)
    elif t == "not":
        _fields(ast[1], out)
    elif t in ("in", "flag"):
        out.add(ast[1])
    elif t in ("yghat", "yfrac"):
        out.add(t)


def plan_kinds(p: uc.Plan) -> set[str]:
    fs: set[str] = set()
    for c in p.clauses.values():
        _fields(c["ast"], fs)
    kinds: set[str] = set()
    for f in fs:
        kinds |= KINDS_OF_FIELD.get(f, set())
    return kinds


def karana_name(n: int) -> str:
    return STHIRA[n] if n in STHIRA else CHARA[(n - 2) % 7]


def facts_at(sky: Sky, s: float, masa_system: str) -> dict:
    k = Sky.at(sky.karana, s)
    tnum = (k + 1) // 2
    pada = Sky.at(sky.pada, s)
    yi = _idx(sky.yoga, s)
    yoga_start = sky.yoga[yi][0]
    yoga_end = sky.yoga[yi + 1][0] if yi + 1 < len(sky.yoga) else sky.pad[1]
    am, pm_idx, adhika = Sky.at(sky.month, s)
    sun_sign = Sky.at(sky.sun_sign, s)
    rise, sset, nxt, civil = sky.day_of(s)
    sun_at_rise = Sky.at(sky.sun_sign, rise)
    sun_at_next = Sky.at(sky.sun_sign, nxt) if nxt is not None else sun_at_rise
    is_day = s < sset
    # exact: s < rise + (sset - rise) * n/d (see exact.py)
    first_half = lt_part(s, rise, sset, 1, 2)
    if adhika:
        hari = am in (4, 5, 6, 7)
    else:
        hari = (am == 3 and tnum >= 11) or am in (4, 5, 6) or (am == 7 and tnum <= 10)
    f = {
        "s": s,
        "tnum": tnum,
        "tord": (tnum - 1) % 15 + 1,
        "paksha": "Shukla" if tnum <= 15 else "Krishna",
        "ama": tnum == 30,
        "pur": tnum == 15,
        "karana": karana_name(k),
        "nak": NAK[pada // 4],
        "nq": f"{NAK[pada // 4]}:{pada % 4 + 1}",
        "panchaka": pada >= 90,
        "yoga": YOGA[sky.yoga[yi][1]],
        "yoga_start": yoga_start,
        "yoga_end": yoga_end,
        "masa": MASA[am if masa_system == "amanta" else pm_idx],
        "adhika": adhika,
        "hari": hari,
        "sun": SIGNS[sun_sign],
        "ayana": "Dakshinayana" if 3 <= sun_sign <= 8 else "Uttarayana",
        "ritu": RITU[RITU_OF_SIGN[sun_sign]],
        "jup": SIGNS[Sky.at(sky.jup_sign, s)],
        "vara": VARA[(datetime.date(*civil).weekday() + 1) % 7],
        "sankranti": sun_at_rise != sun_at_next,
        "day": is_day,
        "night": not is_day,
        "forenoon": is_day and first_half,
        "afternoon": is_day and not first_half,
        "abhijit": not lt_part(s, rise, sset, 7, 15) and lt_part(s, rise, sset, 8, 15),
        "civil": civil,
    }
    if sky.asc is not None:
        nav = Sky.at(sky.asc, s)
        f["lagna"] = SIGNS[nav // 9]
        f["nav"] = SIGNS[nav % 12]
    return f


def _idx(tl, jd):
    lo, hi = 0, len(tl)
    while lo < hi:
        mid = (lo + hi) // 2
        if tl[mid][0] <= jd:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1


def _days(a, b) -> int:
    return (datetime.date(*a) - datetime.date(*b)).days


def personal_ctx(personal: dict, civil, reading: str | None) -> dict:
    """Facts about the person for the sunrise-day ``civil`` (local date)."""
    ctx: dict = {}
    if personal.get("pregnancy_month") is not None:
        ctx["pm"] = int(personal["pregnancy_month"])
    if personal.get("pregnancy_first") is not None:
        ctx["first"] = bool(personal["pregnancy_first"])
    if personal.get("direction"):
        ctx["dir"] = personal["direction"]
    add = {"A": 1, "B": 0}.get(reading)
    if personal.get("birth_date"):
        diff = _days(civil, personal["birth_date"])
        ctx["bel"] = diff
        if add is not None:
            ctx["bday"] = diff + add
    if add is not None and personal.get("departure_date"):
        ctx["tdep"] = _days(civil, personal["departure_date"]) + add
    if add is not None and personal.get("return_date"):
        ctx["tret"] = _days(civil, personal["return_date"]) + add
    return ctx


def readings_for(p: uc.Plan, personal: dict) -> list:
    if p.day_count and any(
        personal.get(k) for k in ("birth_date", "departure_date", "return_date")
    ):
        return ["A", "B"]
    return [None]


def _key(v):
    return (v["status"], v["grade"], tuple(v["conditions"]))


def _ratio_lt(a, b):
    """a=(t,f) has a smaller support share than b."""
    return a[0] * (b[0] + b[1]) < b[0] * (a[0] + a[1])


def segments(sky: Sky, kinds: set[str]) -> list[tuple[float, float]]:
    cuts = [sky.start_jd] + sky.boundaries(kinds) + [sky.end_jd]
    return [(cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1)]


class Scanner:
    def __init__(
        self, sky: Sky, masa_system: str = "amanta", personal: dict | None = None
    ):
        self.sky = sky
        self.masa_system = masa_system
        self.personal = personal or {}
        self._facts: dict[float, dict] = {}

    def facts(self, s: float) -> dict:
        f = self._facts.get(s)
        if f is None:
            f = facts_at(self.sky, s, self.masa_system)
            self._facts[s] = f
        return f

    def windows(self, act: str, rite: str, reading) -> list[dict]:
        p = uc.plan(act, rite)
        out: list[dict] = []
        for a, b in segments(
            self.sky, plan_kinds(p) | {"karana", "yoga", "yoga_parts"}
        ):
            f = self.facts(a)
            v = uc.verdict(p, f, personal_ctx(self.personal, f["civil"], reading))
            k = _key(v)
            sc = (v["agree"], v["dissent"])
            if out and out[-1]["_key"] == k and out[-1]["end"] == a:
                w = out[-1]
                w["end"] = b
                w["true"] = sorted(set(w["true"]) | set(v["true"]))
                if _ratio_lt(sc, w["_score"]):
                    w["_score"] = sc
                for x in v["vetoes"]:
                    if x not in w["vetoes"]:
                        w["vetoes"].append(x)
                for x in v["contested"]:
                    if x not in w["contested"]:
                        w["contested"].append(x)
                continue
            out.append(
                {
                    "start": a,
                    "end": b,
                    "status": v["status"],
                    "grade": v["grade"],
                    "conditions": v["conditions"],
                    "true": sorted(v["true"]),
                    "vetoes": list(v["vetoes"]),
                    "contested": list(v["contested"]),
                    "fail_factors": v["fail_factors"],
                    "dissent_ids": v["dissent_ids"],
                    "rite": rite,
                    "reading": reading,
                    "_key": k,
                    "_score": sc,
                }
            )
        for w in out:
            w["support"] = list(w.pop("_score"))
            del w["_key"]
        return out

    def activity(self, act: str) -> dict:
        """All windows of every rite / reading of an activity, sorted by start."""
        res = []
        for rite in uc.rites(act):
            p = uc.plan(act, rite)
            for reading in readings_for(p, self.personal):
                res.extend(self.windows(act, rite, reading))
        res.sort(
            key=lambda w: (
                w["start"],
                STATUS_RANK[w["status"]],
                GRADE_RANK[w["grade"]],
                w["rite"],
                w["reading"] or "",
            )
        )
        return {"activity": act, "windows": res}

    def at(self, act: str, jd: float) -> dict:
        """Best verdict over rites / readings for the instant ``jd``."""
        best = None
        for rite in uc.rites(act):
            p = uc.plan(act, rite)
            cuts = [self.sky.start_jd] + self.sky.boundaries(
                plan_kinds(p) | {"karana", "yoga", "yoga_parts"}
            )
            s = cuts[_bisect_floats(cuts, jd)]
            f = self.facts(s)
            for reading in readings_for(p, self.personal):
                v = uc.verdict(p, f, personal_ctx(self.personal, f["civil"], reading))
                v = dict(v, rite=rite, reading=reading)
                if best is None or _rank(v) < _rank(best):
                    best = v
        return best


def _rank(v):
    return (
        STATUS_RANK[v["status"]],
        GRADE_RANK[v["grade"]],
        len(v["conditions"]),
        -len(v["true"]),
    )


def _bisect_floats(xs, x):
    lo, hi = 0, len(xs)
    while lo < hi:
        mid = (lo + hi) // 2
        if xs[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1


def best_upcoming(windows: list[dict], limit: int = 5) -> list[dict]:
    ok = [w for w in windows if w["status"] == "doable"]

    def score(w):
        t, f = w["support"]
        # exact share t/(t+f) (0 when nothing was said): sort key -share
        share = Fraction(t, t + f) if t + f else Fraction(0)
        return (
            len(w["conditions"]) > 0,
            GRADE_RANK[w["grade"]],
            -share,
            -(w["end"] - w["start"]),
            w["start"],
        )

    return sorted(ok, key=score)[:limit]


def fmt_local(sky: Sky, jd: float) -> str:
    return _jd_ut_to_datetime(jd, sky.tz).isoformat()


def scan(
    place: dict,
    start_date: datetime.date,
    days: int,
    masa_system: str = "amanta",
    personal: dict | None = None,
    activities=None,
) -> dict:
    sky = Sky(place, start_date, days)
    sc = Scanner(sky, masa_system, personal)
    acts = activities or uc.ACTIVITIES
    return {"sky": sky, "scanner": sc, "activities": {a: sc.activity(a) for a in acts}}
