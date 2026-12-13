"""Vendored muhurta activity-rule spec data (read-only).

Every rule, condition, definition, variant group, precedence edge and switch
the evaluator uses comes from the JSON files in ``data/``, which are verbatim
copies of the research architecture files written by
``scripts/sync_muhurta_activity_rules_spec.py`` (sha256 pinned in
``data/MANIFEST.json``). Nothing here is retyped by hand.
"""

import collections
import hashlib
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def load(name: str):
    """Parse one vendored JSON file from ``data/``."""
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


MANIFEST = load("MANIFEST.json")
CORPUS = load("normalized_corpus.json")
REC = {r["id"]: r for r in CORPUS["records"]}
PROFILES = {p["id"]: p for p in load("profiles.json")["profiles"]}
EDGES = load("precedence.json")["edges"]
GROUPS = {g["id"]: g for g in load("variants.json")["groups"]}
CONFIG = load("config.json")
FIELDS_DOC = load("input_fields.json")
FIELDS = FIELDS_DOC["fields"]
COVERAGE = load("coverage.json")
SPEC = load("evaluation_spec.json")
DEFINITIONS = load("definitions.json")
SPEC_VERSION = SPEC["spec_version"]

ACTIVITIES = sorted({r["activity_id"] for r in CORPUS["records"]})
PROFILES_OF: dict[str, list[str]] = collections.defaultdict(list)
for _p in PROFILES.values():
    PROFILES_OF[_p["activity_id"]].append(_p["id"])
FLAG_NAMES = sorted(CONFIG["optional_flags"])

# Spec section "switches": key order of the four evidence switches.
SWITCH_FLAGS = list(SPEC["switches"]["switch_key_order"])
DEFAULT_KEY = "".join(
    "1" if SPEC["switches"]["defaults"][f] else "0" for f in SWITCH_FLAGS
)


def verify_manifest() -> list[str]:
    """Return the vendored files whose sha256 differs from MANIFEST.json."""
    bad = []
    for name, digest in MANIFEST["files_sha256"].items():
        if name.startswith("tests/"):
            continue
        path = DATA_DIR / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            bad.append(name)
    return bad
