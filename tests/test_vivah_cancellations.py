"""Comprehensive unit & integration tests for vivah dosha cancellations."""

from __future__ import annotations

import datetime
from zoneinfo import ZoneInfo

import pytest

from astrology.panchanga.muhurta.activity_rules.unified import activity_report as ar
from astrology.panchanga.muhurta.activity_rules.unified import pandit_scan as ps
from astrology.panchanga.muhurta.activity_rules.unified import panditji as pj
from astrology.panchanga.muhurta.activity_rules.unified import (
    vivah_cancellations as vc,
)
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

BHUJ = {
    "name": "Bhuj",
    "latitude": 23.2472446,
    "longitude": 69.668339,
    "altitude": 0.0,
    "timezone": "Asia/Kolkata",
}

PURI = {
    "name": "Puri",
    "latitude": 19.8135,
    "longitude": 85.8312,
    "altitude": 0.0,
    "timezone": "Asia/Kolkata",
}

IST = ZoneInfo("Asia/Kolkata")


def _base_planets(**overrides):
    pl = {
        "Sun": {
            "sign_idx": 8,
            "sign": "Sagittarius",
            "nav_idx": 0,
            "is_combust": False,
            "is_retrograde": False,
        },
        "Moon": {
            "sign_idx": 4,
            "sign": "Leo",
            "nav_idx": 4,
            "is_combust": False,
            "is_retrograde": False,
        },
        "Mars": {
            "sign_idx": 4,
            "sign": "Leo",
            "nav_idx": 4,
            "is_combust": False,
            "is_retrograde": False,
        },
        "Mercury": {
            "sign_idx": 8,
            "sign": "Sagittarius",
            "nav_idx": 0,
            "is_combust": True,
            "is_retrograde": False,
        },
        "Jupiter": {
            "sign_idx": 4,
            "sign": "Leo",
            "nav_idx": 4,
            "is_combust": False,
            "is_retrograde": True,
        },
        "Venus": {
            "sign_idx": 6,
            "sign": "Libra",
            "nav_idx": 6,
            "is_combust": False,
            "is_retrograde": False,
        },
        "Saturn": {
            "sign_idx": 11,
            "sign": "Pisces",
            "nav_idx": 11,
            "is_combust": False,
            "is_retrograde": False,
        },
    }
    for k, v in overrides.items():
        pl[k] = {**pl[k], **v}
    return pl


@pytest.fixture(scope="module")
def sky_dec29():
    return Sky(BHUJ, datetime.date(2026, 12, 29), 1)


def test_default_cfg_has_cancellations_enabled_arsha_first():
    cfg = pj.panditji_cfg()
    assert cfg["cancellations_on"] is True
    opts = vc.cancellation_options(cfg)
    assert opts["blanket_benefic_houses"] == "kendra"
    assert opts["mahadosha_guard"] == "strict"
    assert opts["godhuli_mode"] == "eastern_only"
    assert opts["vishti_cancellation_mode"] == "mc_1_44"
    assert opts["siddhi_yoga_mode"] == "on"


def test_combust_and_debilitated_benefics_are_rejected():
    assert vc.is_strong_benefic("Mercury", {"sign_idx": 8, "is_combust": True}) is False
    assert (
        vc.is_strong_benefic("Mercury", {"sign_idx": 11, "is_combust": False}) is False
    )  # Pisces debilitated
    assert vc.is_strong_benefic("Mercury", {"sign_idx": 2, "is_combust": False}) is True
    assert (
        vc.is_strong_benefic("Jupiter", {"sign_idx": 9, "is_combust": False}) is False
    )  # Capricorn debilitated
    assert (
        vc.is_strong_benefic("Jupiter", {"sign_idx": 3, "is_combust": False}) is True
    )  # Cancer exalted
    assert (
        vc.is_strong_benefic("Venus", {"sign_idx": 5, "is_combust": False}) is False
    )  # Virgo debilitated
    assert (
        vc.is_strong_benefic("Venus", {"sign_idx": 6, "is_combust": False}) is True
    )  # Libra own sign
    assert (
        vc.is_strong_benefic("Mars", {"sign_idx": 9, "is_combust": False}) is False
    )  # not a benefic


def test_samskara_ganapati_combined_prohibition_guard(sky_dec29):
    """Lifting jupiter_leo (Sun in Aries or north of Bhagirathi) must NOT silence
    the Pausha/Chaitra/adhika/Varsha parts of VIVAH-SUP-099a."""
    jd = sky_dec29.start_jd + 0.5
    base_v = {
        "status": "doable",
        "grade": "A",
        "fail_factors": [],
        "contested": [],
        "vetoes": [],
    }

    # Sun in Aries + adhika month: VIVAH-SUP-099a must be restored and block even with cancellations ON
    # because adhika is a mahadosha under strict guard!
    facts = {
        "sun": "Aries",
        "masa": "Vaishakha",
        "adhika": True,
        "ritu": "Vasanta",
        "lagna": "Libra",
        "nav": "Aries",
        "vara": "Monday",
        "nak": "Rohini",
        "karana": "Bava",
        "tnum": 5,
        "tord": 5,
        "day": True,
        "night": False,
        "abhijit": False,
    }
    res_off = vc.apply_vivah_cancellations(
        base_v,
        facts=facts,
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations_on=False),
        planets=_base_planets(),
    )
    assert res_off["status"] == "not_now"
    assert "VIVAH-SUP-099a" in res_off["vetoes"]
    assert "season" in res_off["fail_factors"]

    # Even with strong Venus in 1st (Libra) and cancellations ON, adhika is a mahadosha -> NOT cancelled!
    res_on = vc.apply_vivah_cancellations(
        base_v,
        facts=facts,
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations_on=True),
        planets=_base_planets(),
    )
    assert res_on["status"] == "not_now"
    assert "season" in res_on["fail_factors"]

    # North of Bhagirathi + Varsha season: also restored and blocks.
    facts_varsha = {**facts, "sun": "Cancer", "adhika": False, "ritu": "Varsha"}
    res_varsha = vc.apply_vivah_cancellations(
        base_v,
        facts=facts_varsha,
        ctx={"region.north_bhagirathi_or_south_godavari": True},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations_on=False),
        planets=_base_planets(),
    )
    assert res_varsha["status"] == "not_now"
    assert "VIVAH-SUP-099a" in res_varsha["vetoes"]


def test_mahadosha_guard_strict_vs_permissive(sky_dec29):
    jd = sky_dec29.start_jd + 0.5
    # Jupiter combust (planet_state mahadosha) + strong Venus in 1st kendra
    v = {
        "status": "not_now",
        "grade": None,
        "fail_factors": ["planet_state"],
        "contested": [],
        "vetoes": ["VIVAH-SUP-099b"],
    }
    facts = {
        "lagna": "Libra",
        "nav": "Aries",
        "vara": "Monday",
        "nak": "Rohini",
        "karana": "Bava",
        "tnum": 5,
        "tord": 5,
        "day": True,
        "night": False,
        "abhijit": True,
    }
    ctx = {"planet.jupiter_asta": True, "planet.jupiter_or_venus_asta": True}

    strict = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx=ctx,
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations={"mahadosha_guard": "strict"}),
        planets=_base_planets(Jupiter={"is_combust": True}),
    )
    assert strict["status"] == "not_now"
    assert "planet_state" in strict["fail_factors"]

    perm = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx=ctx,
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations={"mahadosha_guard": "permissive"}),
        planets=_base_planets(Jupiter={"is_combust": True}),
    )
    assert perm["status"] == "doable"
    assert any(c["title"] == "Abhijit muhurta" for c in perm["cancellations_applied"])


def test_abhijit_excluded_on_wednesday(sky_dec29):
    jd = sky_dec29.start_jd + 0.5
    v = {
        "status": "not_now",
        "grade": None,
        "fail_factors": ["nakshatra"],
        "contested": [],
        "vetoes": ["VIVAH-087"],
    }
    # Choose lagna Pisces with no strong benefic in kendra and not vargottama
    facts = {
        "lagna": "Pisces",
        "nav": "Aries",
        "vara": "Wednesday",
        "nak": "PurvaPhalguni",
        "karana": "Bava",
        "tnum": 5,
        "tord": 5,
        "day": True,
        "night": False,
        "abhijit": True,
    }
    # Jupiter in Leo (6th from Pisces), Venus in Libra (8th), Mercury combust in Sagittarius (10th)
    res_wed = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(),
        planets=_base_planets(),
    )
    assert res_wed["status"] == "not_now"

    # Same facts on Tuesday -> Abhijit cancels!
    res_tue = vc.apply_vivah_cancellations(
        v,
        facts={**facts, "vara": "Tuesday"},
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(),
        planets=_base_planets(),
    )
    assert res_tue["status"] == "doable"
    assert res_tue["cancellations_applied"][0]["title"] == "Abhijit muhurta"


def test_kendra_vs_kendra_trikona_option(sky_dec29):
    jd = sky_dec29.start_jd + 0.5
    v = {
        "status": "not_now",
        "grade": None,
        "fail_factors": ["vara"],
        "contested": [],
        "vetoes": ["VIVAH-070e"],
    }
    # Lagna Sagittarius: Jupiter in Leo is 9th (trikona), Venus in Libra is 11th, Mercury combust in 1st
    facts = {
        "lagna": "Sagittarius",
        "nav": "Aries",
        "vara": "Tuesday",
        "nak": "Rohini",
        "karana": "Bava",
        "tnum": 5,
        "tord": 5,
        "day": True,
        "night": False,
        "abhijit": False,
    }
    # Arsha default ("kendra"): 9th house is NOT a kendra -> not cancelled
    r_kendra = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations={"blanket_benefic_houses": "kendra"}),
        planets=_base_planets(),
    )
    assert r_kendra["status"] == "not_now"

    # MC 6.89-91 option ("kendra_trikona"): Jupiter in 9th cancels!
    r_kt = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(cancellations={"blanket_benefic_houses": "kendra_trikona"}),
        planets=_base_planets(),
    )
    assert r_kt["status"] == "doable"
    assert "trikona" in r_kt["cancellations_applied"][0]["title"]
    assert "Muhurta Chintamani 6.89-91" in r_kt["cancellations_applied"][0]["source"]


def test_targeted_sun_sign_month_and_jupiter_own_sign(sky_dec29):
    jd = sky_dec29.start_jd + 0.5
    # Pausha with Sun in Capricorn (MC 6.13)
    v_m = {
        "status": "not_now",
        "grade": None,
        "fail_factors": ["masa"],
        "contested": [],
        "vetoes": ["VIVAH-SUP-103b"],
    }
    facts_m = {
        "masa": "Pausha",
        "sun": "Capricorn",
        "adhika": False,
        "hari": False,
        "ritu": "Shishira",
        "lagna": "Pisces",
        "nav": "Aries",
        "vara": "Monday",
        "nak": "Rohini",
        "karana": "Bava",
        "tnum": 5,
        "tord": 5,
        "day": True,
        "night": False,
        "abhijit": False,
    }
    rm = vc.apply_vivah_cancellations(
        v_m,
        facts=facts_m,
        ctx={},
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(),
        planets=_base_planets(),
    )
    assert rm["status"] == "doable"
    assert rm["cancellations_applied"][0]["title"] == "Sun-sign month allowance"

    # Jupiter in Sagittarius (own sign) lifting jupiter_vakra_or_aticara (SRM p.465)
    v_j = {
        "status": "not_now",
        "grade": None,
        "fail_factors": ["planet_state"],
        "contested": [],
        "vetoes": ["VIVAH-SUP-099b"],
    }
    facts_j = {**facts_m, "masa": "Magha", "jup": "Sagittarius"}
    ctx_j = {"planet.jupiter_vakra_or_aticara": True}
    rj = vc.apply_vivah_cancellations(
        v_j,
        facts=facts_j,
        ctx=ctx_j,
        sky=sky_dec29,
        jd=jd,
        cfg=pj.panditji_cfg(),
        planets=_base_planets(
            Jupiter={"sign_idx": 8, "sign": "Sagittarius", "is_combust": False}
        ),
    )
    assert rj["status"] == "doable"
    assert rj["cancellations_applied"][0]["title"] == "Jupiter in own or exalted sign"


def test_godhuli_eastern_default_vs_all_regions_and_pitambara():
    sky_puri = Sky(PURI, datetime.date(2026, 12, 29), 1)
    _rise, sset, _nxt, _ = sky_puri.day_of(sky_puri.start_jd + 0.5)
    jd = sset - 0.002  # ~3 min before sunset, inside Godhuli
    v = {
        "status": "not_now",
        "grade": None,
        "fail_factors": ["vara", "nakshatra"],
        "contested": [],
        "vetoes": ["VIVAH-070e"],
    }
    # Choose lagna Pisces with Moon in Leo (6th -> Pitambara blocks) vs Moon in Cancer (5th -> Pitambara ok)
    facts = {
        "lagna": "Pisces",
        "nav": "Aries",
        "vara": "Tuesday",
        "nak": "PurvaPhalguni",
        "karana": "Bava",
        "tnum": 5,
        "tord": 5,
        "day": True,
        "night": False,
        "abhijit": False,
    }
    # Pitambara blocks when Moon is in 6th (Leo from Pisces)
    r_blocked = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx={"region.name": "kalinga"},
        sky=sky_puri,
        jd=jd,
        cfg=pj.panditji_cfg(),
        planets=_base_planets(
            Moon={"sign_idx": 4, "sign": "Leo"}, Mars={"sign_idx": 2, "sign": "Gemini"}
        ),
    )
    assert r_blocked["status"] == "not_now"

    # Pitambara passes when Moon is in 5th (Cancer) and Mars in 4th (Gemini) -> Godhuli active in Kalinga!
    r_ok = vc.apply_vivah_cancellations(
        v,
        facts=facts,
        ctx={"region.name": "kalinga"},
        sky=sky_puri,
        jd=jd,
        cfg=pj.panditji_cfg(),
        planets=_base_planets(
            Moon={"sign_idx": 3, "sign": "Cancer"},
            Mars={"sign_idx": 2, "sign": "Gemini"},
        ),
    )
    assert r_ok["status"] == "doable"
    assert r_ok["cancellations_applied"][0]["title"] == "Godhuli dusk suspension"


def test_dec29_2026_bhuj_real_windows_on_vs_off(sky_dec29):
    """Real integration check on Tuesday 29 Dec 2026, Bhuj."""
    # 1. Abhijit at 12:45 IST: doable with cancellations ON, not doable when OFF
    dt_abhijit = datetime.datetime(2026, 12, 29, 12, 45, 0, tzinfo=IST)
    r_on = ps.pandit_scan(
        BHUJ, "vivah", when=dt_abhijit, sky=sky_dec29, months=1, limit=5
    )
    r_off = ps.pandit_scan(
        BHUJ,
        "vivah",
        when=dt_abhijit,
        sky=sky_dec29,
        months=1,
        limit=5,
        cancellations_on=False,
    )
    assert r_on["verdict"]["text_status"] == "doable"
    assert len(r_on["verdict"]["cancellations_applied"]) == 1
    assert r_on["verdict"]["cancellations_applied"][0]["title"] == "Abhijit muhurta"
    assert r_off["verdict"]["text_status"] == "not_now"
    assert r_off["verdict"]["cancellations_applied"] == []

    # 2. Night Vishti at 19:00 IST (MC 1.44): doable with default ON, not doable when vishti mode is off
    dt_night = datetime.datetime(2026, 12, 29, 19, 0, 0, tzinfo=IST)
    rn_on = ps.pandit_scan(
        BHUJ, "vivah", when=dt_night, sky=sky_dec29, months=1, limit=5
    )
    rn_voff = ps.pandit_scan(
        BHUJ,
        "vivah",
        when=dt_night,
        sky=sky_dec29,
        months=1,
        limit=5,
        cfg=pj.panditji_cfg(cancellations={"vishti_cancellation_mode": "off"}),
    )
    assert rn_on["verdict"]["text_status"] == "doable"
    assert (
        rn_on["verdict"]["cancellations_applied"][0]["title"]
        == "Vishti first-half at night"
    )
    assert rn_voff["verdict"]["text_status"] == "not_now"

    # 3. 23:55 IST: Mercury is combust in 4th from Virgo lagna -> MUST NOT cancel Tuesday's 7th night muhurta!
    dt_late = datetime.datetime(2026, 12, 29, 23, 55, 0, tzinfo=IST)
    rl = ps.pandit_scan(BHUJ, "vivah", when=dt_late, sky=sky_dec29, months=1, limit=5)
    assert rl["verdict"]["text_status"] == "not_now"
    assert all(
        "Mercury" not in c["title"] for c in rl["verdict"]["cancellations_applied"]
    )


def test_activity_report_json_export_clean_text(sky_dec29):
    """activity_report exposes cancellations_applied in plain language with no internal artifacts."""
    dt = datetime.datetime(2026, 12, 29, 12, 45, 0, tzinfo=IST)
    entry = ar.activity_entry(
        "vivah",
        BHUJ,
        dt,
        birth=None,
        months=1,
        masa_system="amanta",
        cfg=pj.panditji_cfg(),
        use_cache=False,
    )
    assert entry["verdict"]["status"] in ("Doable", "Doable with a caution")
    cancs = entry["verdict"].get("cancellations_applied") or []
    assert len(cancs) == 1
    assert cancs[0]["title"] == "Abhijit muhurta"
    assert "Narada Purana 1.56.512-514" in cancs[0]["source"]
    # No internal process artifacts anywhere in serialized entry
    blob = str(entry)
    for forbidden in (
        "Omniresearch",
        "Rule Architect",
        "VDC-",
        "OCR-W",
        "karana+tithi",
    ):
        assert forbidden not in blob
