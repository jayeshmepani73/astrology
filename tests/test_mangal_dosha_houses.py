"""Mangal dosha houses: {1,4,7,8,12} from the Lagna by default (Piyushadhara
on MC 6.7); the 2nd-house (Kerala) scheme and Moon/Venus references are options."""

from astrology.doshas import check_mangal_dosha


def _pl(mars, moon=200.0, venus=250.0, jup=100.0):
    return {"Mars": mars, "Moon": moon, "Venus": venus, "Jupiter": jup}


def test_default_houses():
    for h in (1, 4, 7, 8, 12):
        assert check_mangal_dosha(_pl((h - 1) * 30 + 75.0), 75.0)["Has_Dosha"], h
    for h in (2, 3, 5, 6, 9, 10, 11):
        assert not check_mangal_dosha(_pl((h - 1) * 30 + 75.0), 75.0)["Has_Dosha"], h


def test_kerala_second_house_option():
    assert not check_mangal_dosha(_pl(45.0), 15.0)["Has_Dosha"]
    assert check_mangal_dosha(_pl(45.0), 15.0, {"mangal_scheme": "B"})["Has_Dosha"]
    assert not check_mangal_dosha(_pl(15.0), 15.0, {"mangal_scheme": "B"})["Has_Dosha"]


def test_moon_reference_is_option():
    # Mars in 3rd from Lagna, 1st from Moon
    pl = _pl(75.0, moon=80.0)
    assert not check_mangal_dosha(pl, 15.0)["Has_Dosha"]
    assert check_mangal_dosha(pl, 15.0, {"mangal_refs": "lagna_moon"})["Has_Dosha"]


def test_with_and_without_cancellation():
    r = check_mangal_dosha(_pl(105.0, jup=110.0), 15.0)  # Mars 4th, with Jupiter
    assert r["Has_Dosha"] and not r["Has_Dosha_With_Cancellation"]
    assert "Mars with Jupiter" in r["Exceptions"]


def test_zero_degree_lagna():
    assert check_mangal_dosha(_pl(0.0, moon=200.0), 0.0)["Has_Dosha"]
