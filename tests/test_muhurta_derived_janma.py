"""Chandrashtama, star count, weak Moon transit and lagna in upachaya, computed
from the configured birth chart and the sky of the instant."""

import datetime

import config
from astrology.panchanga.muhurta.activity_rules.unified import rule_classifier as rc
from astrology.panchanga.muhurta.activity_rules.unified.panditji import (
    chart_from_birth,
    ctx_from_people,
)
from astrology.panchanga.muhurta.activity_rules.unified.rule_windows import rule_facts
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

PLACE = {
    "latitude": 23.2472446,
    "longitude": 69.668339,
    "altitude": 0.0,
    "timezone": "Asia/Kolkata",
}
FIELDS = (
    "janma.chandrashtama",
    "janma.moon_gocara_weak",
    "janma.star_count_from_birth_star",
    "janma.lagna_is_upacaya_from_birth",
)


def _birth():
    keys = ("year", "month", "day", "hour", "minute", "second", "timezone")
    return {k: config.BIRTH[k] for k in (*keys, "latitude", "longitude")}


def test_configured_birth_chart():
    ch = chart_from_birth(_birth())
    assert ch["janma.moon_sign"] == "Capricorn"
    assert ch["janma.nakshatra"] == "UttaraAshadha"
    assert ch["janma.lagna"] == "Taurus"


def test_values_at_bhuj_4_dec_2026_10_ist():
    sky = Sky(PLACE, datetime.date(2026, 12, 4), 2)
    jd = 2461378.6875  # 2026-12-04 04:30 UT = 10:00 IST
    f = rule_facts(sky, jd, "amanta")
    assert (f["moon"], f["nak"], f["lagna"]) == ("Virgo", "Hasta", "Sagittarius")
    ctx = ctx_from_people(
        "bath_after_illness", {"doer": _birth()}, place=PLACE, civil=(2026, 12, 4)
    )
    assert ctx[rc.JANMA_FROM_CHART] is True
    env = rc.Env(ctx, None, None, {})
    got = {k: rc._field(k, f, env) for k in FIELDS}
    # Virgo is 9th from Capricorn; Hasta is 20th from Uttara Ashadha;
    # Sagittarius is 8th from Taurus.
    assert got == {
        "janma.chandrashtama": False,
        "janma.moon_gocara_weak": True,
        "janma.star_count_from_birth_star": 20,
        "janma.lagna_is_upacaya_from_birth": False,
    }


def test_chandrashtama_and_upachaya_hold():
    env = rc.Env(
        {
            "janma.moon_sign": "Aquarius",
            "janma.lagna": "Taurus",
            rc.JANMA_FROM_CHART: True,
        },
        None,
        None,
        {},
    )
    f = {"moon": "Virgo", "lagna": "Cancer"}
    assert rc._field("janma.chandrashtama", f, env) is True
    assert rc._field("janma.moon_gocara_weak", f, env) is True
    assert rc._field("janma.lagna_is_upacaya_from_birth", f, env) is True


def test_strong_moon_and_birth_star():
    env = rc.Env(
        {
            "janma.moon_sign": "Virgo",
            "janma.nakshatra": "Hasta",
            rc.JANMA_FROM_CHART: True,
        },
        None,
        None,
        {},
    )
    f = {"moon": "Virgo", "nak": "Hasta"}
    assert rc._field("janma.moon_gocara_weak", f, env) is False
    assert rc._field("janma.star_count_from_birth_star", f, env) == 1


def test_no_chart_stays_unknown_and_stated_value_wins():
    f = {"moon": "Virgo", "nak": "Hasta", "lagna": "Cancer"}
    env = rc.Env({}, None, None, {})
    assert all(rc._field(k, f, env) is None for k in FIELDS)
    # Signs stated by a caller, without a computed chart: still caller-declared.
    env = rc.Env(
        {"janma.moon_sign": "Aquarius", "janma.lagna": "Taurus"}, None, None, {}
    )
    assert all(rc._field(k, f, env) is None for k in FIELDS)
    env = rc.Env(
        {
            "janma.moon_sign": "Aquarius",
            "janma.chandrashtama": False,
            rc.JANMA_FROM_CHART: True,
        },
        None,
        None,
        {},
    )
    assert rc._field("janma.chandrashtama", f, env) is False
