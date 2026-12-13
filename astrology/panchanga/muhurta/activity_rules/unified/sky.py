"""Element timelines over a time range, with exact transition instants.

Every panchang element the unified classifier reads is piecewise constant in
time.  This module finds, for a place and a range of Julian days (UT), the
instant every element changes, by bisection on the actual ephemeris:

* tithi / karana   (Moon - Sun) / 6        (karana number 1..60; tithi = ceil/2)
* nakshatra pada   Moon / (360/108)        (nakshatra = pada // 4)
* yoga             (Sun + Moon) / (360/27)
* lagna navamsha   ascendant / (360/108)   (lagna sign = navamsha // 9)
* Sun sign, Jupiter sign                   longitude / 30
* Sun nakshatra, Jupiter pada (supplement)    longitude / (360/27), / (360/108)
* sunrise, sunset                          repo rise/set routine (jme.rise_trans)

Element indices are computed from the exact rational value of the ephemeris
doubles (``fractions.Fraction``), as in ``panchang_facts``.  A transition is
the first double JD at which the new index holds: the bisection halves
``[lo, hi]`` (old index at ``lo``, new at ``hi``) until no double lies strictly
between them and returns ``hi``.  Nothing is rounded.  The Dart port runs the
same arithmetic on the same doubles, so the instants agree to the bit.
"""

from __future__ import annotations

import datetime
from fractions import Fraction

from astronomy import jme_compat as jme
from astronomy.ephemeris import _set_ayanamsa
from astronomy.sun_times import _jd_ut_to_datetime, _local_midnight_jd

from .exact import cut_part, cut_sum

_C360 = Fraction(360)
_FLAGS = jme.FLG_JME | jme.FLG_SIDEREAL
HOUR = 1.0 / 24.0
LAGNA_STEP = 10.0 / 1440.0
PAD_DAYS = 2.0


# ------------------------------------------------------------------ indices
def _lon(jd: float, body: int) -> float:
    _set_ayanamsa(jd)
    return jme.calc_ut(jd, body, _FLAGS)[0][0] % 360


def sun_moon(jd: float) -> tuple[Fraction, Fraction]:
    sun = _lon(jd, jme.SUN)
    moon = _lon(jd, jme.MOON)
    return Fraction(sun), Fraction(moon)


def karana_num(jd: float) -> int:
    """1..60 (karana 2k-1, 2k make tithi k)."""
    s, m = sun_moon(jd)
    return int((m - s) % _C360 / 6) + 1


def pada_index(jd: float) -> int:
    """0..107 nakshatra pada of the Moon."""
    m = Fraction(_lon(jd, jme.MOON))
    return int(m % _C360 * 108 / _C360)


def yoga_index(jd: float) -> int:
    s, m = sun_moon(jd)
    return int((s + m) % _C360 * 27 / _C360)


def nak_of(jd: float, body: int) -> int:
    """0..26 nakshatra of a body (supplement: the Sun's nakshatra)."""
    x = Fraction(_lon(jd, body))
    return int(x % _C360 * 27 / _C360)


def pada_of(jd: float, body: int) -> int:
    """0..107 nakshatra pada of a body (supplement: Jupiter)."""
    x = Fraction(_lon(jd, body))
    return int(x % _C360 * 108 / _C360)


def sign_of(jd: float, body: int) -> int:
    x = Fraction(_lon(jd, body))
    return int(x % _C360 * 12 / _C360)


def ascendant(jd: float, lat: float, lon: float) -> float:
    _set_ayanamsa(jd)
    ayanamsa = jme.get_ayanamsa_ut(jd, jme.SIDM_TRUE_CITRA)
    _, ascmc = jme.houses(jd, lat, lon)
    return (ascmc[0] - ayanamsa) % 360


def asc_navamsha(jd: float, lat: float, lon: float) -> int:
    a = Fraction(ascendant(jd, lat, lon))
    return int(a % _C360 * 108 / _C360)


# ---------------------------------------------------------------- bisection
def first_change(fn, lo: float, hi: float, v_lo) -> float:
    """Smallest double in (lo, hi] where ``fn`` differs from ``v_lo``."""
    while True:
        mid = (lo + hi) / 2
        if mid <= lo or mid >= hi:
            return hi
        if fn(mid) != v_lo:
            hi = mid
        else:
            lo = mid


def _timeline(fn, a: float, b: float, step: float) -> list[tuple[float, int]]:
    """[(start_jd, value)] of a monotone cyclic index over [a, b]."""
    out = [(a, fn(a))]
    lo, v_lo = a, out[0][1]
    n = 1
    while True:
        hi = a + n * step
        if hi > b:
            hi = b
        v_hi = fn(hi)
        while v_hi != v_lo:
            t = first_change(fn, lo, hi, v_lo)
            v_t = fn(t)
            out.append((t, v_t))
            lo, v_lo = t, v_t
        lo, v_lo = hi, v_hi
        if hi >= b:
            return out
        n += 1


def _asc_timeline(
    lat: float, lon: float, a: float, b: float
) -> list[tuple[float, int]]:
    def fn(jd):
        return asc_navamsha(jd, lat, lon)

    return _timeline(fn, a, b, LAGNA_STEP)


# ------------------------------------------------------------- sun events
def _local_date(jd: float, tz) -> tuple[int, int, int]:
    d = _jd_ut_to_datetime(jd, tz)
    return (d.year, d.month, d.day)


def sun_events(tz, lat: float, lon: float, alt: float, d0: datetime.date, days: int):
    """Sorted unique [(jd, 'rise'|'set', local_date)] for local dates d0 .. d0+days-1."""
    geopos = (lon, lat, alt)
    seen: dict[float, tuple[float, str, tuple[int, int, int]]] = {}
    for i in range(days):
        date = d0 + datetime.timedelta(days=i)
        start = _local_midnight_jd(date, tz)
        for kind, flag in (("rise", jme.CALC_RISE), ("set", jme.CALC_SET)):
            cands = []
            for off in (-0.5, 0.0, 0.5):
                rf, tret = jme.rise_trans(
                    start + off, jme.SUN, flag, geopos, 0.0, 0.0, jme.FLG_JME
                )
                if rf < 0:
                    continue
                cands.append(tret[0])
            same = [
                j
                for j in cands
                if _local_date(j, tz) == (date.year, date.month, date.day)
            ]
            if same:
                j = min(same)
                seen[j] = (j, kind, (date.year, date.month, date.day))
    return [seen[k] for k in sorted(seen)]


# ---------------------------------------------------------------- the sky
class Sky:
    """All element timelines for one place over ``[start_jd, end_jd)``."""

    def __init__(
        self,
        place: dict,
        start_date: datetime.date,
        days: int,
        masa_service=None,
        need_lagna: bool = True,
    ):
        from astronomy.ephemeris import get_tzinfo

        self.place = place
        self.tz = get_tzinfo(place)
        self.lat = float(place["latitude"])
        self.lon = float(place["longitude"])
        self.alt = float(place.get("altitude", 0.0))
        self.start_date = start_date
        self.days = days
        self.start_jd = _local_midnight_jd(start_date, self.tz)
        self.end_jd = _local_midnight_jd(
            start_date + datetime.timedelta(days=days), self.tz
        )
        a = self.start_jd - PAD_DAYS
        b = self.end_jd + PAD_DAYS
        self.pad = (a, b)
        self.karana = _timeline(karana_num, a, b, HOUR)
        self.pada = _timeline(pada_index, a, b, HOUR)
        self.yoga = _timeline(yoga_index, a, b, HOUR)
        self.sun_sign = _timeline(lambda j: sign_of(j, jme.SUN), a, b, 1.0)
        self.jup_sign = _timeline(lambda j: sign_of(j, jme.JUPITER), a, b, 1.0)
        self.asc = _asc_timeline(self.lat, self.lon, a, b) if need_lagna else None
        # supplement: the Sun's nakshatra and Jupiter's pada (navamsha, quarter)
        self.sun_nak = _timeline(lambda j: nak_of(j, jme.SUN), a, b, 1.0)
        self.jup_pada = _timeline(lambda j: pada_of(j, jme.JUPITER), a, b, 1.0)
        self.events = sun_events(
            self.tz,
            self.lat,
            self.lon,
            self.alt,
            start_date - datetime.timedelta(days=3),
            days + 6,
        )
        self.event_jds = [e[0] for e in self.events]
        self._masa(masa_service)

    def _masa(self, svc):
        if svc is None:
            from astrology.panchanga.panchang_service import PanchangService

            svc = PanchangService(jme)
        # one month lookup per tithi: at the midpoint of the tithi span
        self.tithi = []
        for i, (jd, k) in enumerate(self.karana):
            t = (k + 1) // 2
            if not self.tithi or self.tithi[-1][1] != t:
                self.tithi.append((jd, t))
        self.month = []
        for i, (jd, t) in enumerate(self.tithi):
            nxt = self.tithi[i + 1][0] if i + 1 < len(self.tithi) else self.pad[1]
            mid = (jd + nxt) / 2
            m = svc.get_true_hindu_month(mid)
            self.month.append(
                (jd, (m["Amanta_Index"], m["Purnimanta_Index"], bool(m["Is_Adhika"])))
            )

    # ----------------------------------------------------------- lookups
    @staticmethod
    def at(tl, jd):
        return tl[_bisect(tl, jd)][1]

    def boundaries(
        self,
        kinds: set[str],
        yghat=(3, 5, 6, 7, 9),
        yfrac=((1, 2),),
        tghat=(),
        frac=(),
    ) -> list[float]:
        """Sorted unique transition instants inside [start_jd, end_jd).

        Cuts inside an element (``yoga_parts``: the first ``yghat`` ghatikas
        and the ``yfrac`` fractions of every yoga; ``tithi_parts``: the first
        ``tghat`` ghatikas of every tithi; ``day_parts``: the half and the
        Abhijit eighth-fifteenths of the daytime) are the smallest doubles at
        or after the exact rational boundary (``exact.cut_*``).
        """
        pts: set[float] = set()

        def add_tl(tl):
            for jd, _ in tl[1:]:
                pts.add(jd)

        if "karana" in kinds or "tithi" in kinds:
            add_tl(self.karana if "karana" in kinds else self.tithi)
        if "pada" in kinds:
            add_tl(self.pada)
        if "yoga" in kinds:
            add_tl(self.yoga)
        if "yoga_parts" in kinds:
            for i, (jd, _) in enumerate(self.yoga):
                if i + 1 < len(self.yoga):
                    end = self.yoga[i + 1][0]
                    for n, d in yfrac:
                        pts.add(cut_part(jd, end, n, d))
                for g in yghat:
                    pts.add(cut_sum(jd, g, 60))
        if "tithi_parts" in kinds:
            for jd, _ in self.tithi:
                for g in tghat:
                    pts.add(cut_sum(jd, g, 60))
        if "lagna" in kinds and self.asc is not None:
            for i in range(1, len(self.asc)):
                if self.asc[i][1] // 9 != self.asc[i - 1][1] // 9:
                    pts.add(self.asc[i][0])
        if "navamsha" in kinds and self.asc is not None:
            add_tl(self.asc)
        if "sun" in kinds:
            add_tl(self.sun_sign)
        if "jup" in kinds:
            add_tl(self.jup_sign)
        if "sun_nak" in kinds:
            add_tl(self.sun_nak)
        if "jup_pada" in kinds:
            add_tl(self.jup_pada)
        if "month" in kinds:
            for i in range(1, len(self.month)):
                if self.month[i][1] != self.month[i - 1][1]:
                    pts.add(self.month[i][0])
        if "sun_events" in kinds:
            for jd in self.event_jds:
                pts.add(jd)
        if "day_parts" in kinds:
            for i, (jd, kind, _) in enumerate(self.events):
                pts.add(jd)
                if (
                    kind == "rise"
                    and i + 1 < len(self.events)
                    and self.events[i + 1][1] == "set"
                ):
                    s = self.events[i + 1][0]
                    pts.add(cut_part(jd, s, 1, 2))
                    pts.add(cut_part(jd, s, 7, 15))
                    pts.add(cut_part(jd, s, 8, 15))
        if frac:
            pts |= self.frac_cuts(frac)
        return sorted(p for p in pts if self.start_jd < p < self.end_jd)

    def frac_cuts(self, frac) -> set[float]:
        """RULES cut points of ``dfrac`` / ``dpart`` / ``nfrac`` nodes.

        ``("dfrac", n, d)``: sunrise + (sunset - sunrise) * n/d;
        ``("dpart", side, a, b, d)``: a/d and b/d of the day (rise to set) or
        the night (set to next rise); ``("nfrac", nak_index, a, b)``: a/60 and
        b/60 of that nakshatra's span (nakshatra by index 0..26).  Each is the smallest double at or after
        the exact rational boundary.
        """
        pts: set[float] = set()
        day = [x for x in frac if x[0] in ("dfrac", "dpart")]
        if day:
            for jd, kind, _ in self.events:
                if kind != "rise":
                    continue
                r, st, nx, _ = self.day_of(jd)
                if st is None:
                    continue
                for nd in day:
                    if nd[0] == "dfrac":
                        pts.add(cut_part(r, st, nd[1], nd[2]))
                        continue
                    a0, b0 = (r, st) if nd[1] == "day" else (st, nx)
                    if b0 is None:
                        continue
                    pts.add(cut_part(a0, b0, nd[2], nd[4]))
                    pts.add(cut_part(a0, b0, nd[3], nd[4]))
        nak = [x for x in frac if x[0] == "nfrac"]
        if nak:
            for ns, ne, nk in self.nak_bounds():
                for nd in nak:
                    if nd[1] == nk:
                        pts.add(cut_part(ns, ne, nd[2], 60))
                        pts.add(cut_part(ns, ne, nd[3], 60))
        return pts

    def nak_bounds(self) -> list[tuple[float, float, int]]:
        """(start, end, nakshatra index) of every nakshatra in the padded range.

        The first start is the pad start and the last end the pad end (as the
        reference scan); both lie outside [start_jd, end_jd).
        """
        nb = getattr(self, "_nak_bounds", None)
        if nb is None:
            pd = self.pada
            starts = [
                k
                for k in range(len(pd))
                if k == 0 or pd[k][1] // 4 != pd[k - 1][1] // 4
            ]
            nb = []
            for j, k in enumerate(starts):
                end = pd[starts[j + 1]][0] if j + 1 < len(starts) else self.pad[1]
                nb.append((pd[k][0], end, pd[k][1] // 4))
            self._nak_bounds = nb
        return nb

    def nak_span(self, jd: float):
        """(start, end) of the nakshatra holding jd, or (None, None)."""
        nb = self.nak_bounds()
        lo, hi = 0, len(nb)
        while lo < hi:
            mid = (lo + hi) // 2
            if nb[mid][0] <= jd:
                lo = mid + 1
            else:
                hi = mid
        i = lo - 1
        if i >= 0 and nb[i][0] <= jd < nb[i][1]:
            return nb[i][0], nb[i][1]
        return None, None

    def day_of(self, jd: float):
        """(sunrise_jd, sunset_jd, next_sunrise_jd, local_date) of the sunrise-day holding jd."""
        i = _bisect_events(self.event_jds, jd)
        while i >= 0 and self.events[i][1] != "rise":
            i -= 1
        rise = self.events[i]
        j = i + 1
        sset = None
        while j < len(self.events):
            if self.events[j][1] == "set" and sset is None:
                sset = self.events[j][0]
            if self.events[j][1] == "rise":
                break
            j += 1
        nxt = self.events[j][0] if j < len(self.events) else None
        return rise[0], sset, nxt, rise[2]


def _bisect(tl, jd):
    lo, hi = 0, len(tl)
    while lo < hi:
        mid = (lo + hi) // 2
        if tl[mid][0] <= jd:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1


def _bisect_events(jds, jd):
    lo, hi = 0, len(jds)
    while lo < hi:
        mid = (lo + hi) // 2
        if jds[mid] <= jd:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1
