"""D-4: exhaustive WITH vs WITHOUT cancellation comparison over all 108x108 pada pairs (default variants)."""

import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_reference import (
    evaluate,
)

pairs = 0
diff = collections.Counter()
trans = collections.Counter()
fired = collections.Counter()
pts_diff = 0
any_diff = 0
nadi_rajakoota_only = 0
for bn in range(1, 28):
    for bp in range(1, 5):
        for gn in range(1, 28):
            for gp in range(1, 5):
                b, g = {"nakshatra": bn, "pada": bp}, {"nakshatra": gn, "pada": gp}
                r = evaluate(b, g, {})
                pairs += 1
                d = False
                for s, x in r["systems"].items():
                    if s == "kuja":
                        continue
                    if x["verdict_differs"]:
                        diff[s] += 1
                        d = True
                        trans[
                            "{}: {} -> {}".format(
                                s,
                                x["without_cancellations"]["status"],
                                x["with_cancellations"]["status"],
                            )
                        ] += 1
                any_diff += d
                a = r["systems"]["ashtakoota"]["with_cancellations"]["computed_value"]
                if isinstance(a, dict) and a["restored_total"] != a["raw_total"]:
                    pts_diff += 1
                if isinstance(a, dict) and "NADI_CANCELLED_RAJAKOOTA" in a["overrides"]:
                    nadi_rajakoota_only += 1
                for f in r["cancellations_fired"]:
                    fired[
                        "{}:{} [{}]".format(
                            f["system"], f["id"].split(":")[0], f["tier"]
                        )
                    ] += 1
rep = {
    "pada_pairs": pairs,
    "verdict_differs_by_system": dict(diff),
    "verdict_differs_any_system_excl_kuja": any_diff,
    "ashtakoota_points_restored_differs_from_raw": pts_diff,
    "pairs_passing_nadi_only_via_rajakoota_T2": nadi_rajakoota_only,
    "kuja": "input-dependent (mars houses/aspects), not enumerable from pada pairs; see tests T15-T18b",
    "transitions_without_to_with": dict(trans.most_common()),
    "cancellations_fired_counts": dict(fired.most_common()),
}
json.dump(
    rep,
    open(
        os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "modes_diff_report.json"
        ),
        "w",
    ),
    indent=1,
)
print(json.dumps(rep, indent=1))
