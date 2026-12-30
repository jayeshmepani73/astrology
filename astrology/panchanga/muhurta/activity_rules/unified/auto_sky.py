"""AUTO sky facts the texts read, computed from the existing engine.

Not mixed into ``rule_facts`` (RULES goldens stay unchanged). The panditji
path and ``auto_facts(..., sky=, s=)`` add these to ctx so ``in`` clauses
see them. Vishnu's sleep (``hari``) and adhika masa already live on rule_facts.
Jupiter in Leo is ``facts['jup'] == 'Leo'``.
"""

from __future__ import annotations

import datetime
import math

from astronomy import jme_compat as jme
from astronomy.retro_combust import compute_retrograde_and_combust

from .sky import Sky

# Classical mean motion of Jupiter, degrees per day (~12 years per circle).
_JUP_MEAN = 360.0 / 4332.589
# Days either side of asta used for "newly risen" / "about to set" (bala / vrddha).
_BALA_DAYS = 5.0
# Ashtaka months (amanta): Margashirsha, Pausha, Magha, Phalguna.
_ASHTAKA_MASA = frozenset({8, 9, 10, 11})
# Venus: own Taurus/Libra, exaltation Pisces, friends Mercury and Saturn.
_VENUS_OWN_FRIEND_EXALT = frozenset(
    {"Taurus", "Libra", "Pisces", "Gemini", "Virgo", "Capricorn", "Aquarius"}
)
_SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]
_VARA_LORD = {
    "Sunday": "Sun",
    "Monday": "Moon",
    "Tuesday": "Mars",
    "Wednesday": "Mercury",
    "Thursday": "Jupiter",
    "Friday": "Venus",
    "Saturday": "Saturn",
}
_BENEFIC = frozenset({"Jupiter", "Venus", "Mercury", "Moon"})


def _tithi_at(sky: Sky, jd: float) -> int:
    return Sky.at(sky.tithi, jd)


def _tithi_span(sky: Sky, s: float) -> tuple[float, float | None]:
    i = 0
    tl = sky.tithi
    # last start <= s
    lo, hi = 0, len(tl)
    while lo < hi:
        mid = (lo + hi) // 2
        if tl[mid][0] <= s:
            lo = mid + 1
        else:
            hi = mid
    i = lo - 1
    start = tl[i][0]
    end = tl[i + 1][0] if i + 1 < len(tl) else None
    return start, end


def _month_bounds(sky: Sky, s: float) -> tuple[float, float | None]:
    """Amanta month [start, end) from tithi-1 starts."""
    starts = [jd for jd, t in sky.tithi if t == 1]
    start = starts[0] if starts else sky.pad[0]
    end = None
    for jd in starts:
        if jd <= s:
            start = jd
        elif end is None:
            end = jd
            break
    return start, end


def _paksha_bounds(sky: Sky, s: float) -> tuple[float, float | None]:
    """Fortnight starting at tithi 1 or 16."""
    starts = [jd for jd, t in sky.tithi if t in (1, 16)]
    start = starts[0] if starts else sky.pad[0]
    end = None
    for jd in starts:
        if jd <= s:
            start = jd
        elif end is None:
            end = jd
            break
    return start, end


def _count_rises(sky: Sky, a: float, b: float | None) -> int:
    end = b if b is not None else sky.pad[1]
    n = 0
    for jd, kind, *_ in sky.events:
        if kind != "rise":
            continue
        if a <= jd < end:
            n += 1
    return n


def _boundary_in(tl: list, a: float, b: float | None) -> bool:
    end = b if b is not None else a + 1
    for jd, _val in tl[1:]:
        if a < jd <= end:
            return True
        if jd > end:
            break
    return False


def _sankranti_jd(sky: Sky, s: float) -> float | None:
    """Sun-sign change on the sunrise-day holding s, if any."""
    rise, _sset, nxt, _civil = sky.day_of(s)
    end = nxt if nxt is not None else rise + 1
    prev = None
    for jd, val in sky.sun_sign:
        if prev is not None and rise <= jd < end:
            return jd
        if jd <= s:
            prev = (jd, val)
        elif jd >= end:
            break
    return None


# Next-eclipse searches, keyed by the exact search start. Every activity scan
# over the same days asks the same questions.
_ECLIPSE_CACHE: dict = {}
_ECLIPSE_SPANS: dict[str, list[tuple[float, float]]] = {}


def _next_eclipse(kind: str, start: float) -> tuple:
    key = (kind, start)
    hit = _ECLIPSE_CACHE.get(key)
    if hit is None:
        try:
            if kind == "solar":
                ret, tret, _ = jme.sol_eclipse_when_glob(start, jme.FLG_JME, 0, False)
            else:
                ret, tret, _ = jme.lun_eclipse_when(start, jme.FLG_JME, False)
        except Exception:
            ret, tret = -1, (0.0,)
        hit = _ECLIPSE_CACHE[key] = (ret, tret)
    return hit


def _eclipse_on_day(rise: float, nxt: float | None) -> dict:
    """Global solar/lunar eclipse whose maximum falls on this sunrise-day."""
    end = nxt if nxt is not None else rise + 1
    out = {
        "day.has_eclipse": False,
        "day.has_solar_eclipse": False,
    }
    start = rise - 0.1

    def on_day(kind: str) -> bool:
        # An earlier search found the next eclipse. Reuse it while this day
        # is before that eclipse or the eclipse clearly falls on this day.
        # Ambiguous cases near a boundary search again from this day's start.
        for s0, eclipse in reversed(_ECLIPSE_SPANS.get(kind, [])):
            if s0 <= start:
                if end < eclipse - 0.01:
                    return False
                if rise + 0.01 < eclipse < end - 0.01:
                    return True
        ret, tret = _next_eclipse(kind, start)
        if ret >= 0 and math.isfinite(tret[0]) and tret[0] > start:
            spans = _ECLIPSE_SPANS.setdefault(kind, [])
            spans.append((start, tret[0]))
            if len(spans) > 64:
                del spans[0]
        return bool(ret >= 0 and rise <= tret[0] < end)

    solar = on_day("solar")
    lunar = on_day("lunar")
    out["day.has_eclipse"] = bool(solar or lunar)
    out["day.has_solar_eclipse"] = bool(solar)
    return out


def _planet_states(s: float) -> dict:
    now = compute_retrograde_and_combust(s)
    past = compute_retrograde_and_combust(s - _BALA_DAYS)
    future = compute_retrograde_and_combust(s + _BALA_DAYS)

    def combust(name: str, at=now) -> bool:
        return bool((at.get(name) or {}).get("is_combust"))

    def retro(name: str) -> bool:
        return bool((now.get(name) or {}).get("is_retrograde"))

    def speed(name: str) -> float:
        return float((now.get(name) or {}).get("speed_deg_per_day") or 0.0)

    def lon(name: str) -> float | None:
        v = (now.get(name) or {}).get("lon")
        return None if v is None else float(v)

    j_asta = combust("Jupiter")
    v_asta = combust("Venus")
    m_asta = combust("Mars")
    me_asta = combust("Mercury")
    mo_asta = combust("Moon")
    j_vakra = retro("Jupiter")
    j_aticara = speed("Jupiter") > _JUP_MEAN
    j_vrddha = (not j_asta) and combust("Jupiter", future)
    v_bala = (not v_asta) and (combust("Venus", past) or combust("Venus", future))
    j_bala = (not j_asta) and (combust("Jupiter", past) or j_vrddha)
    v_rises = combust("Venus", past) and not v_asta

    venus_lon = lon("Venus")
    sun_lon = lon("Sun")
    # Sun is not in compute_retrograde_and_combust (excluded). Get from Venus sep?
    # We'll fill visible_side from elongation in sky_auto_facts using jme.

    out = {
        "planet.jupiter_asta": j_asta,
        "planet.venus_asta": v_asta,
        "planet.mars_asta": m_asta,
        "planet.mercury_asta": me_asta,
        "planet.moon_or_venus_asta": mo_asta or v_asta,
        "planet.jupiter_or_venus_asta": j_asta or v_asta,
        "planet.jupiter_vakra_or_aticara": j_vakra or j_aticara,
        "planet.jupiter_vrddha": j_vrddha,
        "planet.venus_bala_vrddha": v_bala,
        "planet.jupiter_or_venus_bala_vrddha": j_bala or v_bala,
        "planet.jupiter_or_venus_asta_bala_vrddha": j_asta
        or v_asta
        or j_bala
        or v_bala,
        "planet.venus_bala_vrddha_or_asta": v_asta or v_bala,
        "planet.venus_rises_this_day": v_rises,
        "planet.mars_venus_or_mercury_vakra_or_asta": (
            retro("Mars")
            or combust("Mars")
            or retro("Venus")
            or v_asta
            or retro("Mercury")
            or me_asta
        ),
        "_venus_lon": venus_lon,
        "_planet_lons": {
            n: lon(n) for n in ("Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
        },
    }
    return out


def _sun_lon(jd: float) -> float:
    from astronomy.ephemeris import _set_ayanamsa

    _set_ayanamsa(jd)
    return jme.calc_ut(jd, jme.SUN, jme.FLG_JME | jme.FLG_SIDEREAL)[0][0] % 360


def sky_auto_facts(
    sky: Sky,
    s: float,
    facts: dict | None = None,
    *,
    direction: str | None = None,
) -> dict:
    """Caller-field AUTO sky facts at instant ``s`` (Julian day UT)."""
    facts = facts or {}
    out: dict = {}
    rise, sset, nxt, civil = sky.day_of(s)
    tnum = int(facts.get("tnum") or _tithi_at(sky, s))
    tord = (tnum - 1) % 15 + 1
    paksha = facts.get("paksha") or ("Shukla" if tnum <= 15 else "Krishna")
    am, _pm, adhika = Sky.at(sky.month, s)

    # Already on rule_facts; also expose the caller-field aliases.
    if facts.get("sankranti") is not None:
        out["day.is_surya_sankranti"] = bool(facts["sankranti"])
    if facts.get("day") is not None:
        out["sun.has_risen"] = bool(facts["day"])

    # Tithi / paksha / masa kshaya.
    t_rise = _tithi_at(sky, rise)
    t_nxt = _tithi_at(sky, nxt) if nxt is not None else t_rise
    # A tithi is lost on the day when two tithi-numbers are skipped at sunrise.
    step = (t_nxt - t_rise) % 30
    out["day.tithi_kshaya"] = step >= 2
    t_start, t_end = _tithi_span(sky, s)
    # Current tithi has no sunrise if no rise falls in [t_start, t_end).
    out["tithi.is_kshaya"] = _count_rises(sky, t_start, t_end) == 0
    p0, p1 = _paksha_bounds(sky, s)
    if p1 is not None and p0 > sky.pad[0] + 1e-6:
        out["paksha_days"] = _count_rises(sky, p0, p1)
    m0, m1 = _month_bounds(sky, s)
    # Kshaya masa: the sun changes sign twice or more in the lunar month.
    signs = set()
    end_m = m1 if m1 is not None else sky.pad[1]
    for jd, val in sky.sun_sign:
        if m0 <= jd < end_m:
            signs.add(val)
        if jd >= end_m:
            break
    # Include the sign at month start.
    signs.add(Sky.at(sky.sun_sign, m0))
    # Number of sankrantis = distinct signs minus 1, or count transitions.
    n_sank = 0
    prev = None
    for jd, val in sky.sun_sign:
        if jd < m0:
            prev = val
            continue
        if jd >= end_m:
            break
        if prev is not None and val != prev:
            n_sank += 1
        prev = val
    if m1 is not None and m0 > sky.pad[0] + 1e-6:
        out["masa.is_kshaya"] = n_sank >= 2
    # adhika is already facts['adhika']; n_sank == 0 is adhika.

    out["day.touched_by_two_tithis"] = _boundary_in(sky.tithi, rise, nxt)
    out["day.touched_by_two_nakshatras"] = _boundary_in(
        # pada timeline: nakshatra changes every 4 padas; use nak at boundaries
        # Sky has no nak timeline; use pada // 4 changes via pada list.
        [(jd, val // 4) for jd, val in sky.pada],
        rise,
        nxt,
    )

    sk = _sankranti_jd(sky, s)
    if sk is not None:
        out["day.is_surya_sankranti"] = True
        nadis = int(round(abs(s - sk) * 60))
        out["sankranti.nadis_distance"] = max(0, min(60, nadis))
    elif "day.is_surya_sankranti" not in out:
        out["day.is_surya_sankranti"] = False

    # Vows, ashtaka, pradosha, holashtaka, shraddha, parva.
    out["day.pradosha"] = tord == 13 and (sset is None or s >= sset)
    out["day.is_ashtaka"] = paksha == "Krishna" and tord == 8 and am in _ASHTAKA_MASA
    out["day.is_vrata_day"] = tord == 11  # ekadashi
    out["day.is_shraddha_day"] = bool(
        facts.get("ama")
        or out["day.is_ashtaka"]
        or (paksha == "Krishna" and tord in (8, 13, 14))
        or tnum == 30
    )
    # Holashtaka: the eight days ending at Phalguna purnima (Holi).
    holashtaka = False
    if am == 11 and not adhika and paksha == "Shukla" and 8 <= tord <= 15:
        holashtaka = True
    out["period.holashtaka"] = holashtaka

    # Festival within ten days: purnima, amavasya, or sankranti in [civil, +10).
    fest = bool(facts.get("ama") or facts.get("pur") or out["day.is_surya_sankranti"])
    if not fest and nxt is not None:
        ahead = rise
        for _ in range(10):
            r2, _ss2, n2, _c2 = sky.day_of(ahead + 0.6)
            if n2 is None or n2 <= r2:
                break
            t2 = _tithi_at(sky, r2)
            if t2 in (15, 30) or _sankranti_jd(sky, r2) is not None:
                fest = True
                break
            ahead = n2
    out["event.festival_within_ten_days"] = fest

    # Eclipses on this sunrise-day (global maximum).
    out.update(_eclipse_on_day(rise, nxt))

    # Planet asta, retrograde, bala/vrddha.
    st = _planet_states(s)
    venus_lon = st.pop("_venus_lon", None)
    lons = st.pop("_planet_lons", {})
    out.update(st)

    sun_lon = _sun_lon(s)
    if venus_lon is None:
        venus_lon = lons.get("Venus")
    if venus_lon is not None:
        # Elongation: Venus minus Sun, 0-360. 0-180 = east of Sun = evening (west sky).
        elong = (venus_lon - sun_lon) % 360
        out["venus.visible_side"] = "west" if elong < 180 else "east"
        sign = _SIGNS[int(venus_lon % 360 // 30)]
        out["venus.in_own_friend_or_exaltation_sign"] = sign in _VENUS_OWN_FRIEND_EXALT

    # Weekday lord in the lagna; benefic in the lagna.
    if facts.get("lagna") and facts.get("vara"):
        lord = _VARA_LORD.get(str(facts["vara"]))
        lord_lon = lons.get(lord) if lord else None
        lagna = facts["lagna"]
        if lord_lon is not None:
            out["planet.vara_lord_in_lagna"] = (
                _SIGNS[int(lord_lon % 360 // 30)] == lagna
            )
        occupied = False
        joined = False
        for name in _BENEFIC:
            ln = lons.get(name)
            if ln is None:
                continue
            if _SIGNS[int(ln % 360 // 30)] == lagna:
                occupied = True
                joined = True
        if facts.get("lagna"):
            out["lagna.occupied_by_benefic"] = occupied
            out["lagna.joined_by_benefic"] = joined

    # Venus relative to the journey: only filled when a direction is known.
    # (Azimuth vs travel bearing is applied in the travel helper; left unset here
    # unless direction is already a cardinal and we can compare elongation to it.)
    _ = direction  # filled by direction_from_city / travel helper later
    return out
