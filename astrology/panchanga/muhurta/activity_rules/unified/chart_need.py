"""Which activities read a person's birth chart.

An activity needs a chart only when at least one of its clauses reads a
value derived from a person's birth date, time or place: the birth
nakshatra, Moon sign, tithi or lunar month, the birthday, days or months
since birth, the year of life, tara or chandra counts from the birth star
or sign, or the sex taken from the profile. Clauses of a variant option
that the default (sage texts first) selection does not pick are counted
separately, so callers can see both the default reading and every reading.
"""

from __future__ import annotations

import functools

from . import panditji as pj
from . import rule_classifier as rc

# Caller fields derived from a person's birth details.
CHART_FIELDS = frozenset(
    {
        "am",
        "amo",
        "ams",
        "bday",
        "bel",
        "birth.one_month_elapsed",
        "birth.one_year_elapsed",
        "birth.sutaka_ended",
        "child.day_of_month_ordinal",
        "child.fortnight_ordinal",
        "child.over_five_years",
        "child.sex",
        "couple.moon_sign_distance",
        "subject.sex",
        "wearer.sex",
    }
)

_JANMA_LABEL = {
    "nak": "Birth nakshatra",
    "masa": "Birth month (lunar)",
    "tithi": "Birth tithi",
    "rashi": "Birth Moon sign",
    "day": "Birthday",
}
_OFFSET_LABEL = {
    "rashi": "Moon sign counted from the birth Moon sign",
    "tara": "Nakshatra counted from the birth nakshatra (tara)",
}
_YEAR_LABEL = {
    "girl": "Year of life of the bride",
    "groom": "Year of life of the groom",
    "subject": "Year of life of the person",
}


def _is_chart_field(name: str) -> bool:
    return (
        name in CHART_FIELDS
        or name.startswith("janma.")
        or name.endswith(".year_ordinal_from_birth")
    )


def chart_uses(ast, out: set | None = None) -> set:
    """Plain labels of every birth-chart value a clause condition reads."""
    out = set() if out is None else out
    if isinstance(ast, str):
        ast = [ast]
    if not isinstance(ast, list) or not ast:
        return out
    t = ast[0]
    if t in ("and", "or"):
        for a in ast[1]:
            chart_uses(a, out)
    elif t == "not":
        chart_uses(ast[1], out)
    elif t == "switch":
        chart_uses(ast[2], out)
        chart_uses(ast[3], out)
    elif t in ("in", "cmp", "par") and isinstance(ast[1], str):
        if _is_chart_field(ast[1]):
            info = pj.buckets()["fields"].get(ast[1]) or {}
            label = info.get("label")
            if ast[1] in ("bday", "bel"):
                label = "Days since the birth"
            out.add(label or ast[1])
    elif t == "dc" and ast[1] == "birth":
        out.add("Days since the birth")
    elif t == "yr":
        out.add(_YEAR_LABEL.get(ast[1], "Year of life"))
    elif t == "janma":
        out.add(_JANMA_LABEL[ast[1]])
    elif t == "joff":
        out.add(_OFFSET_LABEL[ast[1]])
    return out


def _variant_of(clause: dict, member: dict):
    v = clause.get("variant") or {}
    if v.get("group"):
        return v.get("group"), v.get("option")
    return member.get(clause["id"])


@functools.cache
def chart_need() -> dict[str, dict]:
    """Per activity: chart labels read under the default reading and under any reading."""
    sel = pj.default_variant_selection()
    member = {}
    for g in rc.U["groups"]:
        for o in g["options"]:
            for cid in o.get("member_clause_ids") or ():
                member[cid] = (g["id"], o["id"])
    out: dict[str, dict] = {}
    for act, blk in rc.U["activities"].items():
        default_uses: set = set()
        any_uses: set = set()
        default_clauses = 0
        any_clauses = 0
        for c in blk["clauses"]:
            uses = chart_uses(c.get("ast"))
            if not uses:
                continue
            any_uses |= uses
            any_clauses += 1
            g = _variant_of(c, member)
            if g and g[0] in sel and sel[g[0]] != g[1]:
                continue
            default_uses |= uses
            default_clauses += 1
        out[act] = {
            "default_reading": sorted(default_uses),
            "default_reading_clause_count": default_clauses,
            "any_reading": sorted(any_uses),
            "any_reading_clause_count": any_clauses,
        }
    return out


def needs_chart(activity: str) -> bool:
    """True when the default reading of the activity reads a birth chart."""
    return bool(chart_need()[activity]["default_reading"])


__all__ = ["CHART_FIELDS", "chart_need", "chart_uses", "needs_chart"]
