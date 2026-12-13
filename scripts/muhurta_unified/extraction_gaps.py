"""Extraction-gap brief (supplement): every activity x text pair whose records are
unextracted, partial, OCR-damaged, unresolved or non-executable.

Reads the vendored corpus, the compiled unified classifier, the DSL and the
research text checklist; writes
``/workspace/research/muhurta_activity_rules/extraction_gaps_rules.{md,json}``.

    PYTHONPATH=. venv/bin/python scripts/muhurta_unified/extraction_gaps.py
"""

from __future__ import annotations

import collections
import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "astrology/panchanga/muhurta/activity_rules/data/normalized_corpus.json"
UNIFIED = (
    ROOT
    / "astrology/panchanga/muhurta/activity_rules/unified/data/unified_classifier.json"
)
DSL_DIR = Path(__file__).resolve().parent / "dsl"
RESEARCH = Path("/workspace/research/muhurta_activity_rules")
CHECKLIST = RESEARCH / "text_checklist_rev7.json"
OUT_MD = RESEARCH / "extraction_gaps_rules.md"
OUT_JSON = RESEARCH / "extraction_gaps_rules.json"

MODERN = {
    "modern_compilation",
    "modern_custom_note",
}
OCR_RE = re.compile(
    r"\bOCR\b|visibly broken|corrupt|garbled|illegible|damaged|unreadable|"
    r"typed witness is .*broken|e-text corruption|misprint|lacuna",
    re.I,
)
UNRESOLVED_RE = re.compile(
    r"unresolved|uncertain|unverified|reading obscure|reading of .* not settled|"
    r"conflict|cryptogram|tension|ambiguous|\(\?\)",
    re.I,
)
PARTIAL_RE = re.compile(
    r"\b(?:not stated|not given|not named|no list|list not|not enumerated|"
    r"not defined|not extracted|table|partial|span|orb|class not|without list|"
    r"no star list|not decoded|cross-reference)\b",
    re.I,
)
UNRESOLVED_CODES = {
    "TEXT_READING_UNCERTAIN",
    "CROSS_REFERENCE_UNRESOLVED",
    "IN_SOURCE_CROSS_REFERENCE",
    "TEXT_SEMANTICS_AMBIGUOUS",
}
PARTIAL_CODES = {
    "REV3_PARTIAL",
    "DEFINITION_MEMBER_NOT_STATED",
    "TABLE_NOT_EXTRACTED",
    "QUANTITY_NOT_STATED",
    "RITU_MONTH_MAPPING_NOT_STATED",
    "MONTH_INTERVAL_NOT_STATED",
    "DEFINITION_NOT_STATED",
    "DEFINITION_NOT_IN_RECORD",
    "SUBJECT_NOT_STATED",
    "UNDEFINED_CLASS_IN_SOURCE",
    "UNDEFINED_EVALUATIVE_TERM",
}
CATEGORY_ORDER = ["ocr_damaged", "unresolved", "partial", "non_executable"]
CATEGORY_TEXT = {
    "ocr_damaged": "OCR / witness damaged",
    "unresolved": "Reading unresolved",
    "partial": "Partial (a list, span, class or table is missing)",
    "non_executable": "Not formalized / not computable yet",
    "non_gating": "Filed as not a timing rule (re-check)",
}
STATUS_TEXT = {"P": "typed witness", "T": "visually checked scan", "W": "unverified"}


def read_dsl():
    out = collections.defaultdict(list)
    for f in sorted(DSL_DIR.glob("u_formal_*.txt")):
        for raw in f.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split(None, 2)
            if len(parts) < 2:
                continue
            cid, eff = parts[0], parts[1]
            rest = parts[2] if len(parts) > 2 else ""
            rid = re.sub(r"[a-e]$", "", cid)
            out[rid].append((cid, eff, rest.split("  #")[0].strip()))
    return out


def _entry(r, raw, primary, flags, reason, dsl_reasons, is_exec):
    rid = r["id"]
    act = r["activity_id"]
    code = r.get("blocker_code") or ""
    role = r["role"]
    return {
        "activity": act,
        "work": r["work_key"],
        "record": rid,
        "executable_now": is_exec,
        "category": primary,
        "flags": sorted(flags),
        "factor": r.get("factor_normalized"),
        "role": role,
        "execution_state": r.get("execution_state"),
        "blocker_code": code or None,
        "why_not_executed": reason or None,
        "dsl_note": dsl_reasons or None,
        "witness": STATUS_TEXT.get(raw.get("status"), raw.get("status")),
        "text": raw.get("interpretation") or "",
        "quote": raw.get("quote") or "",
        "location": {
            "citation": raw.get("citation") or "",
            "chapter_verse": raw.get("chapter_verse") or "",
            "edition": raw.get("edition") or "",
            "url": raw.get("url") or "",
            "research_file": f"{act}.md#{rid.lower()}",
        },
    }


def main():
    corpus = json.loads(CORPUS.read_text(encoding="utf-8"))["records"]
    uc = json.loads(UNIFIED.read_text(encoding="utf-8"))
    dsl = read_dsl()
    checklist = json.loads(CHECKLIST.read_text(encoding="utf-8"))["texts"]

    executed = set()
    excluded = {}
    for act, a in uc["activities"].items():
        for c in a["clauses"]:
            executed.add(c["record"])
        for ids in a["general_citations"].values():
            for i in ids:
                executed.add(re.sub(r"[a-e]$", "", i))
        for e in a["excluded"]:
            excluded[e["id"]] = e["reason"]
    for g in uc["general"]:
        executed.add(g["record"])

    gaps = []
    per_pair = collections.defaultdict(lambda: collections.Counter())
    for r in corpus:
        if not r["active"]:
            continue
        raw = r["raw"]
        rid = r["id"]
        act = r["activity_id"]
        work = r["work_key"]
        tt = raw.get("text_type") or ""
        modern = (
            tt in MODERN
            or tt.startswith("regional_press")
            or tt.startswith("regional_encyclopedic")
        )
        if modern:
            per_pair[(act, work)]["modern"] += 1
            continue
        witness_text = " ".join(
            str(raw.get(k) or "")
            for k in ("verification_scope", "rev7c_note", "interpretation")
        )
        damaged = bool(
            re.search(
                r"corrupt e-text|damaged in the scan|visibly broken", witness_text
            )
        )
        unverified = raw.get("status") == "W"
        if rid in executed:
            per_pair[(act, work)]["executable"] += 1
            if not (damaged or unverified):
                continue
        reason = excluded.get(rid, "")
        dsl_reasons = [rest for _, eff, rest in dsl.get(rid, []) if eff == "X"]
        role = r["role"]
        code = r.get("blocker_code") or ""
        detail = " ".join(
            str(x)
            for x in (
                reason,
                *dsl_reasons,
                r.get("blocker_detail") or "",
                raw.get("interpretation") or "",
            )
        )
        is_exec = rid in executed
        flags = set()
        if damaged:
            flags.add("ocr_damaged")
        if unverified:
            flags.add("unresolved")
        if is_exec:
            gaps.append(
                _entry(
                    r,
                    raw,
                    "ocr_damaged" if damaged else "unresolved",
                    flags,
                    "",
                    [],
                    True,
                )
            )
            continue
        if OCR_RE.search(detail):
            flags.add("ocr_damaged")
        if (
            code in UNRESOLVED_CODES
            or role.startswith("NOT_DECIDING")
            or raw.get("atomicity") == "reviewed_unresolved"
            or UNRESOLVED_RE.search(" ".join([reason, *dsl_reasons]))
        ):
            flags.add("unresolved")
        if (
            code in PARTIAL_CODES
            or r.get("execution_state") == "PARTIAL"
            or raw.get("atomicity") == "split_parent_not_executable"
            or PARTIAL_RE.search(" ".join([reason, *dsl_reasons]))
        ):
            flags.add("partial")
        gating = role == "GATING_CONDITION" or role.startswith("NOT_DECIDING")
        if not flags:
            flags.add("non_executable" if gating else "non_gating")
        primary = next(
            (c for c in CATEGORY_ORDER if c in flags),
            "non_gating" if "non_gating" in flags else "non_executable",
        )
        if not gating and primary != "ocr_damaged":
            primary = "non_gating"
        per_pair[(act, work)][primary] += 1
        gaps.append(_entry(r, raw, primary, flags, reason, dsl_reasons, False))

    # The primary texts of Jayesh's list x activities.
    acts = sorted(uc["activities"])
    primary_texts = [
        t
        for t in checklist
        if t["group"].startswith("Jayesh list")
        and "secondary" not in t["group"]
        and t["text"] != "Regional paddhatis, bhashyas and tikas (general)"
    ]
    works = sorted({w for (_, w) in per_pair})

    def works_of(t):
        ms = [m.lower() for m in t.get("match") or []]
        return [w for w in works if any(m in w.lower() for m in ms)]

    matrix = []
    for t in primary_texts:
        ws = works_of(t)
        row = {
            "text": t["text"],
            "group": t["group"],
            "checklist_status": t["status"],
            "checklist_note": t.get("note", ""),
            "url": t.get("url", ""),
            "work_keys": ws,
            "activities": {},
        }
        for act in acts:
            cnt = collections.Counter()
            for w in ws:
                cnt.update(per_pair.get((act, w), {}))
            gap = sum(v for k, v in cnt.items() if k not in ("executable", "modern"))
            if not cnt:
                state = "unextracted"
            elif cnt["executable"] and not gap:
                state = "extracted"
            elif cnt["executable"]:
                state = "partial"
            else:
                state = "records_not_executable"
            row["activities"][act] = {"state": state, **dict(cnt)}
        matrix.append(row)

    pairs = []
    for (act, work), cnt in sorted(per_pair.items()):
        gap = {k: v for k, v in cnt.items() if k not in ("executable", "modern")}
        if gap:
            pairs.append(
                {
                    "activity": act,
                    "work": work,
                    "executable": cnt["executable"],
                    "gaps": gap,
                    "state": "partial"
                    if cnt["executable"]
                    else "records_not_executable",
                }
            )

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M IST")
    summary = {
        "generated": now,
        "records_active": sum(1 for r in corpus if r["active"]),
        "records_executable": sum(c["executable"] for c in per_pair.values()),
        "records_modern_excluded": sum(c["modern"] for c in per_pair.values()),
        "records_with_gaps": len(gaps),
        "by_category": dict(collections.Counter(g["category"] for g in gaps)),
        "activity_work_pairs_with_gaps": len(pairs),
        "primary_texts": len(primary_texts),
        "primary_text_activity_pairs": {
            s: sum(
                1
                for row in matrix
                for v in row["activities"].values()
                if v["state"] == s
            )
            for s in ("extracted", "partial", "records_not_executable", "unextracted")
        },
    }
    OUT_JSON.write_text(
        json.dumps(
            {
                "kind": "muhurta_extraction_gaps",
                "pass": 8,
                "summary": summary,
                "legend": {
                    "categories": CATEGORY_TEXT,
                    "witness": STATUS_TEXT,
                    "matrix_states": {
                        "extracted": "records exist and all are executable",
                        "partial": "some records executable, some not",
                        "records_not_executable": "records exist, none executable",
                        "unextracted": "no record of this text for this activity",
                    },
                },
                "primary_text_matrix": matrix,
                "activity_work_pairs": pairs,
                "records": gaps,
            },
            ensure_ascii=False,
            indent=1,
        )
        + "\n",
        encoding="utf-8",
    )

    L = [
        "# Extraction gaps — supplement research brief",
        "",
        f"Generated {now} by `astro_muhurta/scripts/muhurta_unified/extraction_gaps.py` "
        "from the vendored corpus (spec RULESPEC-1.0.2), the compiled unified "
        "classifier (UC-1.0.0), its DSL and `text_checklist_rev7.json`. "
        "JSON twin: `extraction_gaps_rules.json`.",
        "",
        "Purpose: a deep extraction pass over every text for every activity. "
        "Nothing has been removed from the app yet; texts that still yield "
        "nothing after this pass will be dropped from the UI.",
        "",
        "## Summary",
        "",
        f"* Active records: {summary['records_active']}; executable in the unified "
        f"classifier: {summary['records_executable']}; modern (excluded by policy): "
        f"{summary['records_modern_excluded']}; **records with gaps: "
        f"{summary['records_with_gaps']}**.",
    ]
    for k in CATEGORY_ORDER + ["non_gating"]:
        L.append(f"  * {CATEGORY_TEXT[k]}: {summary['by_category'].get(k, 0)}")
    L += [
        f"* Activity × text pairs with gaps (all {len(works)} works): {len(pairs)}.",
        f"* Jayesh's {len(primary_texts)} primary texts × {len(acts)} activities: "
        + ", ".join(
            f"{k} {v}" for k, v in summary["primary_text_activity_pairs"].items()
        )
        + ".",
        "",
        "Witness: P = typed witness, T = visually checked scan, W = unverified. "
        "Categories are assigned in the order OCR → unresolved → partial → not "
        "formalized; a record carries all its flags in the JSON.",
        "",
        "## 1. Primary texts × activities",
        "",
        "`·` unextracted (no record), `E` extracted, `P` partial, `N` records not "
        "executable. Checklist status from rev7.",
        "",
    ]
    abbrev = {a: a for a in acts}
    L.append("| Text | Checklist | E | P | N | · | Activities with P / N |")
    L.append("|---|---|---:|---:|---:|---:|---|")
    for row in matrix:
        st = collections.Counter(v["state"] for v in row["activities"].values())
        pn = [
            f"{abbrev[a]} ({'P' if v['state'] == 'partial' else 'N'})"
            for a, v in row["activities"].items()
            if v["state"] in ("partial", "records_not_executable")
        ]
        L.append(
            f"| {row['text']} | {row['checklist_status']} | {st['extracted']} | "
            f"{st['partial']} | {st['records_not_executable']} | {st['unextracted']} | "
            f"{', '.join(pn) or '—'} |"
        )
    L += [
        "",
        "Per-activity cells (including every unextracted pair) are in the JSON "
        "under `primary_text_matrix[].activities`.",
        "",
        "## 2. Activity × text pairs with gaps (every work in the corpus)",
        "",
        "| Activity | Text | Executable | Gaps | State |",
        "|---|---|---:|---|---|",
    ]
    for p in pairs:
        g = ", ".join(
            f"{CATEGORY_TEXT[k].split(' (')[0]} {v}"
            for k, v in sorted(p["gaps"].items())
        )
        L.append(
            f"| {p['activity']} | {p['work']} | {p['executable']} | {g} | {p['state']} |"
        )
    L += ["", "## 3. Records, by activity and text", ""]
    by = collections.defaultdict(list)
    for g in gaps:
        by[(g["activity"], g["work"])].append(g)
    cur = None
    for (act, work), gs in sorted(by.items()):
        if act != cur:
            L += [f"### {act}", ""]
            cur = act
        L += [f"#### {work}", ""]
        for g in gs:
            loc = g["location"]
            why = g["why_not_executed"] or g["blocker_code"] or g["role"]
            L.append(
                f"* **{g['record']}** — {CATEGORY_TEXT[g['category']]}"
                f"{' + ' + ', '.join(f for f in g['flags'] if f != g['category']) if len(g['flags']) > 1 else ''}"
                f"; factor `{g['factor']}`; witness {g['witness']}"
                f"{' (executes today; witness needs re-reading)' if g['executable_now'] else ''}.  "
            )
            L.append(f"  Why: {why}.  ")
            L.append(f"  Text: {g['text']}  ")
            if g["quote"]:
                L.append(f"  Quote: “{' '.join(g['quote'].split())[:400]}”  ")
            L.append(
                f"  Location: {loc['citation']}"
                f"{' (' + loc['chapter_verse'] + ')' if loc['chapter_verse'] and loc['chapter_verse'] not in loc['citation'] else ''}"
                f"; {loc['url'] or 'no URL'}; edition: {loc['edition'][:160]}; "
                f"research file `{loc['research_file']}`"
            )
        L.append("")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
