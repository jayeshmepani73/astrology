"""Vendor the supplement unified classifier (8-CORE-1.0.0) into this repo.

Reads the build (``architecture_rules_base/``: ``muhurta_activity_rules_base.json``,
``variants_rules_base.json``, ``ui_text_lists.json``, ``constructs.json``,
``evaluation_spec_rules_base.json``) and writes one self-contained artifact,
``astrology/panchanga/muhurta/activity_rules/unified/data/muhurta_activity_rules_base.json``,
with the input hashes.  Nothing is re-derived: clauses, groups and lists are
copied as built (sorted keys, no floats).

    venv/bin/python scripts/muhurta_unified/build_rules.py [ARCH_DIR]
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import describe_rules as d8  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = Path("/workspace/research/muhurta_activity_rules")
DATA_DIR = ROOT / "astrology/panchanga/muhurta/activity_rules/unified/data"
# RULES-1.0.0 (default) or 8-CORE-1.0.0 (``--core``): role -> input file.
FINAL = "--core" not in sys.argv
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
if FINAL:
    ARCH = Path(_args[0] if _args else RESEARCH / "architecture_rules")
    OUT = DATA_DIR / "muhurta_activity_rules.json"
    NAMES = {
        "unified": "muhurta_activity_rules.json",
        "variants": "variants_rules.json",
        "ui": "ui_text_lists.json",
        "constructs": "constructs_rules.json",
        "spec": "evaluation_spec_rules.json",
        "evaluator": "evaluator_rules.py",
    }
else:
    ARCH = Path(_args[0] if _args else RESEARCH / "architecture_rules_base")
    OUT = DATA_DIR / "muhurta_activity_rules_base.json"
    NAMES = {
        "unified": "muhurta_activity_rules_base.json",
        "variants": "variants_rules_base.json",
        "ui": "ui_text_lists.json",
        "constructs": "constructs.json",
        "spec": "evaluation_spec_rules_base.json",
        "evaluator": "evaluator_rules_base.py",
    }
INPUTS = list(NAMES.values())


def _has_float(o) -> bool:
    if isinstance(o, float):
        return True
    if isinstance(o, dict):
        return any(_has_float(v) for v in o.values())
    if isinstance(o, list):
        return any(_has_float(v) for v in o)
    return False


UC_DATA = (
    Path(__file__).resolve().parents[2]
    / "astrology/panchanga/muhurta/activity_rules/unified/data/unified_classifier.json"
)
# Labels of the rites that only supplement has (UC rites keep their own labels).
RITE_LABELS = {
    "main": "",
    "monthly_shashthi_not_neonatal": "Monthly shashthi worship (not the newborn rite)",
    "vrata_after_diksha": "Vow after the initiation",
    "infant_first_garment": "The infant's first garment",
    "suryavalokana": "Showing the child the Sun",
    "kanyapradana": "Giving away the bride (kanyapradana)",
    "vishnu_bali": "Vishnu-bali",
    "royal_hunt": "Royal hunt",
    "wife_protection_rite": "Rite for the wife's protection",
    "savitri_upadesha": "Teaching the Savitri mantra",
    "groom_goes_to_bride": "The groom sets out to the bride",
}
# Display names of works whose recorded name carries a citation, a typo or
# a research note (the vote key stays the recorded name).
WORK_LABELS = {
    "Asvalayana Grhyasutra1.4.2": "Asvalayana Grhyasutra",
    "BaudhayanaDharmasutra": "Baudhayana Dharmasutra",
    "Jyotirnibandha quoting Narada (work not specified in quotation)": (
        "Jyotirnibandha quoting Narada"
    ),
    "Muhurta Martanda miscellaneous v14 commentary": "Muhurta Martanda (commentary)",
}


def work_label(w: str) -> str:
    return WORK_LABELS.get(w, w)


FAM_WORDS = {
    "*": "every other rule",
    "nakshatra": "the nakshatra",
    "tithi": "the tithi",
    "vara": "the weekday",
    "yoga": "the yoga",
    "karana": "the karana",
    "masa": "the month",
    "adhika": "the adhika month",
    "season": "the season",
    "lagna": "the lagna",
    "time": "the time of day",
    "guru_shukra_asta": "Jupiter or Venus being set",
    "pratishukra": "Venus in front",
    "pratikula": "a recent death in the family",
    "janma": "the birth star or month",
    "asaucha": "ritual impurity",
    "galagraha": "the galagraha tithis",
}


def clause_text(c) -> str:
    """Plain words of one supplement clause."""
    eff = c["effect"]
    if eff == "E":
        what = ", ".join(FAM_WORDS.get(f, d8.words(f)) for f in (c.get("fams") or []))
        cond = d8.describe(c["when"]) if c.get("when") else None
        base = f"no need to check {what or 'the listed faults'}"
        return f"When {cond}: {base}" if cond else base[:1].upper() + base[1:]
    if eff == "W":
        sus = ", ".join(FAM_WORDS.get(f, d8.words(f)) for f in c.get("suspends") or [])
        return f"While {d8.describe(c['ast'])}: no need to check {sus}"
    txt = d8.sentence(c["ast"]) if c.get("ast") is not None else "Always"
    if c.get("applicability") is not None:
        txt += f" (when {d8.describe(c['applicability'])})"
    if c.get("window") == "fallback":
        txt += " (only if the preferred time is impossible)"
    return txt


def main() -> None:
    load = {
        r: json.loads((ARCH / n).read_text(encoding="utf-8"))
        for r, n in NAMES.items()
        if r != "evaluator"
    }
    uni = load["unified"]
    spec = load["spec"]
    evaluator = (ARCH / NAMES["evaluator"]).read_text(encoding="utf-8")
    max_comb = int(
        re.search(r"^MAX_COMBINATIONS\s*=\s*(\d+)", evaluator, re.M).group(1)
    )
    groups = [
        {
            "id": g["id"],
            "activity_ids": g["activity_ids"],
            "scope": g.get("scope"),
            "notes": g.get("notes", []),
            "options": [
                {
                    "id": o["id"],
                    "implicit": bool(o.get("implicit")),
                    "member_clause_ids": o.get("member_clause_ids", []),
                }
                for o in g["options"]
            ],
        }
        for g in load["variants"]["groups"]
    ]
    uc = json.loads(UC_DATA.read_text(encoding="utf-8"))
    acts = {}
    fields_used: set = set()
    activity_fields = {}
    texts = {}
    rite_labels = {}
    for act, a in uni["activities"].items():
        cls = []
        fs_core, fs_ext = set(), set()
        uc_text = {
            x["id"]: x.get("text")
            for x in uc["activities"].get(act, {}).get("clauses", [])
        }
        for c in a["clauses"]:
            c = dict(c)
            # UC clauses read as the UC build words them (display only).
            if uc_text.get(c["id"]):
                c["text"] = uc_text[c["id"]]
            if not c.get("text"):
                c["text"] = clause_text(c)
            c["work_label"] = work_label(c["work"])
            cls.append(c)
            fs = set()
            for k in ("ast", "when", "applicability"):
                d8.fields_of(c.get(k), fs)
            (fs_ext if c.get("extended") else fs_core).update(fs)
        acts[act] = dict(a, clauses=cls)
        fields_used |= fs_core | fs_ext
        order = list(d8.FIELDS)

        def srt(xs, order=order):
            return sorted(xs, key=lambda f: (order.index(f) if f in order else 999, f))

        activity_fields[act] = {"core": srt(fs_core), "extended": srt(fs_ext - fs_core)}
        core = sorted(
            {work_label(c["work"]) for c in a["clauses"] if not c.get("extended")}
        )
        ext = sorted(
            {work_label(c["work"]) for c in a["clauses"] if c.get("extended")}
            - set(core)
        )
        texts[act] = {"core": core, "extended": ext}
        ur = uc["activities"].get(act, {}).get("rites", {})
        rite_labels[act] = {
            r: (
                ur.get(r, {}).get("label") if isinstance(ur, dict) and r in ur else None
            )
            or RITE_LABELS.get(r, d8.words(r).capitalize())
            for r in a["rites"]
        }
    missing = sorted(f for f in fields_used if f not in d8.FIELDS)
    if missing:
        raise SystemExit(f"caller fields without a label: {missing}")
    by_id = {c["id"]: c for a in acts.values() for c in a["clauses"]}
    group_texts = {}
    for g in groups:
        opts = {}
        for o in g["options"]:
            mem = [by_id[i] for i in o["member_clause_ids"] if i in by_id]
            if o["implicit"] or not mem:
                opts[o["id"]] = "not following this rule"
                continue
            works = sorted({work_label(m["work"]) for m in mem})
            opts[o["id"]] = f"{', '.join(works)}: {mem[0]['text']}"
        works = sorted(
            {
                work_label(by_id[i]["work"])
                for o in g["options"]
                for i in o["member_clause_ids"]
                if i in by_id
            }
        )
        group_texts[g["id"]] = {"works": works, "options": opts}
    doc = {
        "kind": "unified_classifier_rules_vendored",
        "version": uni["version"],
        "base": uni["base"],
        "inputs_sha256": {
            n: hashlib.sha256((ARCH / n).read_bytes()).hexdigest() for n in INPUTS
        },
        "switch_flags": spec["switches"]["order"],
        "defaults": {
            "switches": spec["switches"]["default_key"],
            "include_extended_list_texts": spec["switches"][
                "include_extended_list_texts"
            ],
            "variant_selection": {},
        },
        "max_combinations": max_comb,
        "conflicts_register": load["variants"].get("conflicts_register", []),
        "personal_families": uni["personal_families"],
        "stage_aliases": uni["stage_aliases"],
        "macros": uni["macros"],
        "general": uni["general"],
        "activities": acts,
        "caller_field_info": {f: d8.FIELDS[f] for f in sorted(fields_used)},
        "caller_field_groups": d8.GROUPS,
        "activity_fields": activity_fields,
        "contributing_texts": texts,
        "rite_labels": rite_labels,
        "group_texts": group_texts,
        "groups": groups,
        "caller_fields": spec["caller_fields"],
        "events": spec["events"],
        "ui_text_lists": load["ui"]["activities"],
        "constructs": [
            {k: c[k] for k in ("construct", "description", "encoding", "activities")}
            for c in load["constructs"]["constructs"]
        ],
    }
    if _has_float(doc):
        raise SystemExit("float in artifact")
    OUT.write_text(
        json.dumps(
            doc, ensure_ascii=False, sort_keys=True, indent=None, separators=(",", ":")
        )
        + "\n",
        encoding="utf-8",
    )
    n = sum(len(a["clauses"]) for a in doc["activities"].values())
    print(
        f"wrote {OUT.relative_to(ROOT)}: {len(doc['activities'])} activities, {n} clauses, "
        f"{len(groups)} variant groups, {OUT.stat().st_size} bytes"
    )


if __name__ == "__main__":
    main()
