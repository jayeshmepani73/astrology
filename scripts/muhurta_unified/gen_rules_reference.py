"""Reference verdicts of the RULES unified classifier for the parity test.

Evaluates the reference ``evaluator_rules.unified_verdict``
(``architecture_rules/``) at sample segment starts of a Bhuj sky
(every activity and rite, four caller contexts, extended list on and off)
and writes ``tests/data/muhurta_rules_reference.json``.  The
test ``tests/test_muhurta_rule_classifier.py`` checks ``rule_classifier`` against
it.  (``gen_rules_base_reference.py`` is the 8-CORE generator.)

    venv/bin/python scripts/muhurta_unified/gen_rules_reference.py [ARCH_DIR]
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCH = Path(
    sys.argv[1]
    if len(sys.argv) > 1
    else "/workspace/research/muhurta_activity_rules/architecture_rules"
)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ARCH))

import evaluator_rules as ref_eval  # noqa: E402

from astrology.panchanga.muhurta.activity_rules.unified import (  # noqa: E402
    rule_classifier as rc,
)
from astrology.panchanga.muhurta.activity_rules.unified import (  # noqa: E402
    rule_windows as w8,
)
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky  # noqa: E402

OUT = ROOT / "tests/data/muhurta_rules_reference.json"
BHUJ = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata"}
START = (2026, 11, 27)
CTXS = [
    {},
    {
        "events": {"birth": [2026, 11, 20]},
        "performer.varna": "brahmana",
        "pm": 4,
        "first": True,
        "subject.sex": "male",
    },
    {
        "events": {"marriage": [2026, 11, 1], "departure": [2026, 11, 25]},
        "primary_window_impossible": True,
        "entry.type": "new",
        "venus.relative_position": "front",
    },
    {
        "events": {"birth": [2018, 3, 14], "marriage": [2026, 10, 5]},
        "janma.moon_sign": "Cancer",
        "janma.nakshatra": "Pushya",
        "subject.year_ordinal_from_birth": 9,
        "subject.year_ordinal_from_conception": 10,
        "trade.side": "buy",
        "loan.side": "lend",
        "child.sex": "female",
        "performer.varna": "kshatriya",
    },
]
CFGS = [{"include_extended_list_texts": True}, {"include_extended_list_texts": False}]
SPARSE = {"vivah": 3}  # the reference enumerates 10240 combinations per instant
KEYS = (
    "status",
    "grade",
    "conditions",
    "notes",
    "variant_statuses",
    "deciding_dimensions",
)


def ctx_of(c):
    out = dict(c)
    if "events" in out:
        out["events"] = {k: tuple(v) for k, v in out["events"].items()}
    return out


def main():
    sky = Sky(BHUJ, datetime.date(*START), 1)
    rows = []
    for ci, ctx in enumerate(CTXS):
        for fi, cf in enumerate(CFGS):
            cfg = rc.cfg_with(**cf)
            sc = w8.RuleScanner(sky, "amanta", ctx_of(ctx), cfg)
            for act in rc.ACTIVITIES:
                for rite in rc.rites(act):
                    cuts = sc.cuts(sc.scan_of(sc.plan(act, rite)))[:-1]
                    n = SPARSE.get(act, 8)
                    for s in cuts[:: max(1, len(cuts) // n)]:
                        v = ref_eval.unified_verdict(
                            act, rite, sc.facts(s), ctx_of(ctx), cfg
                        )
                        rows.append(
                            [ci, fi, act, rite, s, {k: v.get(k) or None for k in KEYS}]
                        )
    OUT.write_text(
        json.dumps(
            {
                "version": rc.VERSION,
                "place": BHUJ,
                "start": START,
                "days": 1,
                "ctxs": CTXS,
                "cfgs": CFGS,
                "rows": rows,
            },
            separators=(",", ":"),
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} reference verdicts")


if __name__ == "__main__":
    main()
