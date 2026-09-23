from astrology.panchanga.festival_rules import FESTIVALS
from astrology.panchanga.festival_service import FestivalService
from astrology.panchanga.output_generator import OutputGeneratorService
from astrology.panchanga.shraddha.shannavati_catalog import ShannavatiCatalog
from astrology.panchanga.shraddha.shraddha_kala_calculator import (
    ShraddhaKalaCalculator,
)


def test_nominal_taxonomy_is_exactly_ninety_six():
    assert ShannavatiCatalog.nominal_count() == 96
    assert len(ShannavatiCatalog.NOMINAL_COUNTS) == 10
    assert len(ShannavatiCatalog.MANVADI_DHARMA_SINDHU) == 14
    assert len(ShannavatiCatalog.YUGADI_DHARMA_SINDHU) == 4
    assert len(ShannavatiCatalog.ASHTAKA_MONTHS) == 5
    assert len(ShannavatiCatalog.SANKRANTIS) == 12
    assert ShannavatiCatalog.NITYA_YOGA_WINDOW_INDICES["vyatipata"] == 17
    assert ShannavatiCatalog.NITYA_YOGA_WINDOW_INDICES["vaidhriti"] == 27
    ids = ShannavatiCatalog.nominal_canonical_ids()
    assert len(ids) == 96
    assert len(set(ids)) == 96
    assert FestivalService.get_shannavati_nominal_count() == 96


def test_classical_daylight_windows_use_fifteen_equal_muhurtas():
    calculator = ShraddhaKalaCalculator()
    details = {"Resolution_Context": {"sunrise_jd": 100.0, "sunset_jd": 100.5}}
    muhurta = 0.5 / 15.0
    assert abs(calculator.kutapa(details)["start_jd"] - (100.0 + 7 * muhurta)) < 1e-12
    assert abs(calculator.rauhina(details)["start_jd"] - (100.0 + 8 * muhurta)) < 1e-12
    assert abs(calculator.aparahna(details)["start_jd"] - (100.0 + 9 * muhurta)) < 1e-12
    assert (
        abs(
            calculator.shraddha_muhurta_panchaka(details)["end_jd"]
            - (100.0 + 12 * muhurta)
        )
        < 1e-12
    )


def test_catalog_festival_count_includes_shannavati_identities():
    generator = OutputGeneratorService.__new__(OutputGeneratorService)
    assert generator._catalog_festival_count() == 354
    assert "Vyatipata Shraddha" in FESTIVALS
    assert FESTIVALS["Brahma Savarni Manvadi"]["type"] == "tithi"
    assert FESTIVALS["Bhadrapada Ashtaka Shraddha"]["type"] == "shannavati_membership"
    assert FESTIVALS["Vaidhriti Shraddha"]["type"] == "shannavati_membership"
