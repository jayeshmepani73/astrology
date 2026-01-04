from astronomy.ephemeris import normalize
from astrology.nakshatra import NAKSHATRAS
from math import isclose

# constants
NAK_SPAN_DEG = 13 + 20/60.0        # 13.333333333333334 deg
NAK_SPAN_MIN = 800.0               # 13°20' = 800 arc-minutes
TOTAL_DASHA_YEARS = 120.0
EPS = 1e-9

# vimshottari order (must match your other code)
VIMSHOTTARI_ORDER = [
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'
]

# mapping of nakshatra -> owner (27 entries)
NAKSHATRA_OWNERS = [
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury',
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury',
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'
]

# dasha years dict
DASHA_YEARS = {
    'Ketu': 7,
    'Venus': 20,
    'Sun': 6,
    'Moon': 10,
    'Mars': 7,
    'Rahu': 18,
    'Jupiter': 16,
    'Saturn': 19,
    'Mercury': 17
}

def kp_sub_and_sublord(lon_deg):
    """
    Returns KP Star (nakshatra), Star-lord, Sub-lord and Sub-sub-lord.
    Also returns indices and fractional positions for diagnostics.
    Input: lon_deg in decimal degrees (0 <= lon_deg < 360) - will be normalized.
    Output: dict with keys:
       nak_index (0..26), nak_name_owner, degrees_in_nak (deg),
       minutes_in_nak (arc-minutes),
       star_lord, sub_index (0..8), sub_lord, sub_minutes_start, sub_minutes_span,
       minutes_into_sub, sub_fraction (0..1),
       sub_sub_index (0..8), sub_sub_lord
    """
    # normalize
    lon = normalize(lon_deg)

    # 1) which nakshatra (star)
    nak_idx = int(lon // NAK_SPAN_DEG)  # 0..26
    if nak_idx >= 27:  # defensive
        nak_idx = 26

    star_lord = NAKSHATRA_OWNERS[nak_idx]
    nak_name = NAKSHATRAS[nak_idx]

    # minutes inside nakshatra
    nak_start_deg = nak_idx * NAK_SPAN_DEG
    degrees_in_nak = lon - nak_start_deg
    # guard against tiny negative due to float
    if degrees_in_nak < 0 and isclose(degrees_in_nak, 0.0, abs_tol=1e-9):
        degrees_in_nak = 0.0

    minutes_in_nak = degrees_in_nak * 60.0  # 0..800

    # 2) compute the 9 unequal subs (in arc-minutes) using Vimshottari years
    start_lord_idx = VIMSHOTTARI_ORDER.index(star_lord)
    current = 0.0
    sub_lord = None
    sub_index = None
    sub_minutes_start = None
    sub_minutes_span = None

    # iterate 9 subs in sequence starting from star_lord
    for i in range(9):
        p_idx = (start_lord_idx + i) % 9
        planet = VIMSHOTTARI_ORDER[p_idx]
        years = DASHA_YEARS[planet]
        span = (years / TOTAL_DASHA_YEARS) * NAK_SPAN_MIN  # arc-minutes
        # comparison with EPS to avoid float errors
        if (current + span) + EPS >= minutes_in_nak:
            sub_lord = planet
            sub_index = i
            sub_minutes_start = current
            sub_minutes_span = span
            minutes_into_sub = minutes_in_nak - current
            break
        current += span

    # fallback (shouldn't normally happen)
    if sub_lord is None:
        sub_index = 8
        p_idx = (start_lord_idx + 8) % 9
        sub_lord = VIMSHOTTARI_ORDER[p_idx]
        # recompute start/span for last
        # compute cumulative to find start
        cum = 0.0
        for j in range(8):
            pj = VIMSHOTTARI_ORDER[(start_lord_idx + j) % 9]
            cum += (DASHA_YEARS[pj]/TOTAL_DASHA_YEARS) * NAK_SPAN_MIN
        sub_minutes_start = cum
        sub_minutes_span = (DASHA_YEARS[sub_lord]/TOTAL_DASHA_YEARS) * NAK_SPAN_MIN
        minutes_into_sub = minutes_in_nak - sub_minutes_start

    sub_fraction = minutes_into_sub / sub_minutes_span if sub_minutes_span > 0 else 0.0

    # 3) Sub-Sub: divide this sub into 9 parts again proportional to Vimshottari (defensible default)
    #    sub_lord_span_min is sub_minutes_span
    sub_lord_span_min = sub_minutes_span
    start_sub_idx = VIMSHOTTARI_ORDER.index(sub_lord)
    cur_ss = 0.0
    sub_sub_lord = None
    sub_sub_index = None
    minutes_into_sub_sub = None

    for i in range(9):
        p_idx = (start_sub_idx + i) % 9
        planet = VIMSHOTTARI_ORDER[p_idx]
        years = DASHA_YEARS[planet]
        ss_span = (years / TOTAL_DASHA_YEARS) * sub_lord_span_min
        if (cur_ss + ss_span) + EPS >= minutes_into_sub:
            sub_sub_lord = planet
            sub_sub_index = i
            minutes_into_sub_sub = minutes_into_sub - cur_ss
            break
        cur_ss += ss_span

    if sub_sub_lord is None:
        # fallback
        sub_sub_index = 8
        sub_sub_lord = VIMSHOTTARI_ORDER[(start_sub_idx + 8) % 9]
        minutes_into_sub_sub = minutes_into_sub - cur_ss

    return {
        "nakshatra": nak_name,
        "nakshatra_lord": star_lord,
        "sub_lord": sub_lord,
        "sub_sub_lord": sub_sub_lord,
        # Diagnostic fields
        "degrees_in_nak": round(degrees_in_nak, 6),
        "minutes_in_nak": round(minutes_in_nak, 6),
        "sub_index": sub_index,
        "minutes_into_sub": round(minutes_into_sub, 6),
    }
