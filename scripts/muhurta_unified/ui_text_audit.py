"""Internal audit of what the activity screens and the classifier doc no
longer show (supplement cleanup).

The screens list, per activity, only the texts that give at least one
clause of the RULES classifier. This writes everything removed from view,
so nothing is lost:

* texts named for an activity (supplement text lists, 7D per-text profiles)
  that give it no clause ("silent" texts);
* "also check" notes (gating but not computable) and excluded records of
  the UC build;
* the 7D per-text profile certificates other than COMPLETE (the "not
  stated / not extracted / not decided" stubs);
* the UI sections hidden behind ``ActivityDetailScreen.showLegacySections``.

    PYTHONPATH=. venv/bin/python scripts/muhurta_unified/ui_text_audit.py
"""

from __future__ import annotations

import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "astrology/panchanga/muhurta/activity_rules"
OUT_JSON = ROOT / "docs/internal/muhurta_ui_text_audit.json"
OUT_MD = ROOT / "docs/internal/Muhurta_UI_Text_Audit.md"

HIDDEN_SECTIONS = [
    "Each text separately (7D per-text verdicts)",
    "Counting origin not stated in text (reading A / reading B card)",
    "Other sources (silent, not fully extracted, or switched off)",
    "Deciding sources (7D per-text profile cards)",
    "Tradition variants (7D tradition chooser; replaced by 'Where the texts differ')",
    "Next days at a fixed time with 7D verdict pills (replaced by unified windows)",
    "Verdict filter chips 'Not stated in texts' / 'Not decided' on the Activities tab",
]


def main() -> None:
    supp = json.loads(
        (DATA / "unified/data/muhurta_activity_rules.json").read_text("utf-8")
    )
    uc = json.loads((DATA / "unified/data/unified_classifier.json").read_text("utf-8"))
    profiles = json.loads((DATA / "data/profiles.json").read_text("utf-8"))["profiles"]
    lists = supp["ui_text_lists"]
    label = {}
    for a in supp["activities"].values():
        for c in a["clauses"]:
            label[c["work"]] = c.get("work_label") or c["work"]
    by_act = collections.defaultdict(list)
    for pr in profiles:
        by_act[pr["activity_id"]].append(pr)
    out = {
        "kind": "muhurta_ui_text_audit",
        "version": supp["version"],
        "activities": {},
    }
    tot = collections.Counter()
    for act in sorted(supp["activities"]):
        cls = supp["activities"][act]["clauses"]
        counts = collections.Counter(
            (label.get(c["work"], c["work"]), bool(c.get("extended"))) for c in cls
        )
        core = {w: n for (w, x), n in counts.items() if not x}
        ext = {w: n for (w, x), n in counts.items() if x and w not in core}
        named = {}
        for tier in ("core", "extended"):
            for e in (lists.get(act) or {}).get(tier, []):
                named.setdefault(label.get(e["work"], e["work"]), []).append(
                    f"supplement {tier} list ({e['records']} records)"
                )
        stubs = []
        for pr in by_act.get(act, []):
            w = label.get(pr["work_key"], pr["work_key"])
            named.setdefault(w, []).append(f"7D profile {pr['certificate']}")
            if pr["certificate"] != "COMPLETE":
                codes = collections.Counter(
                    b.get("code") for b in pr.get("blockers") or []
                )
                stubs.append(
                    {
                        "work": w,
                        "certificate": pr["certificate"],
                        "blockers": dict(sorted(codes.items(), key=str)),
                        "contributes": w in core or w in ext,
                    }
                )
        silent = {
            w: sorted(set(v))
            for w, v in sorted(named.items())
            if w not in core and w not in ext
        }
        ua = uc["activities"].get(act, {})
        also = [
            {
                "factor": f,
                "id": i["id"],
                "text": i.get("text", ""),
                "why": i.get("why", ""),
            }
            for f, items in sorted((ua.get("also_check") or {}).items())
            for i in items
        ]
        exc = collections.Counter(e["reason"] for e in ua.get("excluded") or [])
        out["activities"][act] = {
            "shown_core_texts": dict(sorted(core.items())),
            "shown_extended_texts_when_switched_on": dict(sorted(ext.items())),
            "removed_silent_texts": silent,
            "removed_7d_stubs": stubs,
            "removed_also_check": also,
            "removed_excluded_record_reasons": dict(sorted(exc.items())),
        }
        tot["shown_core"] += len(core)
        tot["shown_extended"] += len(ext)
        tot["silent"] += len(silent)
        tot["stubs"] += len(stubs)
        tot["also_check"] += len(also)
        tot["excluded"] += sum(exc.values())
    out["hidden_ui_sections"] = HIDDEN_SECTIONS
    out["totals"] = dict(tot)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", "utf-8")

    md = [
        "# Muhurta activities: text removed from the screens (internal audit)",
        "",
        "Internal. The activity screens and the classifier doc show, per activity, only",
        "the texts that give at least one clause of the RULES unified classifier",
        f"({supp['version']}). Everything removed from view is archived here and in",
        "`muhurta_ui_text_audit.json` (generated by",
        "`scripts/muhurta_unified/ui_text_audit.py`).",
        "",
        "Totals over 59 activities: "
        + ", ".join(f"{k.replace('_', ' ')} {v}" for k, v in tot.items())
        + ".",
        "",
        "## Hidden UI sections",
        "",
        *[f"* {s}" for s in HIDDEN_SECTIONS],
        "",
        "They remain in code behind `ActivityDetailScreen.showLegacySections` (off).",
        "",
        "## Per activity",
        "",
    ]
    for act, r in out["activities"].items():
        md.append(f"### {act}\n")
        md.append(
            "Shown: "
            + (
                ", ".join(f"{w} ({n})" for w, n in r["shown_core_texts"].items())
                or "none"
            )
            + "."
        )
        if r["shown_extended_texts_when_switched_on"]:
            md.append(
                "Extended (switch on): "
                + ", ".join(
                    f"{w} ({n})"
                    for w, n in r["shown_extended_texts_when_switched_on"].items()
                )
                + "."
            )
        if r["removed_silent_texts"]:
            md.append("\nSilent texts removed:\n")
            md += [
                f"* {w}: {'; '.join(v)}" for w, v in r["removed_silent_texts"].items()
            ]
        if r["removed_7d_stubs"]:
            md.append("\n7D per-text stubs removed:\n")
            md += [
                f"* {s['work']}: {s['certificate']}"
                + (
                    f" ({', '.join(f'{k} {n}' for k, n in s['blockers'].items())})"
                    if s["blockers"]
                    else ""
                )
                + ("" if s["contributes"] else " (silent)")
                for s in r["removed_7d_stubs"]
            ]
        if r["removed_also_check"]:
            md.append("\n'Also check' notes removed:\n")
            md += [
                f"* {a['factor'].replace('_', ' ')}: {a['text']} ({a['why']})"
                for a in r["removed_also_check"]
            ]
        if r["removed_excluded_record_reasons"]:
            md.append(
                "\nExcluded records: "
                + ", ".join(
                    f"{k} {n}" for k, n in r["removed_excluded_record_reasons"].items()
                )
                + "."
            )
        md.append("")
    OUT_MD.write_text("\n".join(md) + "\n", "utf-8")
    print(OUT_JSON, OUT_MD, dict(tot))


if __name__ == "__main__":
    main()
