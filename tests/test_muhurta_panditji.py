"""Panditji flow: field buckets, genuine questions, defaults, variants."""

from __future__ import annotations

from astrology.panchanga.muhurta.activity_rules.unified import panditji as pj
from astrology.panchanga.muhurta.activity_rules.unified import rule_classifier as rc


def test_bucket_counts_match_the_design():
    b = pj.buckets()
    assert b["field_count"] == 224
    assert b["activity_count"] == 59
    assert b["bucket_counts"] == {
        "AUTO": 99,
        "DEFAULT": 30,
        "GENUINE": 20,
        "DROP": 75,
    }
    assert len(b["fields"]) == 224
    # every artifact caller field is in exactly one bucket
    assert set(b["fields"]) == set(rc.U["caller_field_info"])


def test_questions_per_activity():
    b = pj.buckets()
    assert b["activities_with_zero_questions"] == 51
    assert b["max_questions_on_an_activity"] == 1
    assert b["sum_questions_before"] == 485
    assert b["sum_questions_after"] == 8
    expected = {
        "vivah": ["death"],
        "travel": ["direction"],
        "griha_pravesh_new": [],
        "griha_pravesh_old": [],
        "griha_pravesh_after_travel": ["depart_return"],
        "garbhadhana": ["pregnancy"],
        "simantonnayana": ["pregnancy"],
        "pumsavana": ["pregnancy"],
        "upanayana": [],
        "new_clothes": [],
        "shaving": [],
        "vedarambha": [],
        "keshanta": [],
        "annaprashana": [],
        "dviragamana": ["marriage_date"],
        "bride_entry": ["marriage_date"],
        "upakarma": [],
    }
    for act, qs in expected.items():
        assert pj.questions_for(act) == qs, act
    assert [p["id"] for p in pj.people_for("vivah")] == ["bride", "groom"]
    assert [p["id"] for p in pj.people_for("travel")] == ["doer"]
    assert [p["id"] for p in pj.people_for("annaprashana")] == ["child"]
    assert [p["id"] for p in pj.people_for("simantonnayana")] == ["mother"]
    # No rule on these reads a natal chart, so no Whose-event? card.
    for act in ("griha_pravesh_new", "griha_pravesh_old", "pumsavana"):
        assert pj.people_for(act) == [], act
    cat = b["question_catalog"]
    assert "removed" in cat["tradition"]["ask"]
    assert cat["death"]["title"].startswith("Any death in the close family")
    assert "Not sure" in cat["death"]["ask"]
    assert "removed" in cat["ritukala"]["ask"]
    for row in b["activities"]:
        assert len(row["questions"]) <= 2
        assert "tradition" not in row["questions"]
        assert "ritukala" not in row["questions"]
        assert "travel_kind" not in row["questions"]
        assert "sex" not in row["questions"]
        assert pj.questions_for(row["id"]) == row["questions"]
        assert pj.people_for(row["id"]) == (row.get("people") or [])


def test_t248u_ignores_tradition_and_ritukala_answers():
    ctx = pj.default_ctx(
        "vivah",
        genuine={
            "questions": {
                "tradition": {"veda": "rigveda", "varna": "brahmana"},
                "ritukala": True,
                "travel_kind": "pilgrimage",
                "sex": "male",
                "death": True,
            },
        },
    )
    assert "performer.veda" not in ctx
    assert "performer.varna" not in ctx
    assert "wife.in_rtukala" not in ctx
    assert "travel.kind" not in ctx
    assert "subject.sex" not in ctx
    assert ctx["pratikula.active"] is True


def test_default_ctx_vivah_is_ordinary_and_post_puberty():
    ctx = pj.default_ctx("vivah")
    assert ctx["girl.post_puberty"] is True
    assert ctx["girl.pre_puberty"] is False
    assert ctx["girl.near_puberty"] is False
    assert "marriage.form" not in ctx
    assert ctx.get("marriage.preparations_made") is False
    assert ctx.get("wish.daughter_dear_to_husband") is False
    # no planet or region questions leaked into defaults
    assert not any(k.startswith("planet.") or k.startswith("region.") for k in ctx)


def test_auto_facts_from_activity_and_place():
    bhuj = {"latitude": 23.25, "longitude": 69.67}
    # Bhuj is north of the Godavari and south of the Ganga (band).
    flags = pj.region_flags(23.25, 69.67)
    assert flags["region.ganga_godavari_band"] is True
    assert flags["region.north_bhagirathi_or_south_godavari"] is False
    new = pj.auto_facts("griha_pravesh_new", place=bhuj)
    assert new["entry.type"] == "new"
    assert new["region.ganga_godavari_band"] is True
    old = pj.auto_facts("griha_pravesh_old", place=bhuj)
    assert old["entry.type"] == "old_repaired"
    after = pj.auto_facts("griha_pravesh_after_travel", place=bhuj)
    assert after["entry.type"] == "after_travel"
    # south of the Godavari (Chennai)
    south = pj.region_flags(13.08, 80.27)
    assert south["region.ganga_godavari_band"] is False
    assert south["region.north_bhagirathi_or_south_godavari"] is True


def test_derived_facts_from_birth_and_marriage_dates():
    ctx = pj.build_ctx(
        "bride_entry",
        genuine={
            "questions": {
                "birth": {"date": (2000, 6, 1), "nakshatra": "Rohini"},
                "marriage_date": (2026, 1, 10),
            }
        },
        civil=(2026, 12, 4),
    )
    assert ctx["janma.nakshatra"] == "Rohini"
    assert ctx["birth.one_year_elapsed"] is True
    assert ctx["marriage.more_than_a_month_ago"] is True
    assert ctx["entry.house_is_new"] is True


def test_default_variant_selection_pins_every_group():
    sel = pj.default_variant_selection()
    assert set(sel) == {g["id"] for g in rc.U["groups"]}
    assert len(sel) == 53
    for g in rc.U["groups"]:
        opts = {o["id"] for o in g["options"]}
        assert sel[g["id"]] in opts


def test_late_only_overlay_is_not_the_default():
    """A Dharmasindhu-only overlay loses to implicit NOT_ADOPTED."""
    sel = pj.default_variant_selection()
    assert sel["SUPF-DHS-ANNA-VARA"] == "NOT_ADOPTED"
    # A sutra group is pinned to a sutra option (not silence).
    assert sel["SUPV-VAIKH-NAMA-LIMIT"] in {"FIFTY", "FORTY"}
    assert sel["SUPV-VGRS-TRAVEL-AFTER-MARRIAGE"] in {
        "ONE_NIGHT",
        "THREE_NIGHTS",
        "TWELVE_NIGHTS",
        "YEAR",
    }


def _n_combos(act: str, rite: str, cfg: dict) -> int:
    p = rc.plan(act, rite, ext=cfg.get("include_extended_list_texts", True))
    n = 1
    for _name, opts in rc.dimensions(p, {}, cfg):
        n *= len(opts)
    return n


def test_pinned_vivah_is_one_variant_combination():
    unpinned = rc.default_cfg()
    pinned = pj.panditji_cfg()
    rites = rc.rites("vivah")
    rite = rites[0]
    assert _n_combos("vivah", rite, unpinned) >= 1000
    assert _n_combos("vivah", rite, pinned) == 1
    # the unpinned default config is unchanged
    assert rc.DEFAULT_CFG["variant_selection"] == {}


def test_work_rank_tables():
    assert pj.work_rank("Asvalayana Grhyasutra") == 1
    assert pj.work_rank("Manusmrti") == 2
    assert pj.work_rank("Brhat Samhita (Varahamihira)") == 3
    assert pj.work_rank("Muhurta Chintamani") == 4
    assert pj.work_rank("Nirnayasindhu (Kamalakara)") == 4
    assert pj.work_rank("Samskara Ratnamala (Bhatta Gopinatha Dikshita)") == 5
    assert pj.work_rank("Baudhayaniya Brahmakarmasamuccaya") == 5


def test_chart_from_birth_derives_janma_fields():
    # A known civil instant: 4 Dec 2026 10:00 IST, Bhuj — just the derivation path.
    birth = {
        "year": 1990,
        "month": 6,
        "day": 15,
        "hour": 10,
        "minute": 0,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 23.25,
        "longitude": 69.67,
    }
    ch = pj.chart_from_birth(birth)
    assert ch["events.birth"] == (1990, 6, 15)
    assert ch["janma.nakshatra"] in {
        "Ashvini",
        "Bharani",
        "Krittika",
        "Rohini",
        "Mrigashira",
        "Ardra",
        "Punarvasu",
        "Pushya",
        "Ashlesha",
        "Magha",
        "PurvaPhalguni",
        "UttaraPhalguni",
        "Hasta",
        "Chitra",
        "Swati",
        "Vishakha",
        "Anuradha",
        "Jyeshtha",
        "Mula",
        "PurvaAshadha",
        "UttaraAshadha",
        "Shravana",
        "Dhanishtha",
        "Shatabhisha",
        "PurvaBhadrapada",
        "UttaraBhadrapada",
        "Revati",
    }
    assert ch["janma.moon_sign"] in {
        "Aries",
        "Taurus",
        "Gemini",
        "Cancer",
        "Leo",
        "Virgo",
        "Libra",
        "Scorpio",
        "Sagittarius",
        "Capricorn",
        "Aquarius",
        "Pisces",
    }
    assert 1 <= int(ch["janma.tithi_number"]) <= 30


def test_ctx_from_people_fills_janma_and_skips_when_absent():
    none = pj.ctx_from_people("travel", {})
    assert "janma.nakshatra" not in none
    birth = {
        "year": 1990,
        "month": 6,
        "day": 15,
        "hour": 6,
        "minute": 0,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 23.25,
        "longitude": 69.67,
        "gender": "Male",
    }
    ctx = pj.ctx_from_people("travel", {"doer": birth}, civil=(2026, 12, 4))
    assert "janma.nakshatra" in ctx
    assert ctx["subject.sex"] == "male"
    assert ctx["birth.one_year_elapsed"] is True


def test_bride_and_groom_year_ordinals_are_separate():
    bride = {
        "year": 1998,
        "month": 5,
        "day": 12,
        "hour": 10,
        "minute": 15,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "gender": "female",
    }
    groom = {
        "year": 1995,
        "month": 11,
        "day": 3,
        "hour": 8,
        "minute": 30,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "gender": "male",
    }
    ctx = pj.ctx_from_people(
        "vivah",
        {"bride": bride, "groom": groom},
        civil=(2026, 12, 4),
        place={
            "latitude": 23.2472446,
            "longitude": 69.668339,
            "timezone": "Asia/Kolkata",
        },
    )
    # Bride: 28y 6m → 29th year (odd). Groom: 31y 1m → 32nd year (even).
    assert ctx["girl.year_ordinal_from_birth"] == 29
    assert ctx["groom.year_ordinal_from_birth"] == 32
    assert ctx["subject.year_ordinal_from_birth"] == 29


def test_auto_sky_facts_bhuj():
    """Planet, eclipse, kshaya, parva and Vishnu-sleep facts from the engine."""
    import datetime

    from astrology.panchanga.muhurta.activity_rules.unified.auto_sky import (
        sky_auto_facts,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.rule_windows import (
        rule_facts,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

    bhuj = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata"}
    sky = Sky(bhuj, datetime.date(2026, 11, 20), 30)
    # 4 Dec 2026 10:00 IST = local midnight of 4 Dec (14 days after 20 Nov) + 10h.
    s = sky.start_jd + 14 + 10 / 24.0
    assert sky.day_of(s)[3] == (2026, 12, 4)
    f = rule_facts(sky, s, "amanta")
    auto = sky_auto_facts(sky, s, f)
    # Vishnu's sleep and adhika already on rule_facts; Jupiter-in-Leo is facts['jup'].
    assert "hari" in f
    assert "adhika" in f
    assert f["jup"] in (
        "Aries",
        "Taurus",
        "Gemini",
        "Cancer",
        "Leo",
        "Virgo",
        "Libra",
        "Scorpio",
        "Sagittarius",
        "Capricorn",
        "Aquarius",
        "Pisces",
    )
    # Combustion / retrograde / Venus side are booleans or known choices.
    assert isinstance(auto["planet.jupiter_asta"], bool)
    assert isinstance(auto["planet.venus_asta"], bool)
    assert isinstance(auto["planet.jupiter_vakra_or_aticara"], bool)
    assert auto["venus.visible_side"] in ("east", "west")
    assert isinstance(auto["venus.in_own_friend_or_exaltation_sign"], bool)
    assert isinstance(auto["day.has_eclipse"], bool)
    assert isinstance(auto["day.has_solar_eclipse"], bool)
    if auto["day.has_solar_eclipse"]:
        assert auto["day.has_eclipse"] is True
    assert isinstance(auto["masa.is_kshaya"], bool)
    assert auto["masa.is_kshaya"] is False or auto["masa.is_kshaya"] is True
    # A kshaya month is not an adhika month.
    if auto["masa.is_kshaya"]:
        assert f["adhika"] is False
    assert 13 <= auto["paksha_days"] <= 16
    assert isinstance(auto["day.tithi_kshaya"], bool)
    assert isinstance(auto["tithi.is_kshaya"], bool)
    assert isinstance(auto["day.is_surya_sankranti"], bool)
    assert auto["day.is_surya_sankranti"] == bool(f["sankranti"])
    assert isinstance(auto["day.is_vrata_day"], bool)
    assert isinstance(auto["day.pradosha"], bool)
    assert isinstance(auto["period.holashtaka"], bool)
    # 10:00 IST is daytime; pradosha (evening of trayodashi) is off unless it is night.
    if f.get("day"):
        assert auto["sun.has_risen"] is True
    # auto_facts with a sky fills the same keys; without a sky it does not invent them.
    with_sky = pj.auto_facts("vivah", facts=f, place=bhuj, sky=sky, s=s)
    assert with_sky["planet.jupiter_asta"] == auto["planet.jupiter_asta"]
    assert with_sky["day.has_eclipse"] == auto["day.has_eclipse"]
    without = pj.auto_facts("vivah", facts=f, place=bhuj)
    assert "planet.jupiter_vakra_or_aticara" not in without


def test_direction_from_city_bhuj():
    from astrology.panchanga.muhurta.activity_rules.unified.direction import (
        direction_from_city,
        normalize_direction,
    )

    bhuj = (23.2472446, 69.668339)
    assert direction_from_city(*bhuj, "Mumbai") == "south"
    assert direction_from_city(*bhuj, "Bombay") == "south"
    assert direction_from_city(*bhuj, "Delhi") == "east"
    assert direction_from_city(*bhuj, "Karachi") == "west"
    assert direction_from_city(*bhuj, "Not A Real City") is None
    assert normalize_direction("East") == "east"
    assert normalize_direction("NORTH") == "north"
    # auto_facts derives dir from the city when no cardinal is given
    ctx = pj.auto_facts(
        "travel",
        place={"latitude": bhuj[0], "longitude": bhuj[1]},
        ctx={"_destination_city": "Mumbai"},
    )
    assert ctx["dir"] == "south"
    # a typed direction wins over the city
    ctx = pj.build_ctx(
        "travel",
        place={"latitude": bhuj[0], "longitude": bhuj[1]},
        genuine={"questions": {"direction": "East", "destination_city": "Mumbai"}},
    )
    assert ctx["dir"] == "east"


def test_bride_entry_uses_wedding_date_as_departure():
    assert pj.questions_for("bride_entry") == ["marriage_date"]
    ctx = pj.default_ctx(
        "bride_entry",
        genuine={"questions": {"marriage_date": (2026, 1, 10)}},
    )
    ctx = pj.auto_facts("bride_entry", ctx=ctx)
    assert ctx["events"]["marriage"] == (2026, 1, 10)
    assert ctx["events"]["departure"] == (2026, 1, 10)


def test_almanac_layer_bhuj():
    import datetime

    from astrology.panchanga.muhurta.activity_rules.unified.almanac import (
        almanac_for_day,
        clip_text_window,
        overlay_windows,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

    bhuj = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata"}
    sky = Sky(bhuj, datetime.date(2026, 11, 20), 30)
    s = sky.start_jd + 14 + 10 / 24.0
    day = almanac_for_day(sky, s)
    assert day["civil"] == (2026, 12, 4)
    assert day["vara_idx"] == 5  # Friday
    kinds = {r["kind"] for r in day["intervals"]}
    for k in (
        "rahu_kaal",
        "yamaganda",
        "gulika",
        "dur_muhurta",
        "varjyam",
        "abhijit",
        "choghadiya",
    ):
        assert k in kinds, k
    rahu = [r for r in day["intervals"] if r["kind"] == "rahu_kaal"]
    assert len(rahu) == 1
    assert rahu[0]["good"] is False
    abhijit = [r for r in day["intervals"] if r["kind"] == "abhijit"]
    assert len(abhijit) == 1
    assert abhijit[0]["good"] is True
    # Friday Rahu Kaal is the 4th of 8 day parts.
    rise, sset = day["rise"], day["sunset"]
    assert abs(rahu[0]["start"] - (rise + 3 * (sset - rise) / 8)) < 1e-9
    # A day-long text window is split; almanac-good pieces avoid Rahu etc.
    subs = clip_text_window(rise, sset, day, on=True)
    good = [x for x in subs if x["almanac_good"]]
    bad = [x for x in subs if x["almanac_good"] is False]
    assert good, subs
    assert bad, subs
    assert any("Rahu Kaal" in x["avoided"] for x in bad)
    assert any("Abhijit" in x["preferred"] for x in good)
    off = clip_text_window(rise, sset, day, on=False)
    assert len(off) == 1 and off[0]["almanac_good"] is None
    over = overlay_windows(
        [{"start": rise, "end": sset, "status": "doable"}], sky, on=True
    )
    assert over[0]["almanac_good"] is True
    assert over[0]["subwindows"]


def test_sarvakala_eke_is_not_the_default():
    from astrology.panchanga.muhurta.activity_rules.unified.panditji import (
        default_variant_selection,
    )

    sel = default_variant_selection()
    assert sel["SUPV-ASVGS-VIVAH-SARVAKALA"] == "NOT_ADOPTED"
    assert sel["SUPV-SRM-VIVAH-SARVAKALA"] == "RESTRICTED_GOPINATHA"


def _load_pandit_scan_golden():
    import json
    from pathlib import Path

    return json.loads(
        (Path(__file__).parent / "goldens" / "pandit_scan_bhuj.json").read_text()
    )


def _assert_jd(got, expected, label):
    assert abs(float(got) - float(expected)) < 1e-9, f"{label}: {got} != {expected}"


def _assert_windows(got, expected, label):
    assert len(got) == len(expected), (label, len(got), len(expected), got, expected)
    for i, (g, e) in enumerate(zip(got, expected, strict=True)):
        _assert_jd(g["start"], e["start"], f"{label}[{i}].start")
        _assert_jd(g["end"], e["end"], f"{label}[{i}].end")
        assert g["start_ist"] == e["start_ist"], (
            label,
            i,
            g["start_ist"],
            e["start_ist"],
        )
        assert g["end_ist"] == e["end_ist"], (label, i, g["end_ist"], e["end_ist"])
        assert g.get("status") == e.get("status"), (label, i)
        assert (g.get("preferred") or []) == (e.get("preferred") or []), (label, i)
        assert g.get("almanac_good") == e.get("almanac_good"), (label, i)


def _assert_why(got, expected):
    keys = ("ok", "caution", "dimension", "detail", "text", "id")
    gs = [{k: i.get(k) for k in keys} for i in got]
    es = [{k: i.get(k) for k in keys} for i in expected]
    assert gs == es


def _assert_scan_matches_golden(r, expected):
    assert list(r["civil"]) == expected["civil"]
    _assert_jd(r["now_jd"], expected["now_jd"], "now_jd")
    ev, av = expected["verdict"], r["verdict"]
    assert av["status"] == ev["status"]
    assert av["text_status"] == ev["text_status"]
    _assert_why(av["why"], ev["why"])
    _assert_windows(r["windows"], expected["windows"], "windows")
    assert set(r["rites"]) == set(expected["rites"])
    for k, evr in expected["rites"].items():
        gr = r["rites"][k]
        assert gr["verdict"]["status"] == evr["status"], k
        assert gr["verdict"]["text_status"] == evr["text_status"], k
        _assert_windows(gr["windows"], evr["windows"], f"rites.{k}")


def test_why_list_names_dimension_and_text():
    import datetime
    from zoneinfo import ZoneInfo

    from astrology.panchanga.muhurta.activity_rules.unified.pandit_scan import (
        _at,
        why_from_verdict,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.panditji import (
        build_ctx,
        panditji_cfg,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

    bhuj = {
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "timezone": "Asia/Kolkata",
    }
    sky = Sky(bhuj, datetime.date(2026, 12, 4), 3)
    now = (
        datetime.datetime(
            2026, 12, 4, 10, 0, tzinfo=ZoneInfo("Asia/Kolkata")
        ).timestamp()
        / 86400
        + 2440587.5
    )
    v = _at(
        sky,
        "vivah",
        "marriage",
        now,
        build_ctx("vivah", place=bhuj),
        panditji_cfg(),
        "amanta",
    )
    why = why_from_verdict(
        v,
        next_windows=[
            {
                "start_ist": "2026-12-04T12:41:21.855350+05:30",
                "end_ist": "2026-12-04T13:02:56.156839+05:30",
            }
        ],
    )
    # Friday morning is not accepted; the status is not_now or contested,
    # but the Why line is plain and names the next good time.
    assert v["status"] in {"contested", "not_now"}
    assert any(
        "weekday" in i["dimension"]
        and "Friday morning" in i["detail"]
        and "next good time" in i["detail"]
        and "12:41" in i["detail"]
        for i in why
    ), why
    assert all(
        "texts disagree" not in i["detail"]
        and "fails on " not in i["detail"]
        and "_" not in i["dimension"]
        and "+" not in i["dimension"]
        for i in why
    )
    assert any(i["ok"] and i["text"] for i in why)


def test_coarse_skip_matches_full_travel_scan():
    """Skipping coarse veto spans keeps the doable windows of a full scan.

    A full cut-by-cut 12-month travel scan at Bhuj 4 Dec 2026 10:00 IST
    (skip_coarse=False) was 250.3s, 120 days, and produced the three
    windows below. The same scan with skip_coarse=True was 188.9s and
    byte-identical on start/end JDs, IST strings, grade, preferred, and
    almanac_good.
    """
    import datetime
    from zoneinfo import ZoneInfo

    from astrology.panchanga.muhurta.activity_rules.unified.pandit_scan import (
        pandit_scan,
    )

    bhuj = {
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "timezone": "Asia/Kolkata",
    }
    when = datetime.datetime(2026, 12, 4, 10, 0, tzinfo=ZoneInfo("Asia/Kolkata"))
    r = pandit_scan(
        bhuj, "travel", when=when, almanac_on=True, months=12, limit=3, skip_coarse=True
    )
    expected = [
        {
            "start": 2461497.809154295,
            "end": 2461497.823310982,
            "start_ist": "2027-04-02T12:55:10.931079+05:30",
            "end_ist": "2027-04-02T13:15:34.068842+05:30",
            "preferred": ["Abhijit", "Shubh"],
            "almanac_good": True,
            "status": "doable",
        },
        {
            "start": 2461497.7306315764,
            "end": 2461497.744578773,
            "start_ist": "2027-04-02T11:02:06.568199+05:30",
            "end_ist": "2027-04-02T11:22:11.606000+05:30",
            "preferred": ["Amrit"],
            "almanac_good": True,
            "status": "doable",
        },
        {
            "start": 2461498.162361588,
            "end": 2461498.193905555,
            "start_ist": "2027-04-02T21:23:48.041191+05:30",
            "end_ist": "2027-04-02T22:09:13.439967+05:30",
            "preferred": ["Labh"],
            "almanac_good": True,
            "status": "doable",
        },
    ]
    assert r["days_scanned"] == 120
    _assert_windows(r["windows"], expected, "travel-12m-skip")


def test_planet_state_tie_stays_contested():
    """Planet-state disagreements are time-varying, not a standing caution."""
    import datetime
    from zoneinfo import ZoneInfo

    from astrology.panchanga.muhurta.activity_rules.unified.pandit_scan import (
        _at,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.panditji import (
        build_ctx,
        panditji_cfg,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

    bhuj = {
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "timezone": "Asia/Kolkata",
    }
    # First Labh window that appeared when planet_state was wrongly demoted.
    jd = 2461447.427614948
    sky = Sky(bhuj, datetime.date(2027, 2, 8), 8)
    v = _at(
        sky,
        "travel",
        "travel",
        jd,
        build_ctx("travel", place=bhuj),
        panditji_cfg(),
        "amanta",
    )
    assert v["status"] == "contested"
    assert "planet_state" in (v.get("contested") or ())
    assert not v.get("_cautions")


def test_short_sky_is_not_cached_as_12_month_scan():
    """A 3-day prebuilt sky must not be served as the 12-month result."""
    import datetime
    from zoneinfo import ZoneInfo

    from astrology.panchanga.muhurta.activity_rules.unified.pandit_scan import (
        pandit_scan,
    )
    from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky

    bhuj = {
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "timezone": "Asia/Kolkata",
    }
    when = datetime.datetime(2026, 12, 4, 10, 0, tzinfo=ZoneInfo("Asia/Kolkata"))
    short = Sky(bhuj, datetime.date(2026, 12, 4), 3)
    pandit_scan(
        bhuj,
        "vivah",
        when=when,
        almanac_on=True,
        months=12,
        limit=3,
        sky=short,
        cancellations_on=False,
    )
    r = pandit_scan(
        bhuj,
        "vivah",
        when=when,
        almanac_on=True,
        months=12,
        limit=3,
        cancellations_on=False,
    )
    assert len(r["windows"]) == 3
    assert abs(r["windows"][1]["start"] - 2461384.760536333) < 1e-9


def test_pandit_scan_vivah_bhuj():
    import datetime
    from zoneinfo import ZoneInfo

    from astrology.panchanga.muhurta.activity_rules.unified.pandit_scan import (
        pandit_scan,
    )

    bhuj = {
        "latitude": 23.2472446,
        "longitude": 69.668339,
        "timezone": "Asia/Kolkata",
    }
    when = datetime.datetime(2026, 12, 4, 10, 0, tzinfo=ZoneInfo("Asia/Kolkata"))
    r = pandit_scan(bhuj, "vivah", when=when, almanac_on=True, months=12, limit=3)
    assert r["civil"] == (2026, 12, 4)
    assert r["add_birth_details"] is True
    assert r["almanac_on"] is True
    assert r["verdict"]["status"] in {
        "doable",
        "doable_with_caution",
        "not_doable",
    }
    assert r["verdict"]["why"], r["verdict"]
    assert "ist" in r["verdict"]
    # whole event plus each rite
    assert set(r["rites"]) == {"marriage", "groom_goes_to_bride"}
    assert len(r["windows"]) <= 3
    # next windows are in IST and after the chosen instant
    for w in r["windows"]:
        assert w["end"] > r["now_jd"]
        assert "+05:30" in w["start_ist"] or "+0530" in w["start_ist"].replace(":", "")
        assert "start_ist" in w and "end_ist" in w
    assert r["timings"]["total_ms"] > 0
    assert "sky_ms" in r["timings"]
    # A second activity still returns a shaped result.
    t = pandit_scan(bhuj, "travel", when=when, almanac_on=True, months=1, limit=3)
    assert t["activity"] == "travel"
    assert t["verdict"]["why"] is not None
    # Python / Dart window parity goldens (byte-stable JDs, Why, rites).
    gold = _load_pandit_scan_golden()
    r_base = pandit_scan(
        bhuj,
        "vivah",
        when=when,
        almanac_on=True,
        months=12,
        limit=3,
        cancellations_on=False,
    )
    _assert_scan_matches_golden(r_base, gold["vivah"])
    _assert_scan_matches_golden(t, gold["travel"])
    # Two people: age is a caution, not a veto of every date. The next
    # windows stay the same as the no-people scan.
    two = pandit_scan(
        bhuj,
        "vivah",
        when=when,
        people={
            "bride": {
                "year": 1998,
                "month": 5,
                "day": 12,
                "hour": 10,
                "minute": 15,
                "second": 0,
                "timezone": "Asia/Kolkata",
                "latitude": 23.2472446,
                "longitude": 69.668339,
                "gender": "female",
            },
            "groom": {
                "year": 1995,
                "month": 11,
                "day": 3,
                "hour": 8,
                "minute": 30,
                "second": 0,
                "timezone": "Asia/Kolkata",
                "latitude": 23.2472446,
                "longitude": 69.668339,
                "gender": "male",
            },
        },
        almanac_on=True,
        months=12,
        limit=3,
    )
    assert len(two["windows"]) == len(r["windows"]) == 3
    for a, b in zip(two["windows"], r["windows"], strict=True):
        assert a["start"] == b["start"]
        assert a["end"] == b["end"]
    assert two["verdict"]["caution"] is True
    age = [i for i in two["verdict"]["why"] if i["dimension"] == "age"]
    assert any(i.get("caution") for i in age)
    assert all(i["ok"] or i.get("caution") for i in age)
    assert any("odd year of the bride" in i["detail"] for i in age)
    assert all("texts disagree" not in i["detail"] for i in two["verdict"]["why"])


_CHART_FIELDS_EXACT = {
    "subject.sex",
    "child.sex",
    "am",
    "ams",
    "amo",
    "bday",
    "birth.sutaka_ended",
    "child.over_five_years",
    "child.day_of_month_ordinal",
    "child.fortnight_ordinal",
}


def _is_chart_field(name: str) -> bool:
    return (
        name.startswith(("janma.", "couple.", "birth.one"))
        or name in _CHART_FIELDS_EXACT
        or name.endswith("year_ordinal_from_birth")
    )


def _chart_atoms(ast, out: set) -> None:
    if not isinstance(ast, list):
        return
    if ast and isinstance(ast[0], str):
        op = ast[0]
        if op in ("janma", "moonhouse"):
            out.add(op)
        if op == "dc" and len(ast) > 1 and ast[1] == "birth":
            out.add("dc_birth")
        if op in ("yr", "joff"):
            out.add(op)
        if (
            op in ("in", ">", "<", ">=", "<=", "cmp", "flag")
            and len(ast) > 1
            and isinstance(ast[1], str)
            and _is_chart_field(ast[1])
        ):
            out.add(ast[1])
    for x in ast:
        _chart_atoms(x, out)


def chart_need_by_activity() -> dict[str, list[str]]:
    """Natal-chart atoms read by each activity's clauses under the panditji
    default variants. An empty list means no rule reads a chart."""
    from astrology.panchanga.muhurta.activity_rules.unified import rule_classifier as rc

    sel = pj.default_variant_selection()
    member = {}
    for g in rc.U["groups"]:
        for o in g["options"]:
            for cid in o.get("member_clause_ids") or ():
                member[cid] = (g["id"], o["id"])
    out = {}
    for act, blk in rc.U["activities"].items():
        atoms: set = set()
        for c in blk["clauses"]:
            v = c.get("variant") or {}
            g = (
                (v.get("group"), v.get("option"))
                if v.get("group")
                else member.get(c["id"])
            )
            if g and g[0] in sel and sel[g[0]] != g[1]:
                continue
            _chart_atoms(c["ast"], atoms)
        out[act] = sorted(atoms)
    return out


def test_whose_event_card_only_where_a_rule_reads_a_chart():
    need = chart_need_by_activity()
    assert len(need) == 59
    with_chart = sorted(a for a, v in need.items() if v)
    assert len(with_chart) == 28
    for act, atoms in need.items():
        assert bool(pj.people_for(act)) == bool(atoms), act
