"""Muhurta activity export: chart need, display text and whose chart is used."""

import config
from astrology.panchanga.muhurta.activity_rules.unified import activity_report as ar
from astrology.panchanga.muhurta.activity_rules.unified import panditji as pj
from astrology.panchanga.muhurta.activity_rules.unified.chart_need import (
    chart_need,
    needs_chart,
)

NEED = {
    "annaprashana", "bath_after_illness", "bhoomi_pujan_shilanyas", "bride_entry",
    "business_shop_opening", "chhathi_shashthi_puja", "cradling", "garbhadhana",
    "harvest", "jatakarma", "jewellery_wearing", "karnavedha", "keshanta", "loans",
    "mundan_chudakarana", "namkarana", "nishkramana", "royal_coronation",
    "sagai_vagdana", "shaving", "simantonnayana", "starting_medicine", "travel",
    "upanayana", "upaveshana", "vidyarambha", "vivah", "yajna_havan",
}  # fmt: skip


def test_chart_need_lists_the_28_chart_reading_activities():
    cn = chart_need()
    assert len(cn) == 59
    assert {a for a, v in cn.items() if v["default_reading"]} == NEED
    for a in cn:
        assert needs_chart(a) == (a in NEED)


def test_person_slots_only_where_a_chart_is_read():
    cn = chart_need()
    for a, v in cn.items():
        assert bool(pj.people_for(a)) == bool(v["default_reading"]), a


def test_display_text():
    assert ar.plain("PurvaAshadha") == "Purva Ashadha"
    assert ar.plain("tara_bala") == "tara bala"
    assert (
        ar.display_time("2026-12-04T12:41:21.855350+05:30", "Asia/Kolkata")
        == "4 Dec 2026, 12:41:21 IST"
    )


def test_configured_chart_is_used_only_for_the_doer():
    birth = dict(config.BIRTH)
    birth["planets"] = {"Sun": 1.0}
    people, info = ar._people_for("keshanta", birth)
    assert people is not None and "planets" not in people["doer"]
    assert people["doer"]["year"] == config.BIRTH["year"]
    assert info["needed"] is True
    people, info = ar._people_for("vivah", birth)
    assert people is None and info["needed"] is True
    assert info["used"].startswith(
        "Not used: the rules read the birth chart of the bride and the groom,"
    )
    people, info = ar._people_for("griha_pravesh_new", birth)
    assert people is None and info["needed"] is False
