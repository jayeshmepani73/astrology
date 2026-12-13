# Muhurta activity rules (text-only, spec RULESPEC)

Port of the research spec `EVALUATION_SPEC.md` / `evaluation_spec.json`
(Python reference: `validate.py`). 59 activities, 441 source profiles;
verdicts ALLOWED / FORBIDDEN / QUALIFIED / VARIANT / NOT_STATED / CANCELLED /
UNKNOWN / INVALID_INPUT.

* `data/` – verbatim copies of the spec JSON (sha256 in `data/MANIFEST.json`).
  Re-vendor with `venv/bin/python scripts/sync_muhurta_activity_rules_spec.py`,
  then regenerate the fixture port with
  `venv/bin/python scripts/port_muhurta_activity_rules_fixtures.py`.
* `engine.py` – line-for-line port of the `validate.py` evaluator.
* `evidence.py` – citations, URLs and verbatim quotes attached to results.
* `panchang_facts.py` – facts at an instant from the repo's JME stack.

```python
from astrology.panchanga.muhurta import activity_rules as mar
from astrology.panchanga.muhurta.activity_rules.panchang_facts import facts_for_instant

birth = {
    "year": 2027,
    "month": 1,
    "day": 20,
    "hour": 11,
    "minute": 30,
    "second": 0,
    "timezone": "Asia/Kolkata",
    "latitude": 28.6139,
    "longitude": 77.2090,
}
facts = facts_for_instant(birth, {"scope.stage": "marriage"}, masa_system="amanta")[
    "facts"
]
cfg = mar.build_config(
    switches={"include_cross_source_definitions": False},  # evidence switch
    tradition_selection={"P5-C01": "SIMANTONNAYANA-061"},  # pick a variant option
)
res = mar.evaluate(
    "vivah", facts, cfg
)  # res["status"], res["profiles"][i]["rule_outcomes"][j]["evidence"]
```

Nothing is defaulted that the texts leave open: variant groups stay
`ALL_UNRESOLVED` unless selected, `NOT_STATED` predicates are always UNKNOWN,
and facts whose reckoning is not stated (month system, solar reckoning, sign
category, named time segments, ...) are only used when the caller supplies or
explicitly selects them. The engine has no default month system or zodiac:
callers pass them from the user's app settings.

Day counts (spec RULESPEC-1.0.2): the caller declares the event's civil date
(`birth.civil_date`, `travel.previous_departure_civil_date`,
`travel.return_entry_civil_date`) and `candidate.civil_date` as ISO
`YYYY-MM-DD`, both under one day boundary of its choice (the texts state
none). The evaluator derives the day ordinal under reading A (event day is
day 1: elapsed + 1) and reading B (event day is day 0: elapsed); where the
text does not state the origin and the readings differ the result is
`VARIANT` (`COUNTING_ORIGIN_NOT_STATED`) with no default. A candidate before
its event is `INVALID_INPUT`.

Tests: `tests/test_muhurta_activity_rules_conformance.py` (every spec
fixture), `tests/test_muhurta_activity_rules_engine.py`,
`tests/test_muhurta_activity_rules_e2e.py`. Fixtures that re-read research
files run only when `MUHURTA_RESEARCH_ARCHITECTURE` (default
`/workspace/research/muhurta_activity_rules/architecture`) exists.
