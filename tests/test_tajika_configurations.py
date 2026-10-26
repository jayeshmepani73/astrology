"""Worked examples from Hayanaratna ch.3 (Gansten tr.), each cited."""

import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "tajcfg",
    pathlib.Path(__file__).resolve().parents[1] / "astrology/tajika/configurations.py",
)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
C = _m.TajikaChart

gairi_kamboola = _m.gairi_kamboola
khallasara = _m.khallasara
radda = _m.radda
duhphali_kuttha = _m.duhphali_kuttha
dutthottha_davira = _m.dutthottha_davira
tambira = _m.tambira
ikkavala_induvara = _m.ikkavala_induvara
decan_lord = _m.decan_lord
hadda_lord = _m.hadda_lord
navamsa_lord = _m.navamsa_lord
nakta = _m.nakta
yamaya = _m.yamaya
manau = _m.manau
kamboola = _m.kamboola
analyze = _m.analyze

S = {
    n: i * 30
    for i, n in enumerate(
        [
            "Ari",
            "Tau",
            "Gem",
            "Can",
            "Leo",
            "Vir",
            "Lib",
            "Sco",
            "Sag",
            "Cap",
            "Aqu",
            "Pis",
        ]
    )
}


def lons(**kw):
    return {k: S[v[0]] + v[1] for k, v in kw.items()}


FAR = {}  # helpers placed out of the way only when explicitly given


def test_tables():
    assert decan_lord(S["Ari"] + 15) == "Sun" and decan_lord(S["Tau"] + 1) == "Mercury"
    assert hadda_lord(S["Ari"] + 3) == "Jupiter"  # ST 1.33
    assert navamsa_lord(S["Tau"] + 1) == "Saturn"  # Capricorn navamsa


def test_strength_20_point_yadava():  # Hayanaratna 3.3, TYS 6.10
    c = C(lons(Sun=("Leo", 2), Mars=("Sco", 16)))
    r = c.relation("Sun", "Mars")
    assert r["type"] == "itthasala_ongoing" and abs(r["strength20"] - 4 / 3) < 1e-12
    assert r["days_remaining_yadava"] == 168
    assert (
        C(lons(Sun=("Leo", 2), Mars=("Sco", 16)), orb_mode="moiety").relation(
            "Sun", "Mars"
        )["type"]
        == "itthasala_future_beyond_orb"
    )


def test_future_vamana_boundary():  # Venus end Aquarius, Jupiter 4 Pisces
    r = C(lons(Venus=("Aqu", 29.5), Jupiter=("Pis", 4))).relation("Venus", "Jupiter")
    assert r["type"] == "itthasala_future_boundary"


def test_future_beyond_orb_tys_6_11():
    assert (
        C(lons(Venus=("Can", 5), Mars=("Pis", 17))).relation("Venus", "Mars")["type"]
        == "itthasala_future_beyond_orb"
    )


def test_isarapha_and_one_degree():  # TBh 4.10
    assert (
        C(lons(Mercury=("Gem", 16.5), Jupiter=("Sag", 16))).relation(
            "Mercury", "Jupiter"
        )["type"]
        == "itthasala_within_one_degree_past"
    )
    assert (
        C(lons(Mercury=("Gem", 17), Jupiter=("Sag", 16))).relation(
            "Mercury", "Jupiter"
        )["type"]
        == "isarapha"
    )
    r = C(lons(Mercury=("Gem", 28), Jupiter=("Sag", 16))).relation("Mercury", "Jupiter")
    assert r["type"] == "separated_beyond_orb"  # 12 deg > 9: Yadava 6.13 'good'


def test_nakta_st_2_26():
    c = C(lons(Mercury=("Leo", 10), Jupiter=("Pis", 12), Moon=("Sag", 11)))
    assert nakta(c, "Mercury", "Jupiter")["formed"]


def test_nakta_tys_6_15_alternate():
    c = C(lons(Jupiter=("Pis", 12), Mercury=("Vir", 2), Moon=("Can", 7)))
    r = nakta(c, "Jupiter", "Mercury")
    assert not r["formed"] and r["alternate_matches"]


def test_yamaya_st_2_29():
    c = C(lons(Venus=("Ari", 16), Moon=("Tau", 6), Jupiter=("Can", 10)))
    assert yamaya(c, "Venus", "Moon")["formed"]


def test_manau_tys_6_20():
    for mars in (11, 9):
        c = C(lons(Mercury=("Vir", 10), Jupiter=("Pis", 17), Mars=("Gem", mars)))
        assert manau(c, "Mercury", "Jupiter")["formed"]
    c = C(lons(Venus=("Can", 15), Moon=("Tau", 10), Mars=("Tau", 16)))
    assert manau(c, "Moon", "Venus")["formed"]


def test_kamboola_superior_superior_st_2_48():
    c = C(lons(Mars=("Ari", 20), Sun=("Ari", 17), Moon=("Can", 14)))
    r = kamboola(c, "Mars", "Sun")
    assert (
        r["formed"]
        and r["moon_with_both"]
        and set(r["grades"].values()) == {"superior/superior"}
    )


def test_gairi_st_2_58():
    c = C(lons(Sun=("Ari", 8), Mars=("Aqu", 12), Moon=("Vir", 29.5), Saturn=("Lib", 5)))
    r = gairi_kamboola(c, "Sun", "Mars")
    assert r["formed"] and r["target"] == "Saturn" and r["auspicious"]


def test_khallasara_example():
    c = C(lons(Sun=("Ari", 4), Jupiter=("Aqu", 5), Moon=("Vir", 29.5)))
    r = khallasara(c, "Sun", "Jupiter")
    assert r["formed"] and not r["alternate_jirnatajika"]


def test_radda_examples():
    asc = S["Ari"] + 1
    c = C(
        lons(
            Mars=("Vir", 10), Jupiter=("Vir", 10), Sun=("Vir", 10), Saturn=("Vir", 10)
        ),
        asc_lon=asc,
    )
    assert radda(c, "Mars", "Jupiter")["formed"]
    c = C(lons(Mars=("Pis", 10), Jupiter=("Cap", 10)), asc_lon=asc)
    assert radda(c, "Mars", "Jupiter")["tbh_4_26_timing"] == "delay_then_success"
    c = C(lons(Mars=("Can", 10), Jupiter=("Pis", 10)), asc_lon=asc)
    assert radda(c, "Mars", "Jupiter")["tbh_4_26_timing"] == "success_then_destruction"


def test_duhphali_tbh_4_27():
    c = C(lons(Mars=("Ari", 12), Moon=("Aqu", 10)))
    assert duhphali_kuttha(c, "Mars", "Moon")["formed"]


def test_dutthottha_jirnatajika():
    c = C(lons(Sun=("Lib", 7), Saturn=("Ari", 9), Mars=("Ari", 6)))
    assert any(m["form"] == 1 for m in dutthottha_davira(c, "Sun", "Saturn")["matches"])
    c = C(lons(Sun=("Lib", 7), Saturn=("Ari", 9), Mars=("Ari", 6), Jupiter=("Ari", 5)))
    assert any(m["form"] == 2 for m in dutthottha_davira(c, "Sun", "Saturn")["matches"])


def test_tambira_hayanasindhu_needs_true_speed():
    pos = lons(Venus=("Can", 2), Saturn=("Aqu", 29), Jupiter=("Pis", 5))
    st = {
        "Saturn": {"speed_deg_per_day": 0.12},
        "Jupiter": {"speed_deg_per_day": 0.05},
        "Venus": {"speed_deg_per_day": 1.2},
    }
    assert tambira(C(pos, states=st), "Venus", "Saturn")["formed"]
    assert not tambira(C(pos), "Venus", "Saturn")["formed"]  # mean order: Saturn slower


def test_ikkavala_uses_houses_from_lagna():
    pos = lons(
        Sun=("Ari", 1),
        Moon=("Tau", 1),
        Mars=("Can", 1),
        Mercury=("Leo", 1),
        Jupiter=("Lib", 1),
        Venus=("Sco", 1),
        Saturn=("Cap", 1),
    )
    assert ikkavala_induvara(C(pos, asc_lon=S["Ari"]))["ikkavala"]
    assert not ikkavala_induvara(C(pos, asc_lon=S["Pis"]))["ikkavala"]


def test_analyze_runs():
    c = C(
        lons(
            Sun=("Ari", 1),
            Moon=("Tau", 1),
            Mars=("Can", 1),
            Mercury=("Leo", 1),
            Jupiter=("Lib", 1),
            Venus=("Sco", 1),
            Saturn=("Cap", 1),
        ),
        asc_lon=0,
    )
    assert "kamboola" in analyze(c, "Mars", "Saturn")


def test_neutral_neutral_junction_st_2_43():  # all at 10 deg: decan junction
    c = C(lons(Mars=("Leo", 10), Venus=("Aqu", 10), Moon=("Lib", 10)))
    assert c.dignity("Mars") == "neutral" and c.dignity("Moon") == "neutral"


def test_engine_and_wrapper_delegate():
    import pytest

    pytest.importorskip("jpl_moshier_ephemeris")
    from astrology.tajika.yogas import TajikaYogaEngine

    pos = lons(
        Mars=("Ari", 20),
        Sun=("Ari", 17),
        Moon=("Can", 14),
        Mercury=("Gem", 3),
        Jupiter=("Sag", 3),
        Venus=("Lib", 3),
        Saturn=("Cap", 3),
    )
    names = TajikaYogaEngine().calculate_all_yogas(
        "Mars", "Sun", {"planets": pos, "asc_lon": 1.0}
    )
    assert "Kamboola" in names and "Ithasala" in names


def test_engine_canonical_helper():
    import pytest

    pytest.importorskip("jpl_moshier_ephemeris")
    from astrology.yogas import engine

    cls = [
        v
        for v in vars(engine).values()
        if isinstance(v, type) and hasattr(v, "_tajika_canonical")
    ][0]
    obj = cls.__new__(cls)
    # Aries lagna: L=Mars, K(10th)=Saturn. Mars 20 Aries, Saturn 25 Capricorn, Moon 14 Cancer.
    pos = lons(
        Mars=("Ari", 20),
        Saturn=("Cap", 25),
        Moon=("Can", 14),
        Sun=("Gem", 3),
        Mercury=("Gem", 5),
        Jupiter=("Vir", 3),
        Venus=("Leo", 29),
    )
    ctx = {
        "planets": pos,
        "asc_lon": 1.0,
        "asc_sign": 0,
        "asc_lord": "Mars",
        "planetary_states": {},
    }
    r = obj._tajika_canonical(ctx, "itthasala")
    assert r and r["pair"] == ("Mars", "Saturn") and r["type"] == "itthasala_ongoing"
    assert obj._tajika_canonical(ctx, "kamboola")["is_formed"]


def test_orb_modes_tys_6_21():
    """TYS 6.20-22 (quoted in Hayanaratna 3.7, Manau): Venus 8 deg, Jupiter 16 deg Pisces.

    Gap 8 deg; Venus (swifter) orb 7, Jupiter 9, half-sum 8.
    Default swifter_own (TN comm. on 2.5-6; HR 3.3) -> no ithasala, only future.
    either_own (larger orb) -> ithasala; moiety/half-sum (MODERN) -> ithasala exactly at boundary.
    TENSION: Manau destroys an existing ithasala (TYS 6.19), so Yadava's example seems to
    presuppose one at 8 deg, which the default does not give. The verse only says
    'no success', so this weighs against the default but does not disprove it.
    """
    pos = lons(Venus=("Pis", 8), Jupiter=("Pis", 16))
    assert (
        C(pos).relation("Venus", "Jupiter")["type"] == "itthasala_future_beyond_orb"
    )  # default swifter_own
    assert (
        C(pos, orb_mode="either_own").relation("Venus", "Jupiter")["type"]
        == "itthasala_ongoing"
    )
    assert (
        C(pos, orb_mode="moiety").relation("Venus", "Jupiter")["type"]
        == "itthasala_ongoing"
    )


def test_swifter_own_gap_equal_orb_inside():
    """TN comm. 2.5-6: gap equal to the swifter's orb counts. Mercury 10, Jupiter 17 Pisces (HR 3.7 1st ex.)."""
    pos = lons(Mercury=("Pis", 10), Jupiter=("Pis", 17))
    assert C(pos).relation("Mercury", "Jupiter")["type"] == "itthasala_ongoing"


def test_ikkavala_yadava_option():
    pos = lons(
        Sun=("Ari", 1),
        Moon=("Gem", 1),
        Mars=("Can", 1),
        Mercury=("Leo", 1),
        Jupiter=("Lib", 1),
        Venus=("Sco", 1),
        Saturn=("Cap", 1),
    )
    r = ikkavala_induvara(
        C(pos, asc_lon=0), "Mars", "Saturn"
    )  # Mars H4, Saturn H10, 7th aspect
    assert not r["ikkavala"] and r["yadava"]["ikkavala"]  # Moon in H3 breaks ST form
    r2 = ikkavala_induvara(C(pos, asc_lon=0, ikkavala_mode="yadava"), "Mars", "Saturn")
    assert r2["ikkavala"]


def test_sandhi_option():
    pos = lons(Mars=("Leo", 10), Moon=("Aqu", 10))
    assert C(pos).dignity("Moon") == "neutral"
    assert C(pos, sandhi_arcsec=None).dignity("Moon") in (
        "middling",
        "neutral",
        "inferior",
    )
