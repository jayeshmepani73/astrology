"""Compare rule_classifier windows with the RULES example scans.

``example_windows_rules.json`` (extended list on) and
``example_windows_rules_core29.json`` (off) were written by
``scan_rules.py`` (Bhuj, from 2026-11-21, 2 days, merge key per rite
= status, grade, has conditions, variant statuses).  This rebuilds the same
merged windows from ``RuleScanner``'s cut points and ``rule_classifier`` and
reports every difference.

    venv/bin/python scripts/muhurta_unified/check_rules_examples.py [ARCH_DIR]
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
ARCH = (
    Path(__file__).resolve().parents[2]
    / "tests"
    / "data"
    / "muhurta_activity_rules"
    / "rule_examples"
)

from astrology.panchanga.muhurta.activity_rules.unified import (  # noqa: E402
    rule_classifier as rc,
)
from astrology.panchanga.muhurta.activity_rules.unified import (  # noqa: E402
    rule_windows as w8,
)
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky  # noqa: E402
from astrology.panchanga.muhurta.activity_rules.unified.windows import (  # noqa: E402
    fmt_local,
)

FIELDS = (
    "start_jd", "end_jd", "rite", "status", "grade", "has_conditions", "conditions",
    "variant_statuses", "deciding_dimensions", "fail_factors", "combinations",
    "start", "end",
)  # fmt: skip


def scan(sky, act, cfg):
    sc = w8.RuleScanner(sky, "amanta", {}, cfg)
    out = []
    for rite in rc.rites(act):
        p = sc.plan(act, rite)
        ps = sc.scan_of(p)
        cuts = sc.cuts(ps)
        memo, ws = {}, []
        for i in range(len(cuts) - 1):
            a, b = cuts[i], cuts[i + 1]
            f = sc.facts(a)
            mk = ps.memo_key(f)
            v = memo.get(mk)
            if v is None:
                v = memo[mk] = rc.unified_verdict(act, rite, f, {}, cfg)
            key = (
                v["status"],
                v["grade"],
                bool(v.get("conditions")),
                tuple(v.get("variant_statuses") or ()),
            )
            if ws and ws[-1]["_k"] == key:
                ws[-1]["end_jd"] = b
                continue
            ws.append(
                {
                    "_k": key,
                    "start_jd": a,
                    "end_jd": b,
                    "rite": rite,
                    "status": v["status"],
                    "grade": v["grade"],
                    "has_conditions": bool(v.get("conditions")),
                    "conditions": (v.get("conditions") or [])[:8],
                    "variant_statuses": v.get("variant_statuses"),
                    "deciding_dimensions": v.get("deciding_dimensions"),
                    "fail_factors": v.get("fail_factors"),
                    "combinations": v.get("combinations"),
                }
            )
        for w in ws:
            w.pop("_k")
            w["start"] = fmt_local(sky, w["start_jd"])
            w["end"] = fmt_local(sky, w["end_jd"])
            w["start_jd"] = repr(w["start_jd"])
            w["end_jd"] = repr(w["end_jd"])
        out.extend(ws)
    return out


def main(arch: Path = ARCH) -> int:
    bad = 0
    for name in ("example_windows_rules.json", "example_windows_rules_core29.json"):
        doc = json.loads((arch / name).read_text(encoding="utf-8"))
        place = {k: doc["place"][k] for k in ("latitude", "longitude", "timezone")}
        sky = Sky(place, datetime.date.fromisoformat(doc["start"]), doc["days"])
        cfg = rc.cfg_with(
            include_extended_list_texts=doc["include_extended_list_texts"]
        )
        n = same = 0
        for act, want in doc["activities"].items():
            got = scan(sky, act, cfg)
            n += len(want)
            if len(got) != len(want):
                print(f"{name} {act}: {len(got)} windows, reference {len(want)}")
            for g, w in zip(got, want, strict=False):
                diff = [k for k in FIELDS if g.get(k) != w.get(k)]
                if diff:
                    bad += 1
                    print(
                        f"{name} {act} {w['start']}: "
                        + "; ".join(f"{k}: {g.get(k)!r} vs {w.get(k)!r}" for k in diff)
                    )
                else:
                    same += 1
        print(f"{name}: {same}/{n} windows identical")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else ARCH))
