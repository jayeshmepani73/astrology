"""Vendor the muhurta activity-rule spec into the package.

Copies the machine-readable spec files (JSON only) from the research
architecture directory into ``astrology/panchanga/muhurta/activity_rules/data``
and the conformance expectations into ``tests/data/muhurta_activity_rules``.
Writes ``MANIFEST.json`` with the sha256 of every copied file and the spec
version. Source texts (``sources/``, PDFs, scans, page transcriptions) are
never copied: only the files named below are read.

Usage:
    venv/bin/python scripts/sync_muhurta_activity_rules_spec.py \
        [/workspace/research/muhurta_activity_rules/architecture]
"""

import hashlib
import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DEFAULT_ARCHITECTURE = Path("/workspace/research/muhurta_activity_rules/architecture")
PACKAGE_DATA = REPO / "astrology" / "panchanga" / "muhurta" / "activity_rules" / "data"
TEST_DATA = REPO / "tests" / "data" / "muhurta_activity_rules"

# Files the evaluator reads (porting checklist item 1, plus the record corpus
# that carries every record's model, role, ledger and verbatim quote, and the
# factor-coverage table that factor_status() reads).
PACKAGE_FILES = [
    "evaluation_spec.json",
    "input_fields.json",
    "config.json",
    "definitions.json",
    "profiles.json",
    "precedence.json",
    "variants.json",
    "coverage.json",
    "normalized_corpus.json",
]
# Conformance expectations written by validate.py.
TEST_FILES = ["validation_report.json", "example_output.json"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: list[str]) -> int:
    src = Path(argv[1]) if len(argv) > 1 else DEFAULT_ARCHITECTURE
    PACKAGE_DATA.mkdir(parents=True, exist_ok=True)
    TEST_DATA.mkdir(parents=True, exist_ok=True)
    files = {}
    for name in PACKAGE_FILES:
        shutil.copyfile(src / name, PACKAGE_DATA / name)
        files[name] = sha256(PACKAGE_DATA / name)
    for name in TEST_FILES:
        shutil.copyfile(src / name, TEST_DATA / name)
        files["tests/" + name] = sha256(TEST_DATA / name)
    spec = json.loads((PACKAGE_DATA / "evaluation_spec.json").read_text())
    manifest = {
        "kind": "muhurta_activity_rules_vendored_spec",
        "spec_version": spec["spec_version"],
        "spec_status": spec["status"],
        "source_directory": str(src),
        "validate_py_sha256": sha256(src / "validate.py"),
        "files_sha256": files,
    }
    (PACKAGE_DATA / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False) + "\n"
    )
    print(json.dumps(manifest, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
