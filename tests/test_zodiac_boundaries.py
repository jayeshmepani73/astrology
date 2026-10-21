from fractions import Fraction

from astrology.core import get_navamsa_sign
from astrology.enums import Nakshatra
from astrology.horoscope.divisional import d1_rasi, divisional
from astrology.panchanga.panchanga import get_nakshatra_info
from astrology.utils import get_nakshatra


def _exact(longitude: float, segments: int) -> int:
    return int(Fraction(longitude) % 360 * segments / 360)


def test_exact_boundaries_open_the_following_division():
    assert Nakshatra.get_pada(30.0) == 2
    assert Nakshatra.from_longitude(40.0) == Nakshatra(3)
    assert Nakshatra.get_pada(40.0) == 1
    assert get_navamsa_sign(30.0) == 9
    assert d1_rasi(30.0)[0] == 1
    assert divisional(30.0, 9)[0] == 9


def test_every_pada_start_and_neighbouring_doubles():
    for k in range(108 * 3):
        longitude = k * 10 / 9
        for value in (longitude, longitude + 1e-9, longitude - 1e-9):
            value %= 360
            nakshatra = _exact(value, 27)
            pada = _exact(value, 108) % 4 + 1
            navamsa = _exact(value, 108) % 12
            assert Nakshatra.from_longitude(value).value == nakshatra
            assert Nakshatra.get_pada(value) == pada
            assert get_nakshatra(value) == nakshatra
            assert get_nakshatra_info(value)[1] == pada
            assert get_navamsa_sign(value) == navamsa
            assert int(divisional(value, 9)[0]) == navamsa
            assert d1_rasi(value)[0] == _exact(value, 12)
