"""Sayanaadi Avastha checks against BPHS ch.45 v.30-37 (Santhanam)."""

from datetime import UTC, datetime, timedelta, timezone

from astrology.strengths.avasthas import sayanaadi_ghatis, sayanaadi_remainder

SUNRISE = datetime(2000, 1, 1, 6, 0, tzinfo=UTC)


def test_santhanam_worked_example():
    # Sun in Krittika (3), Sun = 1, 3rd Navamsa, Moon in Krittika (3),
    # 31 Ghatis, Scorpio Lagna (8): 3*1*3 + 3 + 31 + 8 = 51, remainder 3.
    assert 3 * 1 * 3 + 3 + 31 + 8 == 51
    assert sayanaadi_remainder(3, 1, 3, 3, 31, 8) == 3  # Netrapani


def test_part_ghati_rounds_up():
    birth = SUNRISE + timedelta(seconds=30 * 1440 + 33 * 24)
    assert sayanaadi_ghatis(birth, SUNRISE) == 31
    assert sayanaadi_ghatis(SUNRISE + timedelta(seconds=1440), SUNRISE) == 1
    assert sayanaadi_ghatis(SUNRISE + timedelta(microseconds=1), SUNRISE) == 1


def test_before_sunrise_counts_from_previous_sunrise():
    birth = SUNRISE - timedelta(seconds=1440)
    assert sayanaadi_ghatis(birth, SUNRISE) == 59


def test_zero_remainder_is_nidra():
    assert sayanaadi_remainder(1, 1, 1, 1, 1, 8) == 11
    assert sayanaadi_remainder(1, 1, 1, 1, 1, 9) == 12
