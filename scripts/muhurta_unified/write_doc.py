"""Write docs/Muhurta_Activity_Unified_Classifier.md from the compiled classifier.

The per-activity gate tables, decision trees, shlokas and gaps come from
``unified_classifier.json`` and the clause plans of ``classifier.py``; the
window snapshot comes from an exact scan (Bhuj, 31 days from --start).

    PYTHONPATH=. venv/bin/python scripts/muhurta_unified/write_doc.py --start 2026-11-14
"""

from __future__ import annotations

import argparse
import collections
import datetime
from pathlib import Path

from astrology.panchanga.muhurta.activity_rules.unified import classifier as uc
from astrology.panchanga.muhurta.activity_rules.unified import windows as uw

OUT = (
    Path(__file__).resolve().parents[2]
    / "docs"
    / "Muhurta_Activity_Unified_Classifier.md"
)
BHUJ = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata"}
EFFECT = {
    "F": "Forbid",
    "R": "Only these",
    "A": "Good",
    "E": "Exemption",
    "O": "Override",
    "S": "Support",
    "G": "General",
}
FACTOR = {
    "season": "Month / season",
    "tithi": "Tithi / paksha",
    "nakshatra": "Nakshatra",
    "vara": "Weekday",
    "yoga": "Yoga",
    "karana": "Karana",
    "time": "Time of day",
    "lagna": "Lagna / navamsha",
    "pregnancy": "Pregnancy month",
    "birth_day": "Days from birth",
    "journey_day": "Days from journey",
    "direction": "Direction",
    "condition": "Circumstance",
}

HEADER = r"""# Muhurta Activities — Unified Classifier & Textual Specification

This document specifies the **unified per-activity muhurta classifier**: for
each of the 59 activities, one merged rule set ("gate pipeline") built from
every classical text that speaks on the activity, explicit and implicit,
and the **exact window scanner** that turns it into dated, timed answers
("today 5:37 AM – 7:39 AM: vivah doable, grade B").

Like the Chandra Darśana resolver, no single text gives a complete rule for
any activity: Muhūrta Chintāmaṇi, Nārada, the Gṛhya sūtras, Vasiṣṭha,
Bṛhaspati, Muhūrta Mārtaṇḍa, Vidyā Mādhavīya, Jyotirnibandha, Purāṇic
sections … each state some factors, often only implicitly (a general rule
for "auspicious acts", a list given for a sister rite). The classifier merges
them under one written policy and shows, for every window, which texts carry
it and which dissent.

Implementation:

| Layer | Python (reference) | Dart (nirnay, byte-identical) |
|---|---|---|
| DSL formalization of the 820 curated records | `scripts/muhurta_unified/dsl/u_formal_*.txt` | — |
| Compiler → `unified_classifier.json` | `scripts/muhurta_unified/compile_unified.py` | asset `assets/muhurta_unified/unified_classifier.json` |
| Merge / vote / grade | `astrology/panchanga/muhurta/activity_rules/unified/classifier.py` | `lib/astrology/panchanga/muhurta/activity_rules/unified/classifier.dart` |
| Sky timelines (exact transitions) | `…/unified/sky.py` | `…/unified/sky.dart` |
| Windows, best upcoming | `…/unified/windows.py` | `…/unified/windows.dart` |

---

## Table of Contents

1. [Scope & Philosophy](#scope--philosophy)
2. [Merge Policy](#merge-policy)
3. [Sequential Gate Table](#sequential-gate-table)
4. [Decision Tree Flowchart](#decision-tree-flowchart)
5. [Status Codes & Grades](#status-codes--grades)
6. [Exact Windows](#exact-windows)
7. [What Is Left Out and Why](#what-is-left-out-and-why)
8. [Output Contract](#output-contract)
9. [Per-Activity Specification](#per-activity-specification)

---

## Scope & Philosophy

* **Text-derived only.** Every gate is a clause formalized from a cited
  classical passage. Modern overlays (choghadiya, rahu kāla, horā,
  gulika) are **not** used unless a classical text ties them to the
  activity; modern compilations (B. V. Raman's *Muhurtha*, press and
  encyclopaedia notes) are excluded (141 records).
* **Explicit and implicit together.** A clause is *explicit* when the text
  names the activity (support class `DIRECT_ACTIVITY` or legacy filed);
  *implicit* when it comes from a general rule for auspicious acts, a
  definition, or a sister rite. Both vote; the doc lists them in separate
  shloka sections per activity.
* **One verdict, all rites.** Activities with several rites (sagai:
  vāgdāna, vara-varaṇa, Vedic varaṇa; upākarma: Ṛg, Yajus, Sāma …) are
  evaluated for every rite; the best one is shown with its rite named.
* **Facts only you know are conditions, not gaps.** Pregnancy month, the
  child's birth date, journey dates and direction make a window
  *conditional* ("doable if the pregnancy month is 4, 6 or 8") instead of
  "missing input". When the text counts days without saying whether the
  event day is day 1, both readings are evaluated (A: event day = day 1,
  B: day after = day 1) and shown.
* **Zero rounding in computation.** Boundaries are found by bisection to
  the last representable double; segment indices use exact rationals.
  Only the displayed text is rounded (start up, end down to the minute).

### Mandatory cumulative order

```text
compile (texts → clauses)
→ group clauses by factor, one vote per text per factor
→ exemptions (E)
→ override (O: Abhijit for travel)
→ per-factor result (unanimous / majority / tie / fail / unlisted / condition)
→ status (not_now / contested / doable)
→ grade (A / B / C) and conditions
→ windows: merge equal consecutive segments; best upcoming
```

---

## Merge Policy

1. **Clause families → factors.** Each clause reads one or more families;
   they map to factors: `masa, adhika, hari, ayana, ritu, sun_sign,
   jupiter → season`; `paksha → tithi`; `navamsha → lagna`; nakshatra
   (incl. pāda and pañcaka), vāra, yoga (whole yoga, first ghaṭikās, first
   fraction), karaṇa and time (day, night, forenoon, afternoon, Abhijit)
   keep their own; personal families are pregnancy, birth day, journey day,
   direction, circumstance. A clause's factor key is the sorted set of its
   factors (`nakshatra+tithi` for a combined rule).
2. **One vote per text per factor.** All clauses of one work on one factor
   form that work's vote (general rules vote as "<work> (general rule)"):
   * **forbid** — one of its prohibitions (F) is true, or the value misses a
     list it states as the only one (R);
   * **allow** — the value is in one of its lists (A or R), or it only
     prohibits other values;
   * **unlisted** — it praises other values (A) without forbidding this one;
   * **unknown** — a personal fact is missing.
3. **Factor result.** a = allows, f = forbids:
   `a+f = 0` → *condition* (if unknown) or *unlisted*; `f = 0` and nothing
   unlisted → **unanimous**; `f = 0` with unlisted, or `a > f` →
   **majority**; `a = f` → **tie**; `a < f` → **fail**.
4. **Exemptions (E)** remove month faults (adhika, or the whole month
   factor) where the activity's text says so.
5. **Override (O).** TRAVEL-069 (Abhijit, unless going south) cancels fail
   and tie on factors that are purely pañcāṅga (nakshatra, tithi, vāra,
   yoga, karaṇa). If the direction is unknown and the override alone would
   unblock, the window becomes conditional on it.
6. **Status.** Any fail → **not now**; else any tie → **texts disagree**;
   else **doable**.
7. **Grade.** C if the activity has no own factor or any own factor is
   only *unlisted*; A if every own factor is unanimous; else B.
8. **Praise of a time of day** (A on `time`) is support, not a list: a text
   praising the forenoon does not forbid the afternoon.
9. **OR-prohibitions across factors** (one verse forbidding "Vyatīpāta or
   Bhadrā or …") are split into one clause per factor (`ID#n`), so each
   part votes on its own factor.
10. **General rules** apply to every activity: Viṣṭi forbidden
    (GEN-VISHTI, Nārada 1.56.221), the six movable karaṇas good
    (GEN-KARANA6, 1.56.220), and the two readings of the faulty yoga
    portions — Nārada/Parāśara (GEN-YOGA-NP: Parigha first half, Viṣkambha
    3, Vajra 3, Gaṇḍa 6, Atigaṇḍa 6, Vyāghāta 9, Śūla 5 ghaṭikās) and
    Garuḍa (GEN-YOGA-GARUDA: Viṣkambha 5, Śūla 7, Gaṇḍa 6, Atigaṇḍa 6,
    Vyāghāta 9, Vajra 9 ghaṭikās and whole Vyatīpāta, Parigha, Vaidhṛti).
    Where they disagree the yoga factor ties (about 8 % of the time) and the
    window shows "texts disagree".
11. **Macros** expand text shorthands from the specification's own
    definitions: star classes (fixed, movable, soft, sharp …), sign classes,
    *parva* (amāvāsyā, pūrṇimā, aṣṭamī and caturdaśī of both pakṣas, the
    saṅkrānti day), the upanayana stars (UPANAYANA-004), the marriage stars
    and months (MC 6), male stars, construction months and stars.

---

## Sequential Gate Table

| Gate | Rule | Result code | Type |
|---|---|---|---|
| 1 | Clause compiled from a classical, gating, computable record | excluded with reason | Compile filter |
| 2 | Clause rite matches the evaluated rite | not part of plan | Scope |
| 3 | Exemption clauses (E) true → drop month faults | `exempt` | Exemption |
| 4 | Each factor: one vote per text | `unanimous` / `majority` / `tie` / `fail` / `unlisted` / `condition` | Vote |
| 5 | Override (O) true → ignore fail/tie on pañcāṅga factors | `override` | Override |
| 6 | Any factor `fail` | `not_now` | Hard veto |
| 7 | Any factor `tie` | `contested` | Soft veto |
| 8 | Unknown personal facts on a passing factor | `conditions[]` | Conditional |
| 9 | Grade from own factors | `A` / `B` / `C` | Grade |

---

## Decision Tree Flowchart

```mermaid
flowchart TD
    A["Instant t, activity, rite, day-count reading"] --> B["Facts at t: tithi, nakshatra+pāda, vāra, yoga (+ghaṭikā parts), karaṇa, lagna+navāṁśa, month, adhika, Hari-śayana, ayana, ṛtu, Sun/Jupiter sign, day/night, Abhijit"]
    B --> C["For each factor: one vote per text"]
    C --> D{"Exemption true?"}
    D -- "Yes" --> D1["Drop month faults"] --> E
    D -- "No" --> E{"Override true? (Abhijit, not south)"}
    E -- "Yes" --> E1["Ignore fail/tie on pañcāṅga factors"] --> F
    E -- "No / unknown" --> F{"Any factor fail?"}
    F -- "Yes" --> X["NOT NOW (fail factors + vetoing clauses)"]
    F -- "No" --> G{"Any factor tie?"}
    G -- "Yes" --> Y["TEXTS DISAGREE"]
    G -- "No" --> H{"Unknown personal facts?"}
    H -- "Yes" --> H1["DOABLE IF … (conditions)"]
    H -- "No" --> I{"Own factors all unanimous?"}
    H1 --> I
    I -- "Yes" --> GA["Grade A"]
    I -- "No, some only unlisted / none" --> GC["Grade C (allowed, not named)"]
    I -- "No, majority" --> GB["Grade B"]
```

---

## Status Codes & Grades

| Code | App chip | Meaning |
|---|---|---|
| `doable` + grade A/B, no conditions | **Doable** | The texts that speak allow it (A: all of them, B: most) |
| `doable` + grade C | **Allowed, not named** | No text forbids it; none names this value as good |
| `doable` + conditions | **Doable if your details fit** | Allowed if a fact only you know fits; the conditions are listed |
| `contested` | **Texts disagree** | As many texts forbid as allow on some factor |
| `not_now` | **Not now** | A factor fails; vetoing clauses and the failing factor are listed |

The old per-source statuses ("Not stated", "Missing input", "Not decided")
no longer reach the list: silent texts simply do not vote, and personal
facts produce conditions.

---

## Exact Windows

* **Timelines.** Over the scan range (padded by 2 days) the scanner samples
  karaṇa number (elongation/6°), Moon pāda (λ☾·108/360), yoga index,
  Sun/Jupiter sign and ascendant navāṁśa (10-minute steps for the lagna,
  hourly for lunar elements, daily for Sun and Jupiter) and finds each
  change by **bisection until the midpoint equals an endpoint** — the first
  double at which the value differs. Indices are computed with exact
  rationals (`Fraction` / `PyFraction`; Dart uses a proven double fast path
  away from boundaries and the rational path next to them).
* **Sun events** come from the engine's rise/set; vāra is the weekday of
  the sunrise local date; day = [sunrise, sunset); forenoon = first half of
  the day; Abhijit = 8th of 15 day-muhūrtas; ghaṭikā portions of a yoga are
  `start + g/60` day (1 ghaṭikā = 24 min); the month is the true Hindu month
  at the middle of each tithi.
* **Segments** are cut at every transition of the elements the activity's
  plan reads; consecutive segments with the same status, grade and
  conditions merge into one window.
* **Best upcoming:** unconditional first, then grade, support share
  (agree / (agree+dissent)), length, start.
* **Parity.** Python and Dart produce byte-identical timelines, windows,
  verdicts and best windows (golden test over Bhuj, Delhi, Varanasi,
  London across DST, and a personal-facts scenario).

---

## What Is Left Out and Why

| Reason | Records |
|---|---|
"""

CONTRACT = """
---

## Output Contract

Per activity (`scanUnified` in the app, `Scanner.activity` / `at` in Python):

```json
{
  "now": {"status": "doable|contested|not_now", "grade": "A|B|C|null",
          "conditions": ["ID", "!ID", "ID|ID"], "true": ["ID"],
          "vetoes": ["ID"], "fail_factors": ["nakshatra"], "contested": [],
          "agree": 5, "dissent": 1, "rite": "marriage", "reading": "A|B|null"},
  "windows": [{"start": 2461364.98, "end": 2461365.04,
               "start_local": "2026-11-20T14:36:26.…+05:30", "grade": "B",
               "conditions": [], "true": ["…"], "rite": "marriage",
               "reading": null, "support": [37, 12]}],
  "best": [0, 3, 1],
  "blocked": {"season": 0.71}
}
```

`blocked` gives, over the not-doable time, the share of each failing or
tied factor — the reason an activity has no window.
"""


def fmt(sky, jd):
    return uw.fmt_local(sky, jd)[:16].replace("T", " ")


def quote(s, n=260):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2026-11-14")
    ap.add_argument("--days", type=int, default=31)
    a = ap.parse_args()
    start = datetime.date.fromisoformat(a.start)
    res = uw.scan(BHUJ, start, a.days)
    sky = res["sky"]
    totals = uc.UC["totals"]
    lines = [HEADER]
    for k, v in sorted(totals.items()):
        if k.startswith("excluded:"):
            lines.append(f"| {k[9:]} | {v} |")
    lines.append("")
    lines.append(
        "Records that gate the activity but cannot be computed from the sky "
        "(planet strength, combustion, the person's chart, omens, named "
        "local times) are kept per activity under *Also check*: the app "
        "shows them as things to verify, never as a silent pass or fail."
    )
    lines.append(CONTRACT)
    lines.append("\n---\n\n## Per-Activity Specification\n")
    lines.append(
        f"Window snapshot: Bhuj ({BHUJ['latitude']}, {BHUJ['longitude']}), "
        f"{a.days} days from {start.isoformat()}, amanta months, no personal "
        "facts; local times IST (shown to the minute, seconds dropped).\n"
    )
    summary = []
    for act in uc.ACTIVITIES:
        A = uc.UC["activities"][act]
        ws = [w for w in res["activities"][act]["windows"] if w["status"] == "doable"]
        g = collections.Counter(w["grade"] for w in ws)
        summary.append((act, len(ws), g))
    lines.append("| Activity | Rites | Clauses | Doable windows | A | B | C |")
    lines.append("|---|---|---|---|---|---|---|")
    for act, n, g in summary:
        A = uc.UC["activities"][act]
        lines.append(
            f"| [{act}](#{act}) | {len(A['rites'])} | "
            f"{len(A['clauses'])} | {n} | {g['A']} | {g['B']} | {g['C']} |"
        )
    for act in uc.ACTIVITIES:
        A = uc.UC["activities"][act]
        lines.append(f"\n### {act}\n")
        rl = ", ".join(
            f"`{r}`" + (f" ({v['label']})" if v.get("label") else "")
            for r, v in A["rites"].items()
        )
        lines.append(f"**Rites:** {rl}\n")
        for rite in A["rites"]:
            p = uc.plan(act, rite)
            lines.append(f"#### Gate table — rite `{rite}`\n")
            if p.exempt:
                lines.append(f"Exempt families: {', '.join(sorted(p.exempt))}.\n")
            lines.append("| Factor | Text (voter) | Effect | Rule | Source | Tier |")
            lines.append("|---|---|---|---|---|---|")
            for key, voters in p.factors:
                fac = " + ".join(FACTOR.get(x, x) for x in key)
                for work, cs in voters:
                    for c in cs:
                        lines.append(
                            f"| {fac} | {work} | {EFFECT.get(c['effect'], c['effect'])} | "
                            f"{quote(c.get('text', ''), 200).replace('|', '/')} | "
                            f"{(c.get('citation') or '').replace('|', '/')} | {c.get('tier', '')} |"
                        )
            for c in p.overrides + p.supports:
                lines.append(
                    f"| {' + '.join(FACTOR.get(x, x) for x in c['key']) or '—'} | {c['voter']} | "
                    f"{EFFECT.get(c['effect'], c['effect']) if c['effect'] != 'A' else 'Support'} | "
                    f"{quote(c.get('text', ''), 200).replace('|', '/')} | "
                    f"{(c.get('citation') or '').replace('|', '/')} | {c.get('tier', '')} |"
                )
            lines.append("")
            # decision tree in text
            lines.append("Decision tree:\n")
            lines.append("```text")
            if p.exempt:
                lines.append(f"exempt: {', '.join(sorted(p.exempt))}")
            if p.overrides:
                lines.append(
                    "override: "
                    + "; ".join(f"{c['id']} ({c.get('text', '')})" for c in p.overrides)
                )
            for key, voters in p.factors:
                own = key in p.own_factor_keys
                lines.append(
                    f"{'+'.join(key)}{'' if own else ' (general rules only)'}: "
                    f"{len(voters)} voter(s) -> unanimous/majority pass, tie = texts disagree, fail = not now"
                )
            lines.append(
                "grade: A if all own factors unanimous; C if none or any unlisted; else B"
            )
            if p.day_count:
                lines.append(
                    "day counts: readings A (event day = 1) and B (next day = 1)"
                )
            lines.append("```\n")
        exp = [
            c for c in A["clauses"] if c.get("tier") == "explicit" and c.get("quote")
        ]
        imp = [
            c for c in A["clauses"] if c.get("tier") != "explicit" and c.get("quote")
        ]
        for title, cs in (
            ("Explicit texts (name this activity)", exp),
            ("Implicit texts (general rules, definitions, sister rites)", imp),
        ):
            if not cs:
                continue
            lines.append(f"#### Shlokas — {title}\n")
            seen = set()
            for c in cs:
                k = (c.get("citation"), c.get("quote"))
                if k in seen:
                    continue
                seen.add(k)
                lines.append(
                    f"* **{c.get('work', '')}, {c.get('citation', '')}** — "
                    f"*{quote(c['quote'])}*  \n  {quote(c.get('interp', ''), 300)}"
                )
            lines.append("")
        also = A.get("also_check") or {}
        exc = collections.Counter(e["reason"] for e in A.get("excluded") or [])
        lines.append("#### Gaps (justified)\n")
        if also:
            lines.append("Also check (gating, not computable from the sky):\n")
            for fac, items in sorted(also.items()):
                txt = "; ".join(quote(i.get("text", ""), 120) for i in items[:4])
                more = f" (+{len(items) - 4} more)" if len(items) > 4 else ""
                lines.append(f"* {fac.replace('_', ' ')}: {txt}{more}")
        if exc:
            lines.append(
                "\nExcluded records: "
                + ", ".join(f"{r} {n}" for r, n in sorted(exc.items()))
                + "."
            )
        if not also and not exc:
            lines.append("None.")
        ws = [w for w in res["activities"][act]["windows"] if w["status"] == "doable"]
        lines.append("\n#### Windows (snapshot)\n")
        if not ws:
            allw = res["activities"][act]["windows"]
            blk = collections.Counter()
            tot = 0.0
            for w in allw:
                d = w["end"] - w["start"]
                tot += d
                for f in w["fail_factors"] + w["contested"]:
                    blk[f] += d
            why = ", ".join(f"{f} {100 * v / tot:.0f}%" for f, v in blk.most_common(3))
            lines.append(f"No doable window in {a.days} days; blocked by {why}.")
        else:
            for w in uw.best_upcoming(ws, 3):
                cond = " (conditional)" if w["conditions"] else ""
                lines.append(
                    f"* {fmt(sky, w['start'])} → {fmt(sky, w['end'])} — grade {w['grade']}, "
                    f"rite `{w['rite']}`, support {w['support'][0]}:{w['support'][1]}{cond}"
                )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT, len(lines))


if __name__ == "__main__":
    main()
