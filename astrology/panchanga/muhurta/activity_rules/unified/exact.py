"""Exact comparisons and cut points for rational instants.

Every boundary the classifier reads inside a sky element (the first ``g``
ghatikas of a yoga or tithi, the half of a yoga, the forenoon, Abhijit) is a
rational combination of ephemeris doubles: ``base + g/60`` or
``a + (b - a) * n / d``.  Comparisons are exact (``fractions.Fraction``);
a fast double test decides when the instant is farther than ``MARGIN`` days
from the boundary, which is far above the rounding error of the double
estimate (a few ulp of a Julian day, about 1e-9), so the answer is always
the exact one.

A cut point is the smallest double ``>=`` the exact boundary, so a segment
starting at a cut lies on the far side of the boundary and every double
before the cut lies strictly before it (half-open ``[start, end)``).  The
Dart port runs the same steps on the same doubles.
"""

from __future__ import annotations

import math
from fractions import Fraction

MARGIN = 1e-6


def lt_sum(s: float, base: float, num: int, den: int) -> bool:
    """Exact ``s < base + num/den``."""
    t = base + num / den
    if s < t - MARGIN:
        return True
    if s > t + MARGIN:
        return False
    return Fraction(s) < Fraction(base) + Fraction(num, den)


def lt_part(s: float, a: float, b: float, num: int, den: int) -> bool:
    """Exact ``s < a + (b - a) * num/den``."""
    t = a + (b - a) * num / den
    if s < t - MARGIN:
        return True
    if s > t + MARGIN:
        return False
    fa = Fraction(a)
    return Fraction(s) < fa + (Fraction(b) - fa) * num / den


def ceil_double(x: Fraction, guess: float) -> float:
    """Smallest double ``>= x``, searched from the double estimate ``guess``."""
    d = guess
    while Fraction(d) < x:
        d = math.nextafter(d, math.inf)
    while True:
        p = math.nextafter(d, -math.inf)
        if Fraction(p) >= x:
            d = p
        else:
            return d


def cut_sum(base: float, num: int, den: int) -> float:
    """Cut point of ``base + num/den``."""
    return ceil_double(Fraction(base) + Fraction(num, den), base + num / den)


def cut_part(a: float, b: float, num: int, den: int) -> float:
    """Cut point of ``a + (b - a) * num/den``."""
    fa = Fraction(a)
    return ceil_double(fa + (Fraction(b) - fa) * num / den, a + (b - a) * num / den)


def share_lt(a: tuple[int, int], b: tuple[int, int]) -> bool:
    """Support share t/(t+f) of ``a`` < that of ``b`` (0 when t+f = 0), exact."""
    ta, fa = a
    tb, fb = b
    na, da = (ta, ta + fa) if ta + fa else (0, 1)
    nb, db = (tb, tb + fb) if tb + fb else (0, 1)
    return na * db < nb * da
