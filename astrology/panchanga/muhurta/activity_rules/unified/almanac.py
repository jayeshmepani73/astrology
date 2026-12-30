"""Popular almanac intervals over a sunrise-day, in Julian days.

Reuses the existing choghadiya sequences, Rahu Kaal / Gulika / Yamaganda
parts, dur-muhurta weekday indexes, Abhijit 8th-of-15 rule, and the
varjyam ghati table. Bhadra is the Vishti karana; panchak is the last
five nakshatras (pada >= 90), as in rule_facts. Default is on; one switch.
"""

from __future__ import annotations

import datetime

from astrology.enums import Choghadiya, Muhurta, Vara
from astrology.panchanga.muhurta.activity_rules.unified.sky import Sky
from astrology.panchanga.muhurta.activity_rules.unified.windows import CHARA, STHIRA
from astrology.panchanga.muhurta.inauspicious_periods_calculator import (
    InauspiciousPeriodsCalculator,
)

# Same weekday parts as InauspiciousPeriodsCalculator.calculate_bad_times.
_RAHU = {1: 2, 2: 7, 3: 5, 4: 6, 5: 4, 6: 3, 0: 8}
_GULIKA = {1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1, 0: 7}
_YAMA = {1: 4, 2: 3, 3: 2, 4: 1, 5: 7, 6: 6, 0: 5}

_BAD_KINDS = frozenset(
    {"rahu_kaal", "yamaganda", "gulika", "dur_muhurta", "varjyam", "bhadra"}
)
_PREFERRED_KINDS = frozenset({"abhijit", "choghadiya"})


def _vara_idx(civil: tuple[int, int, int]) -> int:
    return (datetime.date(*civil).weekday() + 1) % 7


def _part(a: float, b: float, n: int, i: int) -> tuple[float, float]:
    """The i-th of n equal parts of [a, b), 0-based."""
    step = (b - a) / n
    start = a + i * step
    return start, start + step


def _karana_is_vishti(n: int) -> bool:
    return n not in STHIRA and CHARA[(n - 2) % 7] == "Vishti"


def _spans(tl: list, pred, a: float, b: float) -> list[tuple[float, float, object]]:
    """[start, end) spans in [a, b) where pred(value) is true."""
    out: list[tuple[float, float, object]] = []
    if b is None or b <= a:
        return out
    # last item with start <= a
    lo, hi = 0, len(tl)
    while lo < hi:
        mid = (lo + hi) // 2
        if tl[mid][0] <= a:
            lo = mid + 1
        else:
            hi = mid
    i = max(lo - 1, 0)
    while i < len(tl) and tl[i][0] < b:
        start = max(tl[i][0], a)
        end = tl[i + 1][0] if i + 1 < len(tl) else b
        end = min(end, b)
        if start < end and pred(tl[i][1]):
            out.append((start, end, tl[i][1]))
        i += 1
    return out


def _nak_windows(sky: Sky, a: float, b: float) -> list[tuple[float, float, int]]:
    out = []
    for start, end, nak in sky.nak_bounds():
        if end <= a or start >= b:
            continue
        out.append((start, end, nak))
    return out


def almanac_for_day(sky: Sky, s: float) -> dict:
    """All popular almanac intervals on the sunrise-day holding s."""
    day = sky.day_of(s)
    cache = getattr(sky, "_almanac_cache", None)
    if cache is None:
        cache = {}
        sky._almanac_cache = cache
    hit = cache.get(day)
    if hit is None:
        hit = _almanac_for_day(sky, s)
        cache[day] = hit
    return hit


def _almanac_for_day(sky: Sky, s: float) -> dict:
    """All popular almanac intervals on the sunrise-day holding ``s``."""
    rise, sset, nxt, civil = sky.day_of(s)
    if sset is None or nxt is None:
        return {"civil": civil, "intervals": []}
    vara = _vara_idx(civil)
    intervals: list[dict] = []

    def add(kind: str, name: str, start: float, end: float, good: bool | None):
        if end <= start:
            return
        intervals.append(
            {
                "kind": kind,
                "name": name,
                "start": start,
                "end": end,
                "good": good,
            }
        )

    # Rahu Kaal, Gulika, Yamaganda: 8 equal parts of the day.
    part_maps = (
        ("rahu_kaal", "Rahu Kaal", _RAHU),
        ("gulika", "Gulika", _GULIKA),
        ("yamaganda", "Yamaganda", _YAMA),
    )
    for kind, name, parts in part_maps:
        p = parts[vara]  # 1-based part
        start, end = _part(rise, sset, 8, p - 1)
        add(kind, name, start, end, False)

    # Abhijit: 8th of 15 day muhurtas (indexes 7 of 0..14).
    a0, a1 = _part(rise, sset, 15, 7)
    add("abhijit", "Abhijit", a0, a1, True)

    # Dur muhurta: weekday-bad indexes into the 30 named muhurtas.
    bad = set(Muhurta.get_weekday_dur_muhurta_indexes(vara))
    for i in range(15):
        if i in bad:
            st, en = _part(rise, sset, 15, i)
            add("dur_muhurta", f"Dur Muhurta ({Muhurta(i).get_name()})", st, en, False)
    for i in range(15):
        idx = 15 + i
        if idx in bad:
            st, en = _part(sset, nxt, 15, i)
            add(
                "dur_muhurta",
                f"Dur Muhurta ({Muhurta(idx).get_name()})",
                st,
                en,
                False,
            )

    # Choghadiya: 8 day + 8 night, existing sequences.
    v = Vara(vara)
    day_seq = Choghadiya.get_day_sequence(v)
    night_seq = Choghadiya.get_night_sequence(v)
    for i, c in enumerate(day_seq):
        st, en = _part(rise, sset, 8, i)
        add("choghadiya", c.name, st, en, c.is_auspicious())
    for i, c in enumerate(night_seq):
        st, en = _part(sset, nxt, 8, i)
        add("choghadiya", c.name, st, en, c.is_auspicious())

    # Varjyam: 4-ghati windows from the existing nakshatra table.
    table = InauspiciousPeriodsCalculator.NAKSHATRA_AMRITA_VARJYAM_OFFSETS
    ghatis = InauspiciousPeriodsCalculator.PERIOD_GHATIS
    for ns, ne, nak in _nak_windows(sky, rise, nxt):
        dur = ne - ns
        for off in table[nak % 27]["varjyam"]:
            st = ns + dur * off / 60.0
            en = ne if off + ghatis == 60 else ns + dur * (off + ghatis) / 60.0
            vis_s, vis_e = max(st, rise), min(en, nxt)
            if vis_s < vis_e:
                add("varjyam", "Varjyam", vis_s, vis_e, False)

    # Bhadra: Vishti karana, already on the karana timeline.
    for st, en, n in _spans(sky.karana, _karana_is_vishti, rise, nxt):
        add("bhadra", "Bhadra", st, en, False)

    # Panchak: last five nakshatras (pada >= 90), as in rule_facts.
    for st, en, _p in _spans(sky.pada, lambda p: p >= 90, rise, nxt):
        add("panchak", "Panchak", st, en, False)

    intervals.sort(key=lambda r: (r["start"], r["end"], r["kind"]))
    return {
        "civil": civil,
        "vara": Vara(vara).name if hasattr(Vara(vara), "name") else vara,
        "vara_idx": vara,
        "rise": rise,
        "sunset": sset,
        "next_rise": nxt,
        "intervals": intervals,
    }


def _subtract(
    segs: list[tuple[float, float]], bad: list[tuple[float, float]]
) -> list[tuple[float, float]]:
    out = list(segs)
    for bs, be in bad:
        nxt: list[tuple[float, float]] = []
        for s, e in out:
            if be <= s or bs >= e:
                nxt.append((s, e))
                continue
            if s < bs:
                nxt.append((s, bs))
            if be < e:
                nxt.append((be, e))
        out = nxt
    return out


def clip_text_window(
    start: float,
    end: float,
    day: dict,
    *,
    on: bool = True,
    min_width: float = 1.0 / 1440.0,
    cancelled_kinds: set[str] | frozenset[str] | None = None,
) -> list[dict]:
    """Split a text-good window into sub-windows; mark those that are also almanac-good.

    When ``on`` is false the whole window is returned as text-good only.
    Panchak is tagged, not subtracted (it can last several days). Preferred
    tags are Abhijit and an auspicious choghadiya overlap.
    """
    if end <= start:
        return []
    if not on:
        return [
            {
                "start": start,
                "end": end,
                "almanac_good": None,
                "avoided": [],
                "preferred": [],
                "panchak": False,
            }
        ]
    intervals = day.get("intervals") or []
    active_bad = _BAD_KINDS - set(cancelled_kinds or ())
    bad = [
        (r["start"], r["end"], r)
        for r in intervals
        if r["kind"] in active_bad and r["end"] > start and r["start"] < end
    ]
    kept = _subtract([(start, end)], [(s, e) for s, e, _ in bad])
    preferred = [
        r
        for r in intervals
        if r["kind"] in _PREFERRED_KINDS
        and r.get("good") is True
        and r["end"] > start
        and r["start"] < end
    ]
    panchak = any(
        r["kind"] == "panchak" and r["end"] > start and r["start"] < end
        for r in intervals
    )
    out = []
    for s, e in kept:
        if e - s < min_width:
            continue
        pref = [r["name"] for r in preferred if r["end"] > s and r["start"] < e]
        avoided = []  # holes already removed
        out.append(
            {
                "start": s,
                "end": e,
                "almanac_good": True,
                "avoided": avoided,
                "preferred": pref,
                "panchak": panchak,
            }
        )
    # Also record the leftover holes as not almanac-good, for Why / display.
    holes = []
    cur = start
    for s, e in kept:
        if s > cur + min_width:
            holes.append((cur, s))
        cur = max(cur, e)
    if end - cur > min_width:
        holes.append((cur, end))
    for s, e in holes:
        names = sorted(
            {r["name"] for _, _, r in bad if r["end"] > s and r["start"] < e}
        )
        out.append(
            {
                "start": s,
                "end": e,
                "almanac_good": False,
                "avoided": names,
                "preferred": [],
                "panchak": panchak,
            }
        )
    out.sort(key=lambda r: r["start"])
    return out


def overlay_windows(
    text_windows: list[dict],
    sky: Sky,
    *,
    on: bool = True,
) -> list[dict]:
    """Attach almanac sub-windows to each text-good window (``start``/``end`` JD)."""
    cache: dict[tuple, dict] = {}
    out = []
    for w in text_windows:
        s, e = w["start"], w["end"]
        mid = (s + e) / 2
        rise, _ss, _nxt, civil = sky.day_of(mid)
        day = cache.get(civil)
        if day is None:
            day = almanac_for_day(sky, mid)
            cache[civil] = day
        subs = clip_text_window(s, e, day, on=on)
        row = dict(w)
        row["almanac_on"] = on
        row["subwindows"] = subs
        row["almanac_good"] = on and any(x["almanac_good"] for x in subs)
        out.append(row)
    return out
