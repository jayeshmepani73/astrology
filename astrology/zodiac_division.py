"""Exact zodiac divisions of a longitude.

A boundary such as 30° (Mesha/Vrishabha) or 40° (Krittika/Rohini) must fall in the
following division. Floating-point quotients like ``30 % (360 / 27)`` land just below
a boundary, so the index is computed from the exact rational value of the longitude.
"""

from fractions import Fraction

_CIRCLE = Fraction(360)


def zodiac_segment(longitude: float, segments: int) -> int:
    """Return the 0-based index of the equal arc (360° / segments) holding ``longitude``."""
    return int(Fraction(longitude) % _CIRCLE * segments / _CIRCLE)


def rashi_index(longitude: float) -> int:
    return zodiac_segment(longitude, 12)


def nakshatra_index(longitude: float) -> int:
    return zodiac_segment(longitude, 27)


def nakshatra_pada(longitude: float) -> int:
    """Return the 1-based pada (quarter) of the nakshatra holding ``longitude``."""
    return zodiac_segment(longitude, 108) % 4 + 1


def navamsa_sign(longitude: float) -> int:
    """Return the 0-based navamsa sign; the 108 padas map cyclically from Mesha."""
    return zodiac_segment(longitude, 108) % 12


def sign_part(longitude: float, parts: int) -> int:
    """Return the 0-based part of the rashi when each sign is split into ``parts``."""
    return zodiac_segment(longitude, 12 * parts) % parts
