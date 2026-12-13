"""Every conformance fixture of the muhurta activity-rule spec, as pytest tests.

The fixtures are synthesised by the code ported verbatim from the research
``validate.py`` (``tests/muhurta_activity_rules_reference_port.py``) and run
against ``astrology.panchanga.muhurta.activity_rules``. Each synthesised
fixture is compared, in order, with the same-index entry of the vendored
``validation_report.json`` (name, category, expected and observed
(status, reason)) written by the reference evaluator, so a fixture passes
only when the port gives exactly the reference result.
"""

import json
from pathlib import Path

import pytest

import tests.muhurta_activity_rules_reference_port as port
from astrology.panchanga.muhurta.activity_rules import spec_data

REPORT = json.loads(
    (
        Path(__file__).resolve().parent
        / "data"
        / "muhurta_activity_rules"
        / "validation_report.json"
    ).read_text(encoding="utf-8")
)
EXPECTED = REPORT["fixtures"]

# Fixture-producing sections of validate.py main(), in its order. The first
# two use only the engine and the vendored data; the others also re-read
# research files.
ENGINE_ONLY_SECTIONS = ("generated_rule_fixtures", "hand_fixtures")
assert tuple(port.FIXTURE_SECTIONS[:2]) == ENGINE_ONLY_SECTIONS
for _name in ENGINE_ONLY_SECTIONS:
    getattr(port, _name)()
ENGINE_ONLY_COUNT = len(port.FIXTURES)
if port.RESEARCH_AVAILABLE:
    for _name in port.FIXTURE_SECTIONS[2:]:
        getattr(port, _name)()
GENERATED = port.FIXTURES


def _jsonable(x):
    return json.loads(json.dumps(x, ensure_ascii=False, default=list))


def _fixture_id(i):
    return f"{i:04d}:{EXPECTED[i]['name'][:80]}"


def test_vendored_report_is_the_reference_passing_report():
    assert REPORT["ok"] is True
    assert REPORT["fixtures_failed"] == 0
    assert REPORT["fixtures_total"] == len(EXPECTED)


def test_vendored_data_matches_manifest():
    assert spec_data.verify_manifest() == []


def test_fixture_count():
    if port.RESEARCH_AVAILABLE:
        assert len(GENERATED) == len(EXPECTED)
    else:
        assert len(GENERATED) == ENGINE_ONLY_COUNT


@pytest.mark.parametrize("i", range(len(EXPECTED)), ids=_fixture_id)
def test_conformance_fixture(i):
    if i >= len(GENERATED):
        if not port.RESEARCH_AVAILABLE and i >= ENGINE_ONLY_COUNT:
            pytest.skip(
                "fixture re-reads research files that are not vendored; set "
                "MUHURTA_RESEARCH_ARCHITECTURE to the research architecture dir"
            )
        pytest.fail(f"fixture {i} was not synthesised by the port")
    want = EXPECTED[i]
    got = _jsonable(GENERATED[i])
    assert got["name"] == want["name"]
    assert got["category"] == want["category"]
    assert got["expected"] == want["expected"]
    assert got["got"] == want["got"]
    assert got["ok"] is True
