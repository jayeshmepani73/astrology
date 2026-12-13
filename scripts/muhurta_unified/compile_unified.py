"""Compile the unified muhurta activity classifier.

Inputs (all in this repository):

* ``scripts/muhurta_unified/dsl/u_formal_*.txt`` - the hand formalization of
  every gating record that the spec left NOT_FORMALIZED (one line per record
  or per clause of a record: ``ID EFFECT EXPR [@rite=x] [@first] # note``);
* the vendored spec corpus ``activity_rules/data/normalized_corpus.json``
  (record text, citation, quote, support tier, spec model) and
  ``definitions.json`` (class definitions; the unified classifier takes the
  union of every USABLE classical definition of a class).

Output: ``activity_rules/unified/data/unified_classifier.json`` - for each of
the 59 activities the merged clause list (explicit and implicit records), the
rites evaluated, the excluded records with their reason and the "also check"
notes for factors that cannot be computed from the sky alone.

Run: ``venv/bin/python scripts/muhurta_unified/compile_unified.py``.
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "astrology/panchanga/muhurta/activity_rules/data"
OUT = (
    ROOT
    / "astrology/panchanga/muhurta/activity_rules/unified/data/unified_classifier.json"
)
DSL_DIR = Path(__file__).resolve().parent / "dsl"

VERSION = "UC-1.0.0"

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
VARA = {
    "Sun": "Sunday",
    "Mon": "Monday",
    "Tue": "Tuesday",
    "Wed": "Wednesday",
    "Thu": "Thursday",
    "Fri": "Friday",
    "Sat": "Saturday",
}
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
KARANA = [
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Gara",
    "Vanija",
    "Vishti",
    "Shakuni",
    "Chatushpada",
    "Naga",
    "Kimstughna",
]

# Main rites per activity: scope.stage values of the spec that are the
# activity itself.  Stages not listed (sub-steps, gifts, remedies, special
# cases such as re-betrothal after a death) are excluded with a reason.
RITES: dict[str, dict[str, dict]] = {
    "sagai_vagdana": {
        "vagdana": {
            "label": "Betrothal (vagdana / kanya-varana)",
            "stages": ["vagdana", "kanya_varana", "kanya_samvarana"],
        },
        "vara_varana": {
            "label": "Choosing the groom (vara-varana)",
            "stages": ["vara_varana"],
        },
        "varana_wooing": {
            "label": "Sending the wooers (Vedic varana)",
            "stages": ["varana_wooing"],
        },
    },
    "vivah": {
        "marriage": {"label": "Marriage", "stages": ["marriage", "kanyapradana"]}
    },
    "simantonnayana": {"simanta": {"label": "Simanta", "stages": ["simanta"]}},
    "chhathi_shashthi_puja": {
        "shashthi": {
            "label": "Sixth-day / sixth-night rite",
            "stages": [
                "neonatal_shashthi",
                "sixth_night_protection",
                "seventh_day_vighnesha_protection",
            ],
        }
    },
    "griha_pravesh_new": {
        "new_house_entry": {
            "label": "Entering a new house",
            "stages": ["new_house_entry"],
        }
    },
    "griha_pravesh_old": {
        "old_house": {
            "label": "Entering an old / rebuilt house",
            "stages": ["old_or_emergency_entry", "rebuilt_old_house", "dvandva_entry"],
        }
    },
    "griha_pravesh_after_travel": {
        "return_entry": {
            "label": "Entering home after a journey",
            "stages": ["sapurva_return_entry", "entry"],
        }
    },
    "travel": {"departure": {"label": "Departure", "stages": ["departure"]}},
    "contracts": {
        "alliance": {
            "label": "Alliance / friendship pact",
            "stages": ["sandhana_friendship_alliance"],
        },
        "purchase": {"label": "Purchase agreement", "stages": ["generic_purchase"]},
        "selling": {"label": "Selling for profit", "stages": ["selling_for_profit"]},
    },
    "loans": {
        "lend": {"label": "Lending", "stages": []},
        "borrow": {"label": "Borrowing", "stages": []},
    },
    "cattle_trade": {
        "buy": {"label": "Buying cattle", "stages": []},
        "sell": {"label": "Selling cattle", "stages": []},
    },
    "upakarma": {
        "rig": {"label": "Rigvedins", "stages": []},
        "yajur": {"label": "Yajurvedins", "stages": []},
        "sama": {"label": "Samavedins", "stages": []},
    },
}
DEFAULT_RITE = {"main": {"label": "", "stages": []}}

MODERN_TEXT_TYPES = {
    "modern_compilation",
    "modern_custom_note",
    "regional_press_custom_documentation",
    "regional_encyclopedic_custom_documentation",
}
NARRATIVE_TEXT_TYPES = {"itihasa_narrative", "kavya_narrative_not_prescriptive"}

# Fields of the spec models that describe the person or the occasion.
PERSONAL_FIELDS = {
    "pregnancy.month_ordinal": "pm",
    "pregnancy.is_first": "first",
    "birth.day_ordinal": "bday",
    "travel.direction": "dir",
    "travel.day_ordinal_from_previous_departure": "tdep",
    "travel.day_ordinal_from_return_entry": "tret",
}
# Occasion flags: the spec reads them from the caller; the unified classifier
# evaluates the ordinary case (the special circumstance is absent).
ABSENT_PREFIXES = (
    "circumstance.",
    "ritual.",
    "rite.",
    "remedy.",
    "custom.",
    "gift.",
    "simanta.performed",
    "entry.is_urgent",
    "girl.is_praudha",
    "travel.is_",
    "pregnancy.quickening",
    "pregnancy.delivered",
)
UNDEF_FIELDS = {
    "godhuli.active": "godhuli, the cow-dust time at dusk",
    "lagna.category": "lagna category (caller-declared in the spec)",
    "panchaka.remainder": "arithmetic panchaka (modern)",
}
SKY_FIELDS = {
    "nakshatra.name": "nak",
    "vara": "vara",
    "tithi.ordinal": "tord",
    "paksha": "paksha",
    "masa.name": "masa",
    "ayana": "ayana",
    "ritu": "ritu",
    "yoga.name": "yoga",
    "karana.name": "karana",
    "lagna.sign": "lagna",
    "navamsha.sign": "nav",
    "sun.sign": "sun",
}
FLAG_FIELDS = {
    "tithi.is_amavasya": "ama",
    "tithi.is_purnima": "pur",
    "abhijit.active": "abhijit",
    "day.is_surya_sankranti": "sankranti",
}

FAMILY = {
    "nak": "nakshatra",
    "nq": "nakshatra",
    "panchaka": "nakshatra",
    "tord": "tithi",
    "tnum": "tithi",
    "ama": "tithi",
    "pur": "tithi",
    "sankranti": "tithi",
    "paksha": "paksha",
    "vara": "vara",
    "masa": "masa",
    "adhika": "adhika",
    "hari": "hari",
    "yoga": "yoga",
    "yghat": "yoga",
    "yfrac": "yoga",
    "karana": "karana",
    "lagna": "lagna",
    "nav": "navamsha",
    "ayana": "ayana",
    "ritu": "ritu",
    "sun": "sun_sign",
    "jup": "jupiter",
    "day": "time",
    "night": "time",
    "forenoon": "time",
    "afternoon": "time",
    "abhijit": "time",
    "pm": "pregnancy",
    "first": "pregnancy",
    "bday": "birth_day",
    "bel": "birth_day",
    "tdep": "journey_day",
    "tret": "journey_day",
    "dir": "direction",
    "cond": "condition",
    "undef": "undefined",
    "true": "any",
}
PERSONAL_FAMILIES = {"pregnancy", "birth_day", "journey_day", "direction", "condition"}
PANCHANGA_FAMILIES = {"nakshatra", "tithi", "paksha", "vara", "yoga", "karana"}


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


CORPUS = load("normalized_corpus.json")
REC = {r["id"]: r for r in CORPUS["records"]}
DEFS = load("definitions.json")


def _class_union(prefix: str) -> list:
    out: list = []
    for d in DEFS["definitions"]:
        if d["id"].startswith(prefix) and d.get("status") == "USABLE":
            for m in d.get("members") or []:
                if m not in out:
                    out.append(m)
    return out


def _sorted_naks(xs):
    return sorted(set(xs), key=NAK.index)


STAR_CLASS = {
    c: _sorted_naks(_class_union(f"DEF-STAR-{c.upper()}-"))
    for c in ("dhruva", "chara", "ugra", "mishra", "kshipra", "mridu", "tikshna")
}
SIGN_CLASS = {
    "fixed": _class_union("DEF-SIGN-STHIRA_SIGN-"),
    "movable": _class_union("DEF-SIGN-CHARA_SIGN-"),
    "dual": _class_union("DEF-SIGN-UBHAYA_SIGN-"),
    "male_sign": _class_union("DEF-SIGN-MALE_SIGN-"),
}
MACROS: dict[str, list] = {
    "purva3": ["PurvaPhalguni", "PurvaAshadha", "PurvaBhadrapada"],
    "uttara3": ["UttaraPhalguni", "UttaraAshadha", "UttaraBhadrapada"],
    **STAR_CLASS,
    **SIGN_CLASS,
    # Muhurta Chintamani 6 marriage stars (VIVAH-001 list with the Uttaras).
    "vivah_mc": [
        "Mrigashira",
        "Hasta",
        "Mula",
        "Anuradha",
        "Magha",
        "Rohini",
        "Revati",
        "UttaraPhalguni",
        "UttaraAshadha",
        "UttaraBhadrapada",
        "Swati",
    ],
    "vivah_months": [
        "Magha",
        "Phalguna",
        "Vaishakha",
        "Jyeshtha",
        "Kartika",
        "Margashirsha",
    ],
    # Dharmasindhu pumsavana list of "male" stars.
    "male_star": [
        "Pushya",
        "Shravana",
        "Hasta",
        "Punarvasu",
        "Mrigashira",
        "Mula",
        "Anuradha",
        "Ashvini",
    ],
    "construction_months": [
        "Margashirsha",
        "Phalguna",
        "Vaishakha",
        "Magha",
        "Shravana",
        "Kartika",
    ],
}
MACROS["construction_stars"] = _sorted_naks(
    STAR_CLASS["dhruva"]
    + STAR_CLASS["mridu"]
    + ["Shatabhisha", "Swati", "Dhanishtha", "Hasta", "Pushya"]
)
MACRO_SOURCES = {
    "purva3": "the three Purvas (names)",
    "uttara3": "the three Uttaras (names)",
    **{
        c: f"union of every USABLE DEF-STAR-{c.upper()}-* definition"
        for c in STAR_CLASS
    },
    "fixed": "union of USABLE DEF-SIGN-STHIRA_SIGN-*",
    "movable": "union of USABLE DEF-SIGN-CHARA_SIGN-*",
    "dual": "union of USABLE DEF-SIGN-UBHAYA_SIGN-*",
    "male_sign": "DEF-SIGN-MALE_SIGN-VM",
    "vivah_mc": "Muhurta Chintamani 6 marriage stars (VIVAH-001)",
    "vivah_months": "marriage months (cross-reference records)",
    "male_star": "Dharmasindhu pumsavana list (cross-source)",
    "construction_months": "Narada Purana / Narada Samhita construction months (BHOOMI-012/021)",
    "upanayana_stars": "Muhurta Chintamani 5.40 (UPANAYANA-004) list",
    "construction_stars": "Muhurta Chintamani BHOOMI-001: dhruva, mridu, Shatabhisha, Swati, Dhanishtha, Hasta, Pushya",
}


def _upanayana_stars():
    # MC 5.40 (UPANAYANA-004), expanded exactly as its own DSL line.
    return _expand("@kshipra,@dhruva,Ashlesha,@chara,Mula,@mridu,@purva3,Ardra", "nak")


GENERAL = [
    {
        "gen": "GEN-VISHTI",
        "rep": "SIMANTONNAYANA-078",
        "effect": "F",
        "ast": ["in", "karana", ["Vishti"]],
    },
    {
        "gen": "GEN-KARANA6",
        "rep": "SIMANTONNAYANA-079",
        "effect": "A",
        "ast": ["in", "karana", KARANA[:6]],
    },
    {
        "gen": "GEN-YOGA-NP",
        "rep": "VIVAH-151",
        "effect": "F",
        "ast": [
            "or",
            [
                ["yfrac", "Parigha", 1, 2],
                ["yghat", "Vishkambha", 3],
                ["yghat", "Vajra", 3],
                ["yghat", "Ganda", 6],
                ["yghat", "Atiganda", 6],
                ["yghat", "Vyaghata", 9],
                ["yghat", "Shula", 5],
            ],
        ],
    },
    {
        "gen": "GEN-YOGA-GARUDA",
        "rep": "VIVAH-177",
        "effect": "F",
        "ast": [
            "or",
            [
                ["yghat", "Vishkambha", 5],
                ["yghat", "Shula", 7],
                ["yghat", "Ganda", 6],
                ["yghat", "Atiganda", 6],
                ["yghat", "Vyaghata", 9],
                ["yghat", "Vajra", 9],
                ["in", "yoga", ["Vyatipata", "Parigha", "Vaidhriti"]],
            ],
        ],
    },
]


# --------------------------------------------------------------------- DSL
def _expand(vals: str, kind: str) -> list:
    out: list = []
    for v in vals.split(","):
        v = v.strip()
        if not v:
            continue
        if v.startswith("@"):
            name = v[1:]
            if name == "upanayana_stars":
                out.extend(_upanayana_stars())
                continue
            if name not in MACROS:
                raise ValueError(f"unknown macro {v}")
            out.extend(MACROS[name])
        else:
            out.append(v)
    seen: list = []
    for x in out:
        if x not in seen:
            seen.append(x)
    return seen


def _atom(tok: str):
    neg = tok.startswith("!")
    if neg:
        tok = tok[1:]
    if "=" in tok:
        k, v = tok.split("=", 1)
        if k == "n":
            vals = _expand(v, "nak")
            for x in vals:
                assert x in NAK, x
            node = ["in", "nak", vals]
        elif k == "nq":
            node = ["in", "nq", v.split(",")]
        elif k in ("t", "ts", "tk"):
            nums = [int(x) for x in v.split(",")]
            if k == "t":
                node = ["in", "tord", nums]
            elif k == "ts":
                node = ["in", "tnum", nums]
            else:
                node = ["in", "tnum", [15 + x for x in nums]]
        elif k == "p":
            node = [
                "in",
                "paksha",
                ["Shukla" if x == "S" else "Krishna" for x in v.split(",")],
            ]
        elif k == "v":
            node = ["in", "vara", [VARA[x] for x in v.split(",")]]
        elif k == "m":
            if v == "*":
                node = ["in", "masa", list(MASA)]
            else:
                vals = _expand(v, "masa")
                for x in vals:
                    assert x in MASA, x
                node = ["in", "masa", vals]
        elif k == "y":
            vals = v.split(",")
            for x in vals:
                assert x in YOGA, x
            node = ["in", "yoga", vals]
        elif k == "yfrac":
            parts = []
            for item in v.split(","):
                name, frac = item.split(":")
                num, den = frac.split("/")
                parts.append(["yfrac", name, int(num), int(den)])
            node = parts[0] if len(parts) == 1 else ["or", parts]
        elif k == "yghat":
            parts = []
            for item in v.split(","):
                name, g = item.split(":")
                parts.append(["yghat", name, int(g)])
            node = parts[0] if len(parts) == 1 else ["or", parts]
        elif k == "k":
            vals = v.split(",")
            for x in vals:
                assert x in KARANA, x
            node = ["in", "karana", vals]
        elif k in ("l", "nav", "sun", "jup"):
            vals = _expand(v, "sign")
            for x in vals:
                assert x in SIGNS, x
            node = ["in", {"l": "lagna"}.get(k, k), vals]
        elif k == "ay":
            node = [
                "in",
                "ayana",
                ["Uttarayana" if x == "U" else "Dakshinayana" for x in v.split(",")],
            ]
        elif k == "r":
            vals = v.split(",")
            for x in vals:
                assert x in RITU, x
            node = ["in", "ritu", vals]
        elif k in ("pm", "bday", "bel", "tdep"):
            node = ["in", k, [int(x) for x in v.split(",")]]
        elif k == "dir":
            node = ["in", "dir", v.split(",")]
        else:
            raise ValueError(f"unknown atom key {k}")
    else:
        if tok == "parva":
            # Union of the USABLE parva definitions (DEF-PARVA-VP / -VVS / -MP):
            # amavasya, purnima, 8th and 14th of either paksha, Sun-sankranti day.
            node = [
                "or",
                [
                    ["flag", "ama"],
                    ["flag", "pur"],
                    ["in", "tord", [8, 14]],
                    ["flag", "sankranti"],
                ],
            ]
        elif tok in (
            "ama",
            "pur",
            "day",
            "night",
            "forenoon",
            "afternoon",
            "abhijit",
            "hari",
            "adhika",
            "panchaka",
            "masa",
        ):
            node = ["flag", tok]
        else:
            raise ValueError(f"unknown atom {tok}")
    return ["not", node] if neg else node


def parse_expr(expr: str):
    expr = expr.strip()
    if expr.startswith("cond:"):
        return ["cond", expr[5:].strip()]
    ors = []
    for part in expr.split("|"):
        ands = [_atom(t) for t in part.split("&") if t.strip()]
        ors.append(ands[0] if len(ands) == 1 else ["and", ands])
    return ors[0] if len(ors) == 1 else ["or", ors]


def read_dsl():
    lines = []
    for f in sorted(DSL_DIR.glob("u_formal_*.txt")):
        for raw in f.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            note = ""
            if " #" in s:
                s, note = s.split(" #", 1)
                note = note.strip()
            parts = s.split(None, 2)
            cid, eff = parts[0], parts[1]
            rest = parts[2] if len(parts) > 2 else ""
            rite = None
            first = False
            m = re.search(r"@rite=(\w+)", rest)
            if m:
                rite = m.group(1)
                rest = rest.replace(m.group(0), "")
            if "@first" in rest:
                first = True
                rest = rest.replace("@first", "")
            lines.append(
                {
                    "cid": cid,
                    "rid": re.sub(r"[a-z]$", "", cid),
                    "effect": eff,
                    "rest": rest.strip(),
                    "rite": rite,
                    "first": first,
                    "note": note,
                    "file": f.name,
                }
            )
    return lines


# ------------------------------------------------------------ spec models
def conv(p):
    """Spec predicate AST -> unified AST (switches resolved 'on')."""
    op = p["op"]
    if op == "SWITCH":
        return conv(p["if_on"])
    if op == "NOT_STATED":
        return ["undef", p.get("term") or p.get("reason", "")]
    if op in ("ALL", "ANY"):
        return ["and" if op == "ALL" else "or", [conv(a) for a in p["args"]]]
    if op == "NOT":
        return ["not", conv(p["arg"])]
    if op == "MEMBER":
        f, vals = p["field"], p["values"]
        if f in SKY_FIELDS:
            key = SKY_FIELDS[f]
            if key == "tord":
                vals = [int(v) for v in vals]
            return ["in", key, list(vals)]
        if f in FLAG_FIELDS:
            node = ["flag", FLAG_FIELDS[f]]
            if vals == [True]:
                return node
            if vals == [False]:
                return ["not", node]
            return ["true"]
        if f == "time.day_or_night":
            return (
                ["or", [["flag", v] for v in vals]]
                if len(vals) > 1
                else ["flag", vals[0]]
            )
        if f in PERSONAL_FIELDS:
            key = PERSONAL_FIELDS[f]
            if key == "first":
                node = ["flag", "first"]
                return node if vals == [True] else ["not", node]
            return ["in", key, list(vals)]
        if f in UNDEF_FIELDS:
            return ["undef", UNDEF_FIELDS[f]]
        if f.startswith(ABSENT_PREFIXES):
            # the special occasion is absent in the ordinary case
            return ["false"] if True in vals and False not in vals else ["true"]
        if f == "scope.actor":
            # the ordinary householder is not the king the clause names
            return ["false"] if "householder" not in vals else ["true"]
        if f == "scope.performer":
            return ["true"] if "father" in vals else ["false"]
        return ["cond", f"{f} in {', '.join(str(v) for v in vals)}"]
    if op == "CONTAINS" and p["field"] == "time.named_segments":
        v = p["value"] if "value" in p else p["values"][0]
        if v in ("forenoon", "afternoon"):
            return ["flag", v]
        return ["undef", f"named segment {v}"]
    return ["undef", json.dumps(p, ensure_ascii=False)[:120]]


def stages_of(app):
    """Split a spec applicability into (stages or None, extra AST or None, skip reason)."""
    if not app:
        return None, None, None
    if app["op"] == "MEMBER":
        f = app["field"]
        if f == "scope.stage":
            return list(app["values"]), None, None
        if f in ("yoga.namespace", "panchaka.namespace"):
            return None, None, "modern profile namespace"
        if f in ("source.authority_branch", "named_window.source_profile"):
            return None, None, None
        if f == "travel.direction":
            return None, ["in", "dir", list(app["values"])], None
        if f == "travel.named_departure_period":
            v = app["values"][0]
            if v == "abhijit":
                return None, ["flag", "abhijit"], None
            return None, ["undef", f"departure period {v}"], None
        return None, conv(app), None
    if app["op"] == "ALL":
        stages, extra, skip = None, [], None
        for a in app["args"]:
            s, e, k = stages_of(a)
            if k:
                skip = k
            if s is not None:
                stages = s
            if e is not None:
                extra.append(e)
        return (
            stages,
            (["and", extra] if len(extra) > 1 else (extra[0] if extra else None)),
            skip,
        )
    return None, conv(app), None


EFFECT_MAP = {
    "ALLOW": "A",
    "RECOMMEND": "A",
    "QUALIFIED": "A",
    "REQUIRE": "R",
    "FORBID": "F",
}


def fields_of(ast, out=None):
    out = set() if out is None else out
    t = ast[0]
    if t in ("and", "or"):
        for a in ast[1]:
            fields_of(a, out)
    elif t == "not":
        fields_of(ast[1], out)
    elif t == "in":
        out.add(ast[1])
    elif t == "flag":
        out.add(ast[1])
    elif t in ("yghat", "yfrac"):
        out.add(t)
    elif t in ("cond", "undef", "true"):
        out.add(t)
    return out


def simplify(ast):
    t = ast[0]
    if t in ("and", "or"):
        args = [simplify(a) for a in ast[1]]
        if t == "and":
            if any(a == ["false"] for a in args):
                return ["false"]
            args = [a for a in args if a != ["true"]]
            if not args:
                return ["true"]
        else:
            if any(a == ["true"] for a in args):
                return ["true"]
            args = [a for a in args if a != ["false"]]
            if not args:
                return ["false"]
        return args[0] if len(args) == 1 else [t, args]
    if t == "not":
        a = simplify(ast[1])
        if a == ["true"]:
            return ["false"]
        if a == ["false"]:
            return ["true"]
        return ["not", a]
    return ast


PRETTY = {
    "nak": "Nakshatra",
    "nq": "Nakshatra quarter",
    "tord": "Tithi",
    "tnum": "Tithi",
    "paksha": "Paksha",
    "vara": "Weekday",
    "masa": "Month",
    "yoga": "Yoga",
    "karana": "Karana",
    "lagna": "Lagna",
    "nav": "Navamsha",
    "ayana": "Ayana",
    "ritu": "Season",
    "sun": "Sun sign",
    "jup": "Jupiter sign",
    "pm": "Pregnancy month",
    "bday": "Day from birth",
    "bel": "Days after birth",
    "tdep": "Day from the previous departure",
    "tret": "Day from the return entry",
    "dir": "Direction of travel",
}
FLAG_TEXT = {
    "ama": "Amavasya",
    "pur": "Purnima",
    "day": "daytime",
    "night": "night",
    "forenoon": "forenoon",
    "afternoon": "afternoon",
    "abhijit": "Abhijit muhurta",
    "hari": "Vishnu's sleep (Ashadha S11 to Kartika S10)",
    "adhika": "adhika month",
    "panchaka": "panchaka (Dhanishtha second half to Revati)",
    "sankranti": "Sun-sankranti day",
    "first": "first pregnancy",
    "masa": "month faults",
}
SPLIT = {
    "PurvaPhalguni": "Purva Phalguni",
    "UttaraPhalguni": "Uttara Phalguni",
    "PurvaAshadha": "Purva Ashadha",
    "UttaraAshadha": "Uttara Ashadha",
    "PurvaBhadrapada": "Purva Bhadrapada",
    "UttaraBhadrapada": "Uttara Bhadrapada",
}


def _ord(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def describe(ast):
    t = ast[0]
    if t == "and":
        return " and ".join(_paren(a) for a in ast[1])
    if t == "or":
        return " or ".join(_paren(a) for a in ast[1])
    if t == "not":
        return "not " + _paren(ast[1])
    if t == "flag":
        return FLAG_TEXT.get(ast[1], ast[1])
    if t == "yghat":
        return f"first {ast[2]} ghatikas of {ast[1]} yoga"
    if t == "yfrac":
        return f"first {ast[2]}/{ast[3]} of {ast[1]} yoga"
    if t == "cond":
        return _human(ast[1])
    if t == "undef":
        return f"a detail the app does not compute ({_human(ast[1])})"
    if t in ("true", "false"):
        return t
    f, vals = ast[1], ast[2]
    if f == "masa" and len(vals) == 12:
        return "any month"
    if f == "tnum":
        parts = [
            ("Shukla " if v <= 15 else "Krishna ") + str((v - 1) % 15 + 1) for v in vals
        ]
        txt = ", ".join(parts)
        return f"Tithi {txt}"
    if f == "nq":
        txt = ", ".join(
            f"{SPLIT.get(x.split(':')[0], x.split(':')[0])} quarter {x.split(':')[1]}"
            for x in vals
        )
        return f"Nakshatra {txt}"
    if f in ("bday", "tdep", "tret"):
        return f"{PRETTY[f]}: " + " or ".join(_ord(v) for v in vals)
    if f == "bel":
        return "the birth day itself" if vals == [0] else f"{vals} days after birth"
    if f == "pm":
        return "Pregnancy month: " + " or ".join(_ord(v) for v in vals)
    txt = ", ".join(SPLIT.get(str(v), str(v)) for v in vals)
    return f"{PRETTY.get(f, f)} {txt}"


def _words(field):
    return field.replace(".", " ").replace("_", " ")


def _human(text):
    """Plain words for a raw condition: field ids and spec JSON fragments."""
    if text.startswith("{"):
        names = re.findall(r'"(?:field|left|right)": "([^"]+)"', text)
        return ", ".join(dict.fromkeys(_words(n) for n in names)) or "extra condition"
    if text.startswith("named segment "):
        return "the named time " + _words(text[len("named segment ") :])
    m = re.match(r"^([a-z_.]+) in (.*)$", text)
    if m:
        return f"{_words(m.group(1))}: {m.group(2)}"
    return _words(text)


def _paren(a):
    s = describe(a)
    return f"({s})" if a[0] in ("and", "or") else s


def tier_of(rec):
    sc = rec["support_class"]
    if sc in ("DIRECT_ACTIVITY", "LEGACY_ACTIVITY_FILED_UNTAGGED"):
        return "explicit"
    return "implicit"


def meta(rec):
    raw = rec["raw"]
    return {
        "work": rec["work_key"],
        "citation": raw.get("citation") or "",
        "quote": raw.get("quote") or "",
        "interp": raw.get("interpretation") or "",
        "tier": tier_of(rec),
        "support_class": rec["support_class"],
        "factor": rec.get("factor_normalized"),
    }


def main():
    dsl = read_dsl()
    dsl_by_rid = collections.defaultdict(list)
    for d in dsl:
        dsl_by_rid[d["rid"]].append(d)
    acts = sorted({r["activity_id"] for r in CORPUS["records"]})
    out_acts = {}
    totals = collections.Counter()
    for act in acts:
        rites = RITES.get(act, DEFAULT_RITE)
        stage_to_rite = {s: rid for rid, r in rites.items() for s in r["stages"]}
        clauses, excluded, also = [], [], collections.defaultdict(list)
        gen_cites = collections.defaultdict(list)
        for rec in CORPUS["records"]:
            if rec["activity_id"] != act:
                continue
            rid = rec["id"]
            if not rec["active"]:
                continue
            raw = rec["raw"]
            tt = raw.get("text_type")
            model = rec.get("model")
            stages, extra, skip = (None, None, None)
            if model:
                stages, extra, skip = stages_of(model.get("applicability"))

            def exclude(reason, rec=rec, excluded=excluded):
                excluded.append(
                    {
                        "id": rec["id"],
                        "reason": reason,
                        "work": rec["work_key"],
                        "factor": rec.get("factor_normalized"),
                    }
                )
                totals["excluded:" + reason.split(":")[0]] += 1

            if tt in MODERN_TEXT_TYPES:
                exclude("modern profile (not a classical text)")
                continue
            role = rec["role"]
            if role.startswith("NOT_DECIDING"):
                exclude("NOT_DECIDING: pair support unresolved in the spec")
                continue
            if skip:
                exclude(skip)
                continue
            rite_ids = None
            if stages is not None:
                rite_ids = sorted(
                    {stage_to_rite[s] for s in stages if s in stage_to_rite}
                )
                if not rite_ids:
                    exclude(
                        f"stage outside the activity's main rite: {', '.join(stages)}"
                    )
                    continue
            if rid in dsl_by_rid:
                for d in dsl_by_rid[rid]:
                    eff = d["effect"]
                    if eff == "X":
                        if tt in NARRATIVE_TEXT_TYPES or role.startswith("NON_"):
                            exclude(f"not a gating rule: {d['rest']}")
                        else:
                            exclude(f"not computable: {d['rest']}")
                            also[rec.get("factor_normalized") or "other"].append(
                                {
                                    "id": d["cid"],
                                    "text": raw.get("interpretation", "")[:240],
                                    "why": d["rest"],
                                }
                            )
                        continue
                    if eff == "G":
                        gen_cites[d["rest"]].append(d["cid"])
                        totals["clauses:G"] += 1
                        continue
                    ast = parse_expr(d["rest"])
                    if d["first"]:
                        ast = ["and", [ast, ["flag", "first"]]]
                    if extra is not None:
                        ast = ["and", [ast, extra]]
                    ast = simplify(ast)
                    rr = [d["rite"]] if d["rite"] else rite_ids
                    clauses.append(
                        {
                            "id": d["cid"],
                            "record": rid,
                            "effect": eff,
                            "ast": ast,
                            "rites": rr,
                            "origin": "dsl",
                            "note": d["note"],
                            "dsl": d["rest"],
                            **meta(rec),
                        }
                    )
                    totals["clauses:" + eff] += 1
                continue
            if model and role == "GATING_CONDITION" and model.get("predicate"):
                me = model["effect"]
                if me == "CANCEL_GUARD":
                    exclude("cancel guard (no in-profile target)")
                    continue
                ast = conv(model["predicate"])
                if extra is not None:
                    ast = ["and", [ast, extra]]
                ast = simplify(ast)
                if ast in (["false"],):
                    exclude("applies only in a special occasion (absent by default)")
                    continue
                clauses.append(
                    {
                        "id": rid,
                        "record": rid,
                        "effect": EFFECT_MAP[me],
                        "ast": ast,
                        "rites": rite_ids,
                        "origin": "spec_model",
                        "note": "",
                        "dsl": "",
                        **meta(rec),
                    }
                )
                totals["clauses:" + EFFECT_MAP[me]] += 1
                continue
            if role == "GATING_CONDITION":
                bc = rec.get("blocker_code") or "NOT_FORMALIZED"
                exclude(f"not computable: {bc} ({rec.get('factor_normalized')})")
                also[rec.get("factor_normalized") or "other"].append(
                    {"id": rid, "text": raw.get("interpretation", "")[:240], "why": bc}
                )
                continue
            exclude(f"not a gating rule: {role}")
        split = []
        for c in clauses:
            # A prohibition "A or B or C" over different factors is several
            # prohibitions: each disjunct votes on its own factor.
            if c["effect"] == "F" and c["ast"][0] == "or":
                fams = [frozenset(FAMILY[f] for f in fields_of(x)) for x in c["ast"][1]]
                if len(set(fams)) > 1:
                    byfam = {}
                    for x, fm in zip(c["ast"][1], fams, strict=True):
                        byfam.setdefault(fm, []).append(x)
                    for n, (fm, xs) in enumerate(
                        sorted(byfam.items(), key=lambda kv: sorted(kv[0])), 1
                    ):
                        ast = xs[0] if len(xs) == 1 else ["or", xs]
                        split.append(dict(c, id=f"{c['id']}#{n}", ast=ast))
                    continue
            split.append(c)
        clauses = split
        for c in clauses:
            fs = fields_of(c["ast"])
            c["families"] = sorted({FAMILY[f] for f in fs})
            c["text"] = describe(c["ast"])
        out_acts[act] = {
            "rites": {
                k: {"label": v["label"], "stages": v["stages"]}
                for k, v in rites.items()
            },
            "clauses": clauses,
            "general_citations": {k: v for k, v in sorted(gen_cites.items())},
            "excluded": excluded,
            "also_check": {k: v for k, v in sorted(also.items())},
        }
    general = []
    for g in GENERAL:
        rec = REC[g["rep"]]
        general.append(
            {
                "id": g["gen"],
                "record": g["rep"],
                "effect": g["effect"],
                "ast": g["ast"],
                "rites": None,
                "origin": "general",
                "note": "",
                "dsl": "",
                "families": sorted({FAMILY[f] for f in fields_of(g["ast"])}),
                "text": describe(g["ast"]),
                **meta(rec),
            }
        )
    doc = {
        "kind": "muhurta_unified_classifier",
        "version": VERSION,
        "spec_version": load("evaluation_spec.json")["spec_version"],
        "macros": {
            k: {"members": v, "source": MACRO_SOURCES.get(k, "")}
            for k, v in MACROS.items()
        },
        "general": general,
        "activities": out_acts,
        "totals": dict(sorted(totals.items())),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(doc["totals"], indent=1))
    print(
        "activities",
        len(out_acts),
        "clauses",
        sum(len(a["clauses"]) for a in out_acts.values()),
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
