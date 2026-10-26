"""Rules with no primary source are not evaluated unless allow_unsourced_rules."""

from pathlib import Path

import astrology.yogas.engine as eng
from astrology.yogas.engine import YogaVerifier

DB = str(
    Path(__file__).resolve().parents[1]
    / "astrology/yogas/yogas_merged_comprehensive.json"
)


def test_unsourced_list():
    assert len(eng.UNSOURCED_RULES) == 34
    for n in ("kaal sarp yoga", "shrapit yoga"):
        assert n in eng.UNSOURCED_RULES
    assert "trimurti yoga" not in eng.UNSOURCED_RULES
    for closed in (
        "guru-chandra yoga",
        "gurumangala yoga",
        "dharma-karma yoga",
        "dharma-karma yoga (kashyapa)",
        "jaimini rajayoga (ak-amk)",
        "jaimini rajayoga (ak-dk)",
        "jaimini rajayoga (amk-pk)",
        "ashta lakshmi yoga",
        "ardhargala",
        "tripadargala",
        "poornargala",
        "shakra yoga",
    ):
        assert closed not in eng.UNSOURCED_RULES
    assert "jivatma yoga" in eng.UNSOURCED_RULES


def _run(opts=None):
    v = YogaVerifier()
    v.yogas = [{"name": "Shrapit Yoga"}, {"name": "Kaal Sarp Yoga"}]
    calls = []
    v.check_library = lambda n, c: calls.append(n) or True
    res = v.verify_chart(
        {"Sun": 10.0, "Saturn": 20.0, "Rahu": 25.0}, 0.0, yoga_options=opts
    )
    return v, res, calls


def test_default_skips_and_reports():
    v, res, calls = _run()
    assert res == [] and calls == []
    assert {
        "name": "Shrapit Yoga",
        "status": "not evaluated (no primary source)",
    } in v.not_evaluated
    assert len(v.not_evaluated) == 2


def test_allow_unsourced_option():
    v, res, calls = _run({"allow_unsourced_rules": True})
    assert calls == ["Shrapit Yoga", "Kaal Sarp Yoga"] and len(res) == 2
    assert v.not_evaluated == []
    assert all(row["status"] == "Experimental" and row["experimental"] for row in res)
    assert all(
        row["evidence_status"] == "not evaluated (no primary source)" for row in res
    )
    assert all("no settled classical source" in row["warning"] for row in res)


def test_allow_unsourced_one_name():
    v, res, calls = _run({"allow_unsourced_rules": ["Shrapit Yoga"]})
    assert calls == ["Shrapit Yoga"] and len(res) == 1
    assert res[0]["status"] == "Experimental"
    assert {
        "name": "Kaal Sarp Yoga",
        "status": "not evaluated (no primary source)",
    } in v.not_evaluated


def test_every_unsourced_name_exists_in_db():
    v = YogaVerifier(DB)
    names = {y["name"].strip().lower() for y in v.yogas}
    assert eng.UNSOURCED_RULES <= names
