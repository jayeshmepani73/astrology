"""Regenerate cases.json and the exhaustive digest under the current defaults.

The inputs are the ruleset cases in ruleset_reference_cases.json; only the
expected results are recomputed. Run from the repository root:

    python tests/data/matchmaking/regenerate.py
"""

import hashlib
import json
from fractions import Fraction
from pathlib import Path

from astrology.matchmaking import evaluate, evaluate_single
from astrology.matchmaking.engine import CANCELLATION_KEYS_WITH

HERE = Path(__file__).resolve().parent
PINNED = set(CANCELLATION_KEYS_WITH) | {"BHAKOOT_PARIHARA_SCHEME"}


def canon(x):
    if isinstance(x, bool) or x is None or isinstance(x, str):
        return x
    if isinstance(x, int | float | Fraction):
        return str(Fraction(x))
    if isinstance(x, dict):
        return {str(k): canon(v) for k, v in x.items()}
    if isinstance(x, list | tuple | set):
        return [canon(v) for v in x]
    raise TypeError(type(x))


def all_pairs():
    for bn in range(1, 28):
        for bp in range(1, 5):
            for gn in range(1, 28):
                for gp in range(1, 5):
                    yield {"nakshatra": bn, "pada": bp}, {"nakshatra": gn, "pada": gp}


def digest(overrides=None):
    h = hashlib.sha256()
    for boy, girl in all_pairs():
        r = evaluate(boy, girl, dict(overrides or {}))
        h.update(json.dumps(canon(r), sort_keys=True, ensure_ascii=False).encode())
    return h.hexdigest()


def main():
    src = json.loads((HERE / "ruleset_reference_cases.json").read_text("utf-8"))
    out = []
    for case in src:
        cfg = case["config_overrides"]
        row = {
            "id": case["id"],
            "boy": case["boy"],
            "girl": case["girl"],
            "config_overrides": cfg,
            "result": canon(evaluate(case["boy"], case["girl"], cfg)),
        }
        if PINNED & set(cfg):
            row["single_config_variant"] = canon(
                evaluate_single(case["boy"], case["girl"], cfg)
            )
        out.append(row)
    (HERE / "cases.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False) + "\n", "utf-8"
    )
    print(digest())


if __name__ == "__main__":
    main()
