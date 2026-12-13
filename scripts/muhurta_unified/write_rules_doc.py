"""Write docs/Muhurta_Activity_Unified_Classifier.md for the RULES classifier.

RULES-1.0.0 = UC-1.0.0 + the core-29 texts + the extended list (on by
default, note 62). Per activity the doc lists only the texts that give at least
one clause; silent texts, "also check" notes and the older per-text stubs
are archived in docs/internal/ (ui_text_audit.py). The window snapshot is
an exact supplement scan (Bhuj, --days from --start), extended list on.

    PYTHONPATH=. venv/bin/python scripts/muhurta_unified/write_rules_doc.py --start 2026-12-04
"""

from __future__ import annotations

import argparse
import collections
import datetime
import json
from pathlib import Path

from astrology.panchanga.muhurta.activity_rules.unified import rule_classifier as rc
from astrology.panchanga.muhurta.activity_rules.unified import rule_windows as w8

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "Muhurta_Activity_Unified_Classifier.md"
DATA = (
    ROOT
    / "astrology/panchanga/muhurta/activity_rules/unified/data/muhurta_activity_rules.json"
)
SPEC_CORE = (
    ROOT.parent
    / "research/muhurta_activity_rules/architecture_rules_base/SPEC_RULES_BASE.md"
)
SPEC_FINAL = (
    ROOT.parent / "research/muhurta_activity_rules/architecture_rules/SPEC_RULES.md"
)
BHUJ = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata"}
EFFECT = {
    "F": "Forbid",
    "R": "Only these",
    "A": "Good",
    "S": "Support",
    "D": "Default support",
    "E": "Exemption",
    "W": "Suspends",
    "O": "Override",
}
STATUS = {
    "doable": "Doable",
    "contested": "Texts disagree",
    "not_now": "Not now",
    "variant": "Depends on the text you follow",
    "variant_unenumerated": "Depends on the text you follow",
}

HEADER = """# Muhurta Activities — Unified Classifier (supplement) & Textual Specification

This document specifies the **unified per-activity muhurta classifier**
`{version}`: for each of the 59 activities, one merged rule set built from
every classical text that gives a rule on the activity — the UC-1.0.0 build
plus the **core-29** texts and, by default, the **extended list** of later works — and the **exact window scanner** that
turns it into dated, timed answers ("today 5:37 AM – 7:39 AM: vivah doable,
grade B").

Per activity only the texts that give at least one clause are listed. Texts
that say nothing on an activity, "also check" notes and the older per-text
"not stated / not extracted" entries are not shown here or in the app; they
are archived in `docs/internal/Muhurta_UI_Text_Audit.md`.

Implementation:

| Layer | Python (reference) | Dart (nirnay, byte-identical) |
|---|---|---|
| UC compiler → `unified_classifier.json` | `scripts/muhurta_unified/compile_unified.py` | asset `assets/muhurta_unified/unified_classifier.json` |
| supplement FINAL build → `muhurta_activity_rules.json` | `scripts/muhurta_unified/build_rules.py` | asset `assets/muhurta_unified/muhurta_activity_rules.json` |
| Merge / vote / grade / variants | `astrology/panchanga/muhurta/activity_rules/unified/rule_classifier.py` | `lib/astrology/panchanga/muhurta/activity_rules/unified/rule_classifier.dart` |
| Exact comparisons | `…/unified/exact.py` | `…/unified/exact.dart` |
| Sky timelines (exact transitions) | `…/unified/sky.py` | `…/unified/sky.dart` |
| Windows, best upcoming, today-cache | `…/unified/rule_windows.py` | `…/unified/rule_windows.dart`, `lib/ui/astro/muhurta_activities/unified_worker.dart` |

---

## Table of Contents

1. [Scope & Philosophy](#scope--philosophy)
2. [Merge Policy](#merge-policy)
3. [supplement Additions](#supplement-additions)
4. [Your Details (caller inputs)](#your-details-caller-inputs)
5. [Status Codes & Grades](#status-codes--grades)
6. [Exact Arithmetic & Windows](#exact-arithmetic--windows)
7. [Code and Documentation Agreement](#code-and-documentation-agreement)
8. [Output Contract](#output-contract)
9. [Per-Activity Specification](#per-activity-specification)

---

## Scope & Philosophy

* **Text-derived only.** Every gate is a clause formalized from a cited
  classical passage. Modern overlays (choghadiya, rahu kāla, horā, gulika)
  and modern compilations are not used.
* **Only texts that speak.** A text is listed for an activity when it gives
  at least one clause; silent texts neither vote nor appear.
* **Core and extended layers.** The core-29 texts are always on. The
  extended list (later digests and regional works) is on by default
  (note 62). The toggle stays: switch it off to read the core 29 only
  (`include_extended_list_texts`; app: "Also read the extended list of
  texts").
* **Facts only you know are conditions.** Personal facts (varṇa, birth
  order, sex of the child, śākhā, pregnancy month, dates of earlier events,
  a death in the family, Venus's direction …) that are not given make a
  window **"Doable if your details fit"**, never a gap. Given, they settle
  the window.
* **Where texts read a rule differently** (variant groups), every reading is
  evaluated; the result is "Depends on the text you follow" with the
  deciding readings named, until the user picks a reading.
* **Zero rounding in computation.** Boundaries are found by bisection to
  the last representable double; ghaṭikā and part-of-day comparisons and
  the best-window share are exact (rational) near a boundary. Only the
  displayed text is rounded (start up, end down to the minute).

### Mandatory cumulative order

```text
compile (texts → clauses; UC + core-29 + extended list, on by default)
→ suspensions (W) and conditional exemptions (E @when)
→ group clauses by factor, one vote per text per factor
→ override (O: Abhijit for travel)
→ per-factor result (unanimous / majority / tie / fail / unlisted / condition)
→ status (not_now / contested / doable); primary before fallback windows
→ variants: every reading of every variant group (≤ {cap} combinations)
→ grade (A / B / C) and conditions from personal unknowns
→ windows: merge equal consecutive segments; best upcoming
```

---

## Merge Policy

1. **Clause families → factors** (`FACTOR_OF_FAMILY`): month, adhika,
   Hari-śayana, ayana, ṛtu, Sun sign, Jupiter → season; pakṣa → tithi;
   navāṁśa → lagna; nakṣatra (pāda, pañcaka), vāra, yoga (whole, first
   ghaṭikās, first fraction), karaṇa and time of day keep their own. A
   clause's factor key is the sorted set of its factors.
2. **One vote per text per factor**: forbid (an F true, or the value misses
   an R list), allow (in an A or R list, or only other values forbidden),
   unlisted (praises other values only), unknown (a personal fact missing).
3. **Factor result** (a allows, f forbids): `a+f = 0` → condition or
   unlisted; `f = 0`, nothing unlisted → unanimous; `f = 0` with unlisted
   or `a > f` → majority; `a = f` → tie; `a < f` → fail.
4. **Override (O)**: TRAVEL-069 (Abhijit, unless going south) cancels fail
   and tie on purely pañcāṅga factors.
5. **Status**: any fail → not now; else any tie → texts disagree; else
   doable. **Grade**: C if no own factor or any own factor only unlisted;
   A if all own factors unanimous; else B.
6. **General rules** (Viṣṭi; the six movable karaṇas; the Nārada/Parāśara
   and Garuḍa readings of the faulty yoga portions) apply to every
   activity.

---

## supplement Additions

{spec_table}

---

## Your Details (caller inputs)

All optional. The app asks them in words ("Your details" on an activity),
grouped as below; field ids are internal. Missing ones give "Doable if your
details fit". Tithi-based defaults (TB) never gate.

{fields_table}

---

## Status Codes & Grades

| Code | App chip | Meaning |
|---|---|---|
| `doable` + grade A/B, no conditions | **Doable** | The texts that speak allow it (A: all, B: most) |
| `doable` + grade C | **Allowed, not named** | No text forbids it; none names it as good |
| `doable` + conditions | **Doable if your details fit** | Allowed if a fact only you know fits |
| `variant` / `variant_unenumerated` | **Depends on the text you follow** | Readings of a variant group (or the day count, or the year basis) give different results; `variant_statuses` and `deciding_dimensions` name them |
| `contested` | **Texts disagree** | As many texts forbid as allow on some factor |
| `not_now` | **Not now** | A factor fails |

---

## Exact Arithmetic & Windows

* **Ghaṭikā portions** (`start + g/60` day) and **parts of a span**
  (`a + (b−a)·n/d`: forenoon, afternoon, Abhijit, yoga fractions) are
  compared with `lt_sum` / `lt_part`: a double fast path when the value is
  more than 1e-6 day from the boundary, otherwise exact rationals
  (`Fraction` / `PyFraction`). Cut points are the smallest double ≥ the
  exact boundary (`ceil_double`).
* **Best upcoming**: unconditional first, then grade, support share compared
  exactly (`a₁·(a₂+d₂)` vs `a₂·(a₁+d₁)`), length, start.
* **Timelines**: karaṇa, Moon pāda, yoga, Sun sign and Sun nakṣatra (27),
  Jupiter sign and pāda (108), ascendant navāṁśa; each change by bisection
  until the midpoint equals an endpoint.
* **Segment-boundary evaluation**: the classifier is evaluated once per
  segment between consecutive transitions of the elements a plan reads;
  results are memoised by the values read (`PlanScan`). In the app a
  today-cache keyed by date, place and settings (details, extended switch,
  chosen readings) serves repeat opens.
* **Parity**: Python and Dart give byte-identical windows (golden test,
  scenarios with the extended list on and off, purnimanta, London across
  DST, personal facts). Vivah is fully enumerated (10,240 combinations
  with the extended list on, 5,120 off; cap 16,384, note 63).

---

## Code and Documentation Agreement

The rev7 review (CODE_DOC_GAPS) listed 13 places where code and doc
differed. Each is now either fixed in code or written down here as the code
does it:

| # | Topic | Now |
|---|---|---|
| 1 | E clause condition | UC E clauses exempt by presence (as the code does); supplement conditional E use `@when`, evaluated per instant. |
| 2 | When exemption is decided | UC: at plan build; supplement `@when`: per instant, before votes. |
| 3 | Unknown on a non-computable sky clause | Dropped (neither votes nor becomes a condition). Only personal facts become conditions. |
| 4 | Circumstance facts | UC: `circumstance.*` false; supplement: caller facts are personal (unknown → condition). |
| 5 | Several overrides | A later true override wins over an earlier unknown; a non-personal unknown counts as no override. Only travel has an override (one). |
| 6 | "A on time" | Any A whose factor key contains `time` is support (a combined clause loses its vote on its other factor). |
| 7 | Exact boundaries | **Fixed in code**: `lt_sum` / `lt_part` / `ceil_double` / exact share (Python and Dart). |
| 8 | Unlisted only | `a+f = 0` with only unlisted → result `unlisted` (grade C); with nothing → row dropped. |
| 9 | Left-out counts | Verified from the build totals. |
| 10 | Hari-śayana | Amanta Āṣāḍha śukla 11 … Kārtika śukla 10; months 4–7 whole when adhika. |
| 11 | Ṛtu | From the sidereal Sun sign (two signs per ṛtu, Vasanta = Pisces + Aries). |
| 12 | Saṅkrānti day | The sunrise day whose Sun sign differs from the next sunrise's. |
| 13 | Yoga-part cuts | **Fixed in code**: cuts for every ghaṭikā value and fraction the clauses use. |

---

## Output Contract

Per activity (`scanUnifiedRules` in the app, `RuleScanner.activity` / `at` in
Python):

```json
{{
  "now": {{"status": "doable|contested|not_now|variant|variant_unenumerated",
          "grade": "A|B|C|null", "conditions": ["ID", "!ID", "ID|ID"],
          "variant_statuses": ["doable", "not_now"],
          "deciding_dimensions": ["variant:<group>", "reading", "year_basis"],
          "true": ["ID"], "vetoes": ["ID"], "fail_factors": ["nakshatra"],
          "contested": [], "suspended": [], "exempt": [], "rite": "marriage"}},
  "windows": [{{"start": 2461371.98, "end": 2461372.04,
               "start_local": "2026-11-27T11:36:26.…+05:30", "status": "doable",
               "grade": "B", "conditions": [], "rite": "marriage",
               "support": [37, 12]}}],
  "best": [0, 3, 1],
  "blocked": {{"season": 0.71}}
}}
```
"""


def fmt(sky, jd):
    return w8.fmt_local(sky, jd)[:16].replace("T", " ")


def quote(s, n=260):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1] + "…"


def cell(s, n=200):
    return quote(s, n).replace("|", "/")


def spec_table() -> str:
    parts = ["| Id | Decision | Why |", "|---|---|---|"]
    for path, missing in (
        (
            SPEC_CORE,
            "SPEC_RULES_BASE.md (note 32…note 51) not available at build time.",
        ),
        (SPEC_FINAL, "SPEC_RULES.md (note 52…note 63) not available at build time."),
    ):
        if not path.exists():
            parts.append(f"| — | {missing} | — |")
            continue
        parts.extend(
            ln for ln in path.read_text("utf-8").splitlines() if ln.startswith("| J-")
        )
    parts += [
        "",
        "Conflicts VC-01…VC-05 (bath after illness, karnavedha, shaving on",
        "parva, upakarma, bride entry) stay as competing votes, with no",
        "tie-breaker and no merged option.",
    ]
    return "\n".join(parts)


def fields_table(doc) -> str:
    info, groups = doc["caller_field_info"], doc["caller_field_groups"]
    out = []
    for g, glabel in groups.items():
        fs = [(f, v) for f, v in info.items() if v["group"] == g]
        if not fs:
            continue
        out.append(f"**{glabel}**\n")
        out.append("| Question | Answer | Field |")
        out.append("|---|---|---|")
        for f, v in fs:
            kind = v["kind"]
            ans = {
                "bool": "yes / no",
                "int": f"number {v.get('min', '')}–{v.get('max', '')}",
                "date": "date",
            }.get(kind) or ", ".join(list(v.get("options", {}).values())[:8])
            out.append(f"| {cell(v['label'], 90)} | {cell(ans, 90)} | `{f}` |")
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2026-12-04")
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    start = datetime.date.fromisoformat(a.start)
    doc = json.loads(DATA.read_text("utf-8"))
    res = w8.scan(BHUJ, start, a.days)
    sky = res["sky"]
    lines = [
        HEADER.format(
            version=doc["version"],
            cap=doc.get("max_combinations", 4096),
            spec_table=spec_table(),
            fields_table=fields_table(doc),
        )
    ]
    lines.append("\n---\n\n## Per-Activity Specification\n")
    lines.append(
        f"Window snapshot: Bhuj ({BHUJ['latitude']}, {BHUJ['longitude']}), "
        f"{a.days} days from {start.isoformat()}, amanta months, default settings "
        "(extended list on), no personal details; local times IST (to the minute).\n"
    )
    lines.append(
        "| Activity | Texts | Clauses | Doable | If details fit | Depends | Not now share |"
    )
    lines.append("|---|---|---|---|---|---|---|")
    for act in rc.ACTIVITIES:
        ws = res["activities"][act]["windows"]
        tot = sum(w["end"] - w["start"] for w in ws) or 1.0
        nn = sum(w["end"] - w["start"] for w in ws if w["status"] == "not_now")
        core = doc["contributing_texts"][act]["core"]
        ncl = len(doc["activities"][act]["clauses"])
        ncore = sum(
            1 for c in doc["activities"][act]["clauses"] if not c.get("extended")
        )
        ntxt = len(core) + len(doc["contributing_texts"][act]["extended"])
        lines.append(
            f"| [{act}](#{act}) | {ntxt} ({len(core)} core) | {ncl} ({ncore} core) | "
            f"{sum(1 for w in ws if w['status'] == 'doable' and not w['conditions'])} | "
            f"{sum(1 for w in ws if w['status'] == 'doable' and w['conditions'])} | "
            f"{sum(1 for w in ws if w['status'].startswith('variant'))} | {100 * nn / tot:.0f}% |"
        )
    for act in rc.ACTIVITIES:
        A = doc["activities"][act]
        lines.append(f"\n### {act}\n")
        rl = doc["rite_labels"].get(act, {})
        lines.append(
            "**Rites:** "
            + ", ".join(
                f"`{r}`" + (f" ({rl[r]})" if rl.get(r) else "") for r in A["rites"]
            )
            + "\n"
        )
        ct = doc["contributing_texts"][act]
        lines.append(
            f"**Texts that give a rule ({len(ct['core'])}):** {', '.join(ct['core'])}.\n"
        )
        if ct["extended"]:
            lines.append(
                f"**Extended list (switch on, {len(ct['extended'])}):** "
                f"{', '.join(ct['extended'])}.\n"
            )
        flds = doc["activity_fields"][act]
        if flds["core"] or flds["extended"]:
            labels = [doc["caller_field_info"][f]["label"] for f in flds["core"]]
            ext = [doc["caller_field_info"][f]["label"] for f in flds["extended"]]
            lines.append(
                "**Your details read:** "
                + "; ".join(labels)
                + (f" (extended list: {'; '.join(ext)})" if ext else "")
                + ".\n"
            )
        grp = [g for g in doc["groups"] if act in g["activity_ids"]]
        if grp:
            lines.append("**Where the texts differ:**\n")
            for g in grp:
                gt = doc["group_texts"][g["id"]]
                opts = "; ".join(
                    f"`{o}`: {cell(t, 140)}" for o, t in gt["options"].items()
                )
                lines.append(f"* {', '.join(gt['works']) or g['id']} — {opts}")
            lines.append("")
        lines.append("#### Rules by text\n")
        lines.append("| Text | Effect | Rule | Source | Layer |")
        lines.append("|---|---|---|---|---|")
        by_work = collections.defaultdict(list)
        for c in A["clauses"]:
            by_work[c.get("work_label") or c["work"]].append(c)
        for w in sorted(by_work):
            for c in by_work[w]:
                layer = (
                    "extended"
                    if c.get("extended")
                    else ("supplement" if c.get("tier") == "supplement" else "UC")
                )
                if c.get("window") == "fallback":
                    layer += ", fallback"
                lines.append(
                    f"| {w} | {EFFECT.get(c['effect'], c['effect'])} | {cell(c.get('text', ''))} | "
                    f"{cell(c.get('citation') or '', 80)} | {layer} |"
                )
        lines.append("")
        shl, seen = [], set()
        for w in sorted(by_work):
            for c in by_work[w]:
                k = (c.get("citation"), c.get("quote"))
                if not c.get("quote") or k in seen:
                    continue
                seen.add(k)
                shl.append(
                    f"* **{w}, {c.get('citation', '')}** — *{quote(c['quote'])}*"
                )
        if shl:
            lines.append("#### Shlokas\n")
            lines += shl
            lines.append("")
        ws = res["activities"][act]["windows"]
        ok = [w for w in ws if w["status"] == "doable"]
        lines.append("#### Windows (snapshot)\n")
        if ok:
            for w in w8.best_upcoming(ok, 3):
                cond = " (if your details fit)" if w["conditions"] else ""
                lines.append(
                    f"* {fmt(sky, w['start'])} → {fmt(sky, w['end'])} — grade {w['grade']}, "
                    f"rite `{w['rite']}`, support {w['support'][0]}:{w['support'][1]}{cond}"
                )
        else:
            var = [w for w in ws if w["status"].startswith("variant")]
            if var:
                lines.append(
                    f"No window that every reading allows in {a.days} days; "
                    f"{len(var)} window(s) depend on the text followed."
                )
            else:
                blk, tot = collections.Counter(), 0.0
                for w in ws:
                    d = w["end"] - w["start"]
                    tot += d
                    for f in w.get("fail_factors", []) + w.get("contested", []):
                        blk[f] += d
                why = ", ".join(
                    f"{f} {100 * v / tot:.0f}%" for f, v in blk.most_common(3)
                )
                lines.append(
                    f"No doable window in {a.days} days; ruled out by {why or 'no rule'}."
                )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT, len(lines))


if __name__ == "__main__":
    main()
