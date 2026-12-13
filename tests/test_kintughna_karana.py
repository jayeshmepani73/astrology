"""Kintughna, the first karana of the lunar month, is a fixed (sthira) karana."""

from astrology.horoscope.horoscope import get_panchanga_predictions
from astrology.panchanga.panchanga import get_karana


def test_first_karana_is_kintughna():
    # Moon 3 degrees ahead of the Sun: karana number 1.
    assert get_karana(100.0, 103.0) == ("Kintughna", 1)


def test_birth_in_kintughna_reads_as_a_fixed_karana():
    pred = get_panchanga_predictions({"Karana": {"name": "Kintughna", "index": 1}})
    assert pred["Karana"].startswith("Born in Kintughna (Sthira Karana)")


def test_all_four_fixed_karanas_read_alike():
    for name, num in (("Shakuni", 58), ("Chatushpada", 59), ("Naga", 60)):
        pred = get_panchanga_predictions({"Karana": {"name": name, "index": num}})
        assert "(Sthira Karana)" in pred["Karana"]
