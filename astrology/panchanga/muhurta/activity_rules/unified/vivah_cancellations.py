"""Classical vivah dosha cancellations (Arsha-first defaults, variants as options).

Pure data tables and deterministic evaluation functions over an already-computed
instant's facts, context, and planetary positions. Designed for 1:1 parity
between Python (astrology) and Dart (nirnay).

Default-selection contract:
- Sage-attributed (Arsha) texts set the defaults:
  * Strong benefic (Jupiter, Venus, Mercury) in a kendra (1, 4, 7, 10):
    Narada Purana 1.56.482; Narada Samhita 29.119-122.
  * Abhijit muhurta at midday (excluding Wednesday):
    Narada Purana 1.56.512-514; Narada Samhita 29.145-147;
    Vriddha Vasishtha Samhita 43.154.
  * Vargottama lagna:
    Narada Samhita 29.120; Muhurta Chintamani 6.85, 6.90.
  * Mahadosha guard (strict by default):
    Narada Samhita 29.148; Narada Purana 1.56.445, 452-453, 460-462, 471.
  * Godhuli restricted to eastern regions and Kalinga by default:
    Narada Samhita 29.145 (with Brhat Samhita 102.13, Vivahapatala 83,
    Muhurta Chintamani 6.100-102 as an all-regions option).
  * Siddhi yogas (weekday + nakshatra):
    Garuda Purana 1.59.44-45.
- Where no Arsha text gives a counter-rule, verified classical targeted
  cancellations apply with configurable options:
  * Vishti (Bhadra) first-half at night, second-half by day, and last 3 ghatis
    tail (Muhurta Chintamani 1.44; disputed by Piyushadhara and Muhurta
    Martanda).
  * Sun-sign month allowances (Muhurta Chintamani 6.13; Samskara Ratnamala
    p.459; Nirnayasindhu p.230).
  * Jupiter in own or exalted sign lifting Jupiter motion faults (Samskara
    Ratnamala p.465; Nirnayasindhu p.228).
  * Kuyoga cancellation after first yama with favourable Moon (Muhurta
    Chintamani 1.41-42).
  * Lagna and Moon placement cancellations (Muhurta Chintamani 6.83, 6.88,
    4.7, 6.58; Narada Samhita 29.51-52; Narada Purana 1.56.458-459).
"""

from __future__ import annotations

import functools
from typing import Any

from astronomy import jme_compat as jme
from astronomy.retro_combust import compute_retrograde_and_combust

from .exact import cut_part
from .sky import Sky

SIGNS: tuple[str, ...] = (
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
)
SIGN_INDEX: dict[str, int] = {s: i for i, s in enumerate(SIGNS)}

# Whole-sign planetary lordship (0=Aries .. 11=Pisces).
SIGN_LORD: tuple[str, ...] = (
    "Mars",
    "Venus",
    "Mercury",
    "Moon",
    "Sun",
    "Mercury",
    "Venus",
    "Mars",
    "Jupiter",
    "Saturn",
    "Saturn",
    "Jupiter",
)

OWN_SIGNS: dict[str, frozenset[int]] = {
    "Sun": frozenset({4}),
    "Moon": frozenset({3}),
    "Mars": frozenset({0, 7}),
    "Mercury": frozenset({2, 5}),
    "Jupiter": frozenset({8, 11}),
    "Venus": frozenset({1, 6}),
    "Saturn": frozenset({9, 10}),
}

EXALTATION_SIGN: dict[str, int] = {
    "Sun": 0,  # Aries
    "Moon": 1,  # Taurus
    "Mars": 9,  # Capricorn
    "Mercury": 5,  # Virgo
    "Jupiter": 3,  # Cancer
    "Venus": 11,  # Pisces
    "Saturn": 6,  # Libra
}

DEBILITATION_SIGN: dict[str, int] = {
    "Sun": 6,  # Libra
    "Moon": 7,  # Scorpio
    "Mars": 3,  # Cancer
    "Mercury": 11,  # Pisces
    "Jupiter": 9,  # Capricorn
    "Venus": 5,  # Virgo
    "Saturn": 0,  # Aries
}

# Natural friendships (Naisargika Maitri).
FRIENDS: dict[str, frozenset[str]] = {
    "Sun": frozenset({"Moon", "Mars", "Jupiter"}),
    "Moon": frozenset({"Sun", "Mercury"}),
    "Mars": frozenset({"Sun", "Moon", "Jupiter"}),
    "Mercury": frozenset({"Sun", "Venus"}),
    "Jupiter": frozenset({"Sun", "Moon", "Mars"}),
    "Venus": frozenset({"Mercury", "Saturn"}),
    "Saturn": frozenset({"Mercury", "Venus"}),
}

ENEMIES: dict[str, frozenset[str]] = {
    "Sun": frozenset({"Venus", "Saturn"}),
    "Moon": frozenset(),
    "Mars": frozenset({"Mercury"}),
    "Mercury": frozenset({"Moon"}),
    "Jupiter": frozenset({"Mercury", "Venus"}),
    "Venus": frozenset({"Sun", "Moon"}),
    "Saturn": frozenset({"Sun", "Moon", "Mars"}),
}

# Benefic signs (owned by Moon, Mercury, Jupiter, Venus).
BENEFIC_SIGNS: frozenset[int] = frozenset({1, 2, 3, 5, 6, 8, 11})

# Garuda Purana 1.59.44-45 Siddhi yogas (weekday, nakshatra).
SIDDHI_YOGAS: frozenset[tuple[str, str]] = frozenset(
    {
        ("Sunday", "Hasta"),
        ("Monday", "Mrigashira"),
        ("Tuesday", "Ashvini"),
        ("Wednesday", "Anuradha"),
        ("Thursday", "Pushya"),
        ("Friday", "Revati"),
        ("Saturday", "Rohini"),
    }
)

# Vishti karana numbers (1..60): odd = first half of tithi, even = second half.
VISHTI_KARANA_NUMS: frozenset[int] = frozenset({8, 15, 22, 29, 36, 43, 50, 57})

# Eastern regions for Godhuli per Narada Samhita 29.145.
EASTERN_REGIONS: frozenset[str] = frozenset({"kalinga", "gauda", "magadha"})

# 1 ghati = 24 minutes = 1/60 day; half ghati = 12 minutes = 1/120 day.
HALF_GHATI_DAYS: float = 1.0 / 120.0
THREE_GHATIS_DAYS: float = 3.0 / 60.0

KENDRA_HOUSES: frozenset[int] = frozenset({1, 4, 7, 10})
KENDRA_TRIKONA_HOUSES: frozenset[int] = frozenset({1, 4, 5, 7, 9, 10})

# Default cancellation options (Arsha-first).
DEFAULT_CANCELLATION_OPTIONS: dict[str, Any] = {
    "blanket_benefic_houses": "kendra",  # "kendra" (Arsha) | "kendra_trikona" (MC 6.89-91)
    "mahadosha_guard": "strict",  # "strict" (Arsha) | "permissive"
    "godhuli_mode": "eastern_only",  # "eastern_only" (Arsha NS 29.145) | "all_regions" | "off"
    "vishti_cancellation_mode": "mc_1_44",  # "mc_1_44" | "tail_only" | "off"
    "siddhi_yoga_mode": "on",  # "on" (Arsha GP 1.59.44-45) | "exclude_thu_pushya" | "off"
}

# Factors that represent ordinary panchanga / lagna / muhurta faults (non-mahadosha).
GODHULI_TARGET_FACTORS: frozenset[str] = frozenset(
    {
        "nakshatra",
        "tithi",
        "karana",
        "karana+tithi",
        "lagna",
        "yoga",
        "vara",
        "time",
        "time+vara",
        "tithi+vara",
        "vara+nakshatra",
        "tithi+nakshatra",
    }
)

KUYOGA_FACTORS: frozenset[str] = frozenset(
    {
        "tithi+vara",
        "vara+nakshatra",
        "tithi+nakshatra",
        "yoga",
    }
)

# Clause IDs / factor names that are mahadoshas under strict Arsha guard.
_STRICT_MAHADOSHA_FACTORS: frozenset[str] = frozenset(
    {
        "hari",
        "adhika",
        "kshaya_paksha",
        "pratikula",
        "event_day",
        "jupiter",
    }
)

_PERMISSIVE_MAHADOSHA_FACTORS: frozenset[str] = frozenset(
    {
        "pratikula",
    }
)


def cancellations_enabled(cfg: dict | None) -> bool:
    """True when vivah dosha cancellations are enabled (default True)."""
    if not cfg:
        return True
    return bool(cfg.get("cancellations_on", True))


def cancellation_options(cfg: dict | None) -> dict[str, Any]:
    """Resolved cancellation options with Arsha-first defaults."""
    opts = dict(DEFAULT_CANCELLATION_OPTIONS)
    if cfg and isinstance(cfg.get("cancellations"), dict):
        for k, v in cfg["cancellations"].items():
            if k in opts and v is not None:
                opts[k] = v
    return opts


# ---------------------------------------------------------------------------
# Planetary positions, dignity, strength, and aspects (exact sidereal)
# ---------------------------------------------------------------------------


def navamsha_sign_of(lon_deg: float) -> int:
    """Sidereal navamsha sign index (0..11) from longitude in degrees."""
    return int((lon_deg % 360.0) * 9.0 / 30.0) % 12


def house_from(lagna_idx: int, planet_sign_idx: int) -> int:
    """Whole-sign house (1..12) of planet from lagna."""
    return (planet_sign_idx - lagna_idx) % 12 + 1


def is_in_enemy_sign(planet: str, sign_idx: int) -> bool:
    lord = SIGN_LORD[sign_idx]
    return lord in ENEMIES.get(planet, frozenset())


def is_in_friend_sign(planet: str, sign_idx: int) -> bool:
    lord = SIGN_LORD[sign_idx]
    return lord in FRIENDS.get(planet, frozenset())


def is_own_exalt_or_friend(planet: str, sign_idx: int) -> bool:
    return (
        sign_idx in OWN_SIGNS.get(planet, frozenset())
        or EXALTATION_SIGN.get(planet) == sign_idx
        or is_in_friend_sign(planet, sign_idx)
    )


def is_strong_benefic(planet: str, info: dict[str, Any] | None) -> bool:
    """True when Jupiter, Venus, or Mercury is not combust and not debilitated."""
    if planet not in ("Jupiter", "Venus", "Mercury") or not info:
        return False
    if info.get("is_combust"):
        return False
    sign_idx = info.get("sign_idx")
    if sign_idx is None:
        return False
    return DEBILITATION_SIGN.get(planet) != sign_idx


def planet_aspects_sign(planet: str, from_sign: int, target_sign: int) -> bool:
    """Graha drishti: 7th for all planets, plus 5th/9th for Jupiter, 4th/8th for Mars, 3rd/10th for Saturn."""
    diff = (target_sign - from_sign) % 12 + 1
    if diff == 1 or diff == 7:
        return True
    if planet == "Jupiter" and diff in (5, 9):
        return True
    if planet == "Mars" and diff in (4, 8):
        return True
    if planet == "Saturn" and diff in (3, 10):
        return True
    return False


def _planets_from_ctx_or_sky(
    sky: Sky,
    jd: float,
    facts: dict[str, Any],
    ctx: dict[str, Any],
) -> dict[str, dict[str, Any]]:
    """Exact planetary states using cached auto_sky longitudes + exact sky timelines.

    Falls back to planet_snapshot(jd) only when auto_sky _planet_lons is absent.
    """
    lons = ctx.get("_planet_lons")
    if not isinstance(lons, dict):
        return planet_snapshot(jd)

    # Exact Moon sign & navamsha from sky.pada (0..107: 9 padas per sign, mod 12 = navamsha).
    pada = int(Sky.at(sky.pada, jd))
    moon_sidx = (pada // 9) % 12
    moon_nidx = pada % 12

    # Exact Sun & Jupiter signs from sky timelines (or facts).
    sun_sidx = int(Sky.at(sky.sun_sign, jd))
    jup_sidx = int(Sky.at(sky.jup_sign, jd))

    def _row(
        name: str, fallback_sidx: int | None = None, combust_key: str | None = None
    ) -> dict[str, Any]:
        lon = lons.get(name)
        if lon is not None:
            fl = float(lon) % 360.0
            sidx = fallback_sidx if fallback_sidx is not None else int(fl // 30.0) % 12
            nidx = navamsha_sign_of(fl)
        else:
            fl = 0.0
            sidx = fallback_sidx if fallback_sidx is not None else 0
            nidx = sidx
        return {
            "lon": fl,
            "sign_idx": sidx,
            "sign": SIGNS[sidx],
            "nav_idx": nidx,
            "is_combust": bool(ctx.get(combust_key)) if combust_key else False,
            "is_retrograde": False,
        }

    return {
        "Sun": {
            "lon": sun_sidx * 30.0,
            "sign_idx": sun_sidx,
            "sign": SIGNS[sun_sidx],
            "nav_idx": sun_sidx,
            "is_combust": False,
            "is_retrograde": False,
        },
        "Moon": {
            "lon": float(lons.get("Moon") or 0.0) % 360.0,
            "sign_idx": moon_sidx,
            "sign": SIGNS[moon_sidx],
            "nav_idx": moon_nidx,
            "is_combust": False,
            "is_retrograde": False,
        },
        "Mars": _row("Mars", combust_key="planet.mars_asta"),
        "Mercury": _row("Mercury", combust_key="planet.mercury_asta"),
        "Jupiter": _row(
            "Jupiter", fallback_sidx=jup_sidx, combust_key="planet.jupiter_asta"
        ),
        "Venus": _row("Venus", combust_key="planet.venus_asta"),
        "Saturn": _row("Saturn"),
    }


@functools.lru_cache(maxsize=4096)
def planet_snapshot(jd: float) -> dict[str, dict[str, Any]]:
    """Exact sidereal sign, navamsha, combustion, and retrograde state at jd."""
    return _planet_snapshot(jd, None)


@functools.lru_cache(maxsize=4096)
def _selected_planets(jd: float, needed: frozenset[str]) -> dict[str, dict[str, Any]]:
    return _planet_snapshot(jd, needed)


def _planet_snapshot(
    jd: float, needed: frozenset[str] | None
) -> dict[str, dict[str, Any]]:
    from astronomy.ephemeris import _set_ayanamsa

    _set_ayanamsa(jd)
    if needed is None:
        rc_data = compute_retrograde_and_combust(jd)
    elif needed - {"Sun"}:
        rc_data = compute_retrograde_and_combust(jd, only=needed)
    else:
        rc_data = {}
    out: dict[str, dict[str, Any]] = {}

    if needed is None or "Sun" in needed:
        sun_lon = (
            float(jme.calc_ut(jd, jme.SUN, jme.FLG_JME | jme.FLG_SIDEREAL)[0][0])
            % 360.0
        )
        out["Sun"] = {
            "lon": sun_lon,
            "sign_idx": int(sun_lon // 30.0) % 12,
            "sign": SIGNS[int(sun_lon // 30.0) % 12],
            "nav_idx": navamsha_sign_of(sun_lon),
            "is_combust": False,
            "is_retrograde": False,
        }

    for name, body in (
        ("Moon", jme.MOON),
        ("Mars", jme.MARS),
        ("Mercury", jme.MERCURY),
        ("Jupiter", jme.JUPITER),
        ("Venus", jme.VENUS),
        ("Saturn", jme.SATURN),
    ):
        if needed is not None and name not in needed:
            continue
        row = rc_data.get(name) or {}
        lon = row.get("lon")
        if lon is None:
            lon = (
                float(jme.calc_ut(jd, body, jme.FLG_JME | jme.FLG_SIDEREAL)[0][0])
                % 360.0
            )
        else:
            lon = float(lon) % 360.0
        sidx = int(lon // 30.0) % 12
        out[name] = {
            "lon": lon,
            "sign_idx": sidx,
            "sign": SIGNS[sidx],
            "nav_idx": navamsha_sign_of(lon),
            "is_combust": bool(row.get("is_combust")),
            "is_retrograde": bool(row.get("is_retrograde")),
        }
    return out


_SNAPSHOT_PLANETS = frozenset(
    ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
)


class _LazyPlanets(dict[str, dict[str, Any]]):
    """Exact planet states, computed on first access and batched when possible."""

    def __init__(self, jd: float, expected: frozenset[str]) -> None:
        super().__init__()
        self.jd = jd
        self.expected = expected
        self.started = False

    def _resolve(self, name: str) -> dict[str, Any] | None:
        if dict.__contains__(self, name):
            return dict.__getitem__(self, name)
        if name not in _SNAPSHOT_PLANETS:
            return None
        if not self.started:
            self.started = True
            batch = frozenset(self.expected | {name})
        else:
            batch = frozenset((name,))
        dict.update(self, _selected_planets(self.jd, batch))
        return dict.__getitem__(self, name)

    def __getitem__(self, name: str) -> dict[str, Any]:
        value = self._resolve(name)
        if value is None:
            raise KeyError(name)
        return value

    def get(self, name: str, default: Any = None) -> Any:
        value = self._resolve(name)
        return default if value is None else value


class _DeferredPlanet(dict[str, Any]):
    """One planet's state, read only when a condition needs one of its fields."""

    def __init__(self, planets: _LazyPlanets, name: str) -> None:
        super().__init__()
        self.planets = planets
        self.name = name

    def _load(self) -> None:
        if not dict.__len__(self):
            dict.update(self, self.planets[self.name])

    def __getitem__(self, key: str) -> Any:
        self._load()
        return dict.__getitem__(self, key)

    def get(self, key: str, default: Any = None) -> Any:
        self._load()
        return dict.get(self, key, default)

    def __bool__(self) -> bool:
        self._load()
        return bool(dict.__len__(self))


# ---------------------------------------------------------------------------
# Vishti / Godhuli / Yama helpers
# ---------------------------------------------------------------------------


def vishti_span_at(sky: Sky, jd: float) -> tuple[int, float, float] | None:
    """If jd lies in a Vishti karana, return (karana_num, start_jd, end_jd)."""
    tl = sky.karana
    lo, hi = 0, len(tl)
    while lo < hi:
        mid = (lo + hi) // 2
        if tl[mid][0] <= jd:
            lo = mid + 1
        else:
            hi = mid
    i = lo - 1
    if i < 0:
        return None
    knum = int(tl[i][1])
    if knum not in VISHTI_KARANA_NUMS:
        return None
    start = float(tl[i][0])
    end = float(tl[i + 1][0]) if i + 1 < len(tl) else float(sky.pad[1])
    return knum, start, end


def is_in_godhuli(
    sky: Sky,
    jd: float,
    vara: str,
) -> bool:
    """True when jd is in the classical Godhuli window around sunset.

    Half a ghati (12 min) before sunset to half a ghati (12 min) after sunset;
    on Thursday after sunset only, and on Saturday before sunset only
    (Muhurta Chintamani 6.100-102).
    """
    _rise, sset, _nxt, _civil = sky.day_of(jd)
    if sset is None:
        return False
    if vara == "Thursday":
        return sset <= jd < sset + HALF_GHATI_DAYS
    if vara == "Saturday":
        return sset - HALF_GHATI_DAYS <= jd < sset
    return (sset - HALF_GHATI_DAYS) <= jd < (sset + HALF_GHATI_DAYS)


def is_after_first_yama(sky: Sky, jd: float) -> bool:
    """True during daytime after the first yama (first quarter of sunrise..sunset)."""
    rise, sset, _nxt, _civil = sky.day_of(jd)
    if sset is None:
        return False
    yama1_end = cut_part(rise, sset, 1, 4)
    return yama1_end <= jd < sset


# ---------------------------------------------------------------------------
# Boundary cuts for exact window scanning
# ---------------------------------------------------------------------------


def cancellation_cuts(
    sky: Sky,
    start_jd: float,
    end_jd: float,
    cfg: dict | None = None,
) -> list[float]:
    """Exact transition instants for all vivah cancellation triggers in (start_jd, end_jd)."""
    if not cancellations_enabled(cfg):
        return []
    pts: set[float] = set()

    def add(t: float) -> None:
        if start_jd < t < end_jd:
            pts.add(t)

    # 1. Every lagna & navamsha transition (benefic in kendra/trikona,
    #    vargottama lagna, lagna aspect, godhuli Moon/Mars houses).
    if sky.asc:
        for jd, _ in sky.asc[1:]:
            add(jd)

    # 2. Every Moon navamsha transition (sky.pada) for Moon navamsha rules.
    for jd, _ in sky.pada[1:]:
        add(jd)

    # 3. Sunrise-day cuts: Abhijit (8th of 15 day muhurtas), 1st yama end,
    #    and Godhuli (sunset +/- 12 min).
    for jd, kind, _ in sky.events:
        if kind != "rise":
            continue
        r, st, _nx, _ = sky.day_of(jd)
        if st is None:
            continue
        add(cut_part(r, st, 7, 15))
        add(cut_part(r, st, 8, 15))
        add(cut_part(r, st, 1, 4))
        add(st - HALF_GHATI_DAYS)
        add(st)
        add(st + HALF_GHATI_DAYS)

    # 4. Vishti tail start (last 3 ghatis = 72 min before Vishti end).
    tl = sky.karana
    for idx, (k_start, k_val) in enumerate(tl):
        if int(k_val) not in VISHTI_KARANA_NUMS:
            continue
        k_end = float(tl[idx + 1][0]) if idx + 1 < len(tl) else float(sky.pad[1])
        tail_start = k_end - THREE_GHATIS_DAYS
        if tail_start > k_start:
            add(tail_start)
        add(k_start)
        add(k_end)

    return sorted(pts)


# ---------------------------------------------------------------------------
# Mahadosha detection
# ---------------------------------------------------------------------------


def _factor_is_mahadosha(
    fac: str,
    facts: dict[str, Any],
    ctx: dict[str, Any],
    vetoes: list[str],
    guard_mode: str,
) -> bool:
    """True when fac represents an uncancellable mahadosha under guard_mode."""
    parts = set(fac.split("+"))
    if guard_mode == "permissive":
        if parts & _PERMISSIVE_MAHADOSHA_FACTORS:
            return True
        if ctx.get("day.has_eclipse") or ctx.get("day.has_solar_eclipse"):
            if parts & {"condition", "time", "day"}:
                return True
        return False

    # Strict Arsha guard (Narada Samhita 29.148; Narada Purana 1.56.445, 452-453, 460-462, 471).
    if parts & _STRICT_MAHADOSHA_FACTORS:
        return True
    if "season" in parts:
        if facts.get("hari") or facts.get("adhika") or ctx.get("masa.is_kshaya"):
            return True
    if "planet_state" in parts:
        if (
            ctx.get("planet.jupiter_asta")
            or ctx.get("planet.venus_asta")
            or ctx.get("planet.jupiter_or_venus_asta")
            or ctx.get("planet.jupiter_or_venus_asta_bala_vrddha")
        ):
            return True
    if "condition" in parts:
        if (
            ctx.get("day.has_eclipse")
            or ctx.get("day.has_solar_eclipse")
            or ctx.get("pratikula.active")
        ):
            return True
    if "nakshatra" in parts or "tithi" in parts:
        if any("gandanta" in str(cid).lower() for cid in vetoes):
            return True
    return False


# ---------------------------------------------------------------------------
# Samskara Ganapati combined-prohibition guard (VIVAH-SUP-099a fix)
# ---------------------------------------------------------------------------


def _apply_samskara_ganapati_guard(
    v: dict[str, Any],
    facts: dict[str, Any],
    ctx: dict[str, Any],
) -> None:
    """Ensure lifting jupiter_leo never suppresses the Pausha/Chaitra/adhika/Varsha
    parts of Samskara Ganapati's combined prohibition (VIVAH-SUP-099a).
    """
    jup_leo_exempt = bool(
        facts.get("sun") == "Aries"
        or ctx.get("region.north_bhagirathi_or_south_godavari")
    )
    if not jup_leo_exempt:
        return
    vetoes = list(v.get("vetoes") or ())
    if "VIVAH-SUP-099a" in vetoes:
        return
    masa = facts.get("masa")
    adhika = bool(facts.get("adhika"))
    ritu = facts.get("ritu")
    if masa in ("Pausha", "Chaitra") or adhika or ritu == "Varsha":
        vetoes.append("VIVAH-SUP-099a")
        v["vetoes"] = vetoes
        fails = list(v.get("fail_factors") or ())
        if "season" not in fails:
            fails.append("season")
        v["fail_factors"] = fails
        v["status"] = "not_now"
        v["grade"] = None


# ---------------------------------------------------------------------------
# Main cancellation evaluator
# ---------------------------------------------------------------------------


def _make_record(
    *,
    kind: str,
    title: str,
    detail: str,
    source: str,
    arsha: bool,
    cancelled_factors: list[str],
) -> dict[str, Any]:
    return {
        "kind": kind,
        "title": title,
        "detail": detail,
        "source": source,
        "arsha": arsha,
        "cancelled_factors": list(cancelled_factors),
    }


def apply_vivah_cancellations(
    v: dict[str, Any],
    *,
    facts: dict[str, Any],
    ctx: dict[str, Any],
    sky: Sky,
    jd: float,
    cfg: dict[str, Any] | None = None,
    planets: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Apply verified classical vivah dosha cancellations to a resolved verdict.

    Always enforces the Samskara Ganapati combined-prohibition guard so that
    lifting Jupiter-in-Leo never silently drops Pausha/Chaitra/adhika/Varsha.
    When cancellations_enabled(cfg) is False, no new cancellations are
    applied beyond the base engine's existing exemptions.
    """
    out = dict(v)
    out["fail_factors"] = list(out.get("fail_factors") or ())
    out["contested"] = list(out.get("contested") or ())
    out["vetoes"] = list(out.get("vetoes") or ())

    # Bug fix: always prevent jupiter_leo lift from dropping non-Jupiter parts of VIVAH-SUP-099a.
    _apply_samskara_ganapati_guard(out, facts, ctx)

    if not cancellations_enabled(cfg):
        out["cancellations_applied"] = []
        return out

    opts = cancellation_options(cfg)
    active_fails = list(out["fail_factors"])
    active_contested = list(out["contested"])
    if not active_fails and not active_contested:
        out["cancellations_applied"] = []
        return out

    lagna_name = facts.get("lagna")
    lagna_idx = SIGN_INDEX.get(lagna_name) if lagna_name else None
    nav_name = facts.get("nav")
    vara = str(facts.get("vara") or "")
    nak = str(facts.get("nak") or "")
    masa = str(facts.get("masa") or "")
    sun_sign = str(facts.get("sun") or "")
    jup_sign = str(facts.get("jup") or "")
    karana = str(facts.get("karana") or "")
    tnum = int(facts.get("tnum") or 0)
    tord = int(facts.get("tord") or ((tnum - 1) % 15 + 1 if tnum else 0))
    is_day = bool(facts.get("day"))
    is_night = bool(facts.get("night")) or not is_day

    if planets is not None:
        pl = planets
    elif isinstance(ctx.get("_planet_lons"), dict):
        pl = _planets_from_ctx_or_sky(sky, jd, facts, ctx)
    else:
        # Compute only the planets that can affect one of the active factors.
        active = set(active_fails) | set(active_contested)
        needed: set[str] = set()
        if active & {"planet_state", "jupiter"}:
            needed.add("Jupiter")
        if active & (KUYOGA_FACTORS | {"moon_sign", "moon_6_8_12"}):
            needed.add("Moon")
        if "mars_8th" in active:
            needed.add("Mars")
        if "venus_6th" in active:
            needed.add("Venus")
        if "lagna" in active and lagna_idx is not None:
            needed.update((SIGN_LORD[lagna_idx], "Jupiter"))
        if (
            active & GODHULI_TARGET_FACTORS
            and opts["godhuli_mode"] != "off"
            and is_in_godhuli(sky, jd, vara)
        ):
            needed.update(("Moon", "Mars"))
        if any(
            not _factor_is_mahadosha(
                f, facts, ctx, out["vetoes"], opts["mahadosha_guard"]
            )
            for f in active
        ):
            needed.update(("Jupiter", "Venus", "Mercury"))
        if "moon_sign" in active:
            needed.add("Jupiter")
        pl = _LazyPlanets(jd, frozenset(needed))

    applied: list[dict[str, Any]] = []
    cancelled_set: set[str] = set()

    def cancel_factors(
        factors: list[str],
        *,
        kind: str,
        title: str,
        detail: str,
        source: str,
        arsha: bool,
    ) -> None:
        hit = [
            f
            for f in factors
            if (f in active_fails or f in active_contested) and f not in cancelled_set
        ]
        if not hit:
            return
        for f in hit:
            cancelled_set.add(f)
        applied.append(
            _make_record(
                kind=kind,
                title=title,
                detail=detail,
                source=source,
                arsha=arsha,
                cancelled_factors=hit,
            )
        )

    # ------------------------------------------------------------------
    # 1. TARGETED CANCELLATIONS
    # ------------------------------------------------------------------

    # 1a. Sun-sign month allowances (MC 6.13; SRM p.459; Nirnayasindhu p.230).
    if (
        not facts.get("adhika")
        and not facts.get("hari")
        and facts.get("ritu") != "Varsha"
    ):
        month_ok = None
        if masa == "Pausha" and sun_sign == "Capricorn":
            month_ok = "Pausha with the Sun in Capricorn"
        elif masa == "Chaitra" and sun_sign == "Aries":
            month_ok = "Chaitra with the Sun in Aries"
        elif masa == "Ashadha" and sun_sign == "Gemini" and 1 <= tnum <= 10:
            month_ok = "the first third of Ashadha with the Sun in Gemini"
        elif masa == "Kartika" and sun_sign == "Scorpio":
            month_ok = "Kartika with the Sun in Scorpio"
        if month_ok:
            cancel_factors(
                ["masa", "season"],
                kind="targeted",
                title="Sun-sign month allowance",
                detail=f"{month_ok} lifts the forbidden-month fault",
                source="Muhurta Chintamani 6.13; Samskara Ratnamala p.459; Nirnayasindhu p.230",
                arsha=False,
            )

    # 1b. Jupiter in own or exalted sign lifts Jupiter retrograde/fast-motion fault
    #     (Samskara Ratnamala p.465; Nirnayasindhu p.228).
    jup_info = (
        _DeferredPlanet(pl, "Jupiter")
        if isinstance(pl, _LazyPlanets)
        else pl.get("Jupiter") or {}
    )
    if (
        jup_sign in ("Sagittarius", "Pisces", "Cancer")
        and not jup_info.get("is_combust")
        and not ctx.get("planet.jupiter_asta")
        and not ctx.get("planet.venus_asta")
        and not ctx.get("planet.moon_or_venus_asta")
        and not ctx.get("planet.jupiter_or_venus_bala_vrddha")
        and ctx.get("planet.jupiter_vakra_or_aticara")
    ):
        cancel_factors(
            ["planet_state", "jupiter"],
            kind="targeted",
            title="Jupiter in own or exalted sign",
            detail=f"Jupiter in {jup_sign} lifts Jupiter motion and transit faults",
            source="Samskara Ratnamala p.465; Nirnayasindhu p.228",
            arsha=False,
        )

    # 1c. Vishti (Bhadra) night / first-half & tail cancellation (MC 1.44).
    vmode = opts["vishti_cancellation_mode"]
    if vmode != "off" and karana == "Vishti":
        vspan = vishti_span_at(sky, jd)
        if vspan is not None:
            knum, _ks, ke = vspan
            is_first_half = (knum % 2) == 1
            in_tail = jd >= (ke - THREE_GHATIS_DAYS - 1e-12)
            vishti_targets = ["karana"]
            # karana+tithi (VIVAH-SUP-109) also fails on Amavasya or Rikta (4, 9, 14).
            if not facts.get("ama") and tord not in (4, 9, 14):
                vishti_targets.append("karana+tithi")

            if vmode == "mc_1_44" and is_first_half and is_night:
                cancel_factors(
                    vishti_targets,
                    kind="targeted",
                    title="Vishti first-half at night",
                    detail="Vishti in the first half of a tithi is auspicious at night",
                    source="Muhurta Chintamani 1.44",
                    arsha=False,
                )
            elif vmode == "mc_1_44" and (not is_first_half) and is_day:
                cancel_factors(
                    vishti_targets,
                    kind="targeted",
                    title="Vishti second-half by day",
                    detail="Vishti in the second half of a tithi is auspicious by day",
                    source="Muhurta Chintamani 1.44",
                    arsha=False,
                )
            elif in_tail:
                cancel_factors(
                    vishti_targets,
                    kind="targeted",
                    title="Vishti tail (last 3 ghatis)",
                    detail="The last 3 ghatis (tail) of Vishti are auspicious",
                    source="Muhurta Chintamani 1.44",
                    arsha=False,
                )

    # 1d. Godhuli suspension (BS 102.13; VP 83; MC 6.100-102; NS 29.145).
    gmode = opts["godhuli_mode"]
    if gmode != "off" and is_in_godhuli(sky, jd, vara):
        reg_ok = gmode == "all_regions" or (
            ctx.get("region.name") in EASTERN_REGIONS or float(sky.lon) >= 81.5
        )
        # Pitambara / MC 6.102 guard: Moon not in 1/6/8, Mars not in 1/7/8 from lagna.
        pitambara_ok = True
        if lagna_idx is not None:
            moon_h = house_from(lagna_idx, pl["Moon"]["sign_idx"])
            mars_h = house_from(lagna_idx, pl["Mars"]["sign_idx"])
            if moon_h in (1, 6, 8) or mars_h in (1, 7, 8):
                pitambara_ok = False
        if reg_ok and pitambara_ok:
            g_targets = [
                f
                for f in list(active_fails) + list(active_contested)
                if f in GODHULI_TARGET_FACTORS
                and not _factor_is_mahadosha(
                    f, facts, ctx, out["vetoes"], opts["mahadosha_guard"]
                )
            ]
            cancel_factors(
                g_targets,
                kind="targeted",
                title="Godhuli dusk suspension",
                detail="Godhuli around sunset suspends panchanga and lagna faults",
                source="Brhat Samhita 102.13; Vivahapatala 83; Muhurta Chintamani 6.100-102; Narada Samhita 29.145",
                arsha=(gmode == "eastern_only"),
            )

    # 1e. Siddhi yogas (Garuda Purana 1.59.44-45 — Arsha).
    smode = opts["siddhi_yoga_mode"]
    if smode != "off" and (vara, nak) in SIDDHI_YOGAS:
        if not (
            smode == "exclude_thu_pushya" and (vara, nak) == ("Thursday", "Pushya")
        ):
            s_targets = [
                f
                for f in list(active_fails) + list(active_contested)
                if f in (KUYOGA_FACTORS | {"vara", "tithi", "nakshatra"})
                and not _factor_is_mahadosha(
                    f, facts, ctx, out["vetoes"], opts["mahadosha_guard"]
                )
            ]
            cancel_factors(
                s_targets,
                kind="targeted",
                title="Siddhi yoga",
                detail=f"{vara} with {nak} forms a Siddhi yoga that cancels doshas",
                source="Garuda Purana 1.59.44-45",
                arsha=True,
            )

    # 1f. Kuyoga cancellation after first yama with favourable Moon (MC 1.41-42).
    moon_info = (
        _DeferredPlanet(pl, "Moon")
        if isinstance(pl, _LazyPlanets)
        else pl.get("Moon") or {}
    )
    moon_favourable = (
        not moon_info.get("is_combust")
        and moon_info.get("sign_idx") != DEBILITATION_SIGN["Moon"]
        and not ctx.get("janma.chandrashtama")
        and not ctx.get("janma.moon_gocara_weak")
    )
    if moon_favourable and is_after_first_yama(sky, jd):
        k_targets = [
            f
            for f in list(active_fails) + list(active_contested)
            if f in KUYOGA_FACTORS
        ]
        cancel_factors(
            k_targets,
            kind="targeted",
            title="Kuyoga cancelled after first yama",
            detail="Favourable Moon after the first yama cancels tithi-weekday kuyogas",
            source="Muhurta Chintamani 1.41-42",
            arsha=False,
        )

    # 1g. Lagna aspected by its own lord or strong Jupiter (MC 6.83).
    if lagna_idx is not None and (
        "lagna" in active_fails or "lagna" in active_contested
    ):
        lagna_lord = SIGN_LORD[lagna_idx]
        lord_info = pl.get(lagna_lord) or {}
        lord_ok = (
            not lord_info.get("is_combust")
            and lord_info.get("sign_idx") is not None
            and planet_aspects_sign(lagna_lord, lord_info["sign_idx"], lagna_idx)
        )
        jup_aspects_lagna = is_strong_benefic(
            "Jupiter", jup_info
        ) and planet_aspects_sign("Jupiter", jup_info["sign_idx"], lagna_idx)
        if lord_ok or jup_aspects_lagna:
            who = (
                f"its lord {lagna_lord}"
                if lord_ok and not jup_aspects_lagna
                else (
                    "strong Jupiter"
                    if jup_aspects_lagna and not lord_ok
                    else f"its lord {lagna_lord} and strong Jupiter"
                )
            )
            cancel_factors(
                ["lagna"],
                kind="targeted",
                title="Lagna aspected by lord or Jupiter",
                detail=f"{lagna_name} lagna joined or aspected by {who} cancels lagna defects",
                source="Muhurta Chintamani 6.83",
                arsha=False,
            )

    # 1h. Moon in own, exalted, or friend's sign (NS 29.51-52; NP 1.56.458-459 — Arsha).
    if (
        moon_info.get("sign_idx") is not None
        and not moon_info.get("is_combust")
        and is_own_exalt_or_friend("Moon", moon_info["sign_idx"])
    ):
        cancel_factors(
            ["moon_sign"],
            kind="targeted",
            title="Moon in own, exalted, or friend's sign",
            detail=f"Moon in {moon_info['sign']} cancels Moon-sign defects",
            source="Narada Samhita 29.51-52; Narada Purana 1.56.458-459",
            arsha=True,
        )

    # 1i. Weak Moon in benefic navamsha aspected by Jupiter (MC 4.7; Vivahapatala 41).
    if (
        moon_info.get("nav_idx") in BENEFIC_SIGNS
        and is_strong_benefic("Jupiter", jup_info)
        and moon_info.get("sign_idx") is not None
        and planet_aspects_sign("Jupiter", jup_info["sign_idx"], moon_info["sign_idx"])
    ):
        if "moon_sign" in active_fails or "moon_sign" in active_contested:
            cancel_factors(
                ["moon_sign"],
                kind="targeted",
                title="Moon in benefic navamsha aspected by Jupiter",
                detail="Moon in a benefic navamsha aspected by strong Jupiter cancels weak-Moon faults",
                source="Muhurta Chintamani 4.7; Vivahapatala 41",
                arsha=False,
            )

    # 1j. Weak afflicting planet cancels placement fault (MC 6.88a-c).
    if lagna_idx is not None:
        active_now = set(active_fails) | set(active_contested)
        mars_info = pl["Mars"] if "mars_8th" in active_now else {}
        venus_info = pl["Venus"] if "venus_6th" in active_now else {}
        mars_h = (
            house_from(lagna_idx, mars_info["sign_idx"])
            if "mars_8th" in active_now
            else 0
        )
        venus_h = (
            house_from(lagna_idx, venus_info["sign_idx"])
            if "venus_6th" in active_now
            else 0
        )
        moon_h = (
            house_from(lagna_idx, moon_info["sign_idx"])
            if "moon_6_8_12" in active_now
            else 0
        )
        if mars_h == 8 and (
            mars_info["is_combust"]
            or mars_info["sign_idx"] == DEBILITATION_SIGN["Mars"]
            or is_in_enemy_sign("Mars", mars_info["sign_idx"])
        ):
            cancel_factors(
                ["mars_8th"],
                kind="targeted",
                title="Weak Mars in 8th cancelled",
                detail="Mars in the 8th is combust, debilitated, or in an enemy sign",
                source="Muhurta Chintamani 6.88",
                arsha=False,
            )
        if venus_h == 6 and (
            venus_info["sign_idx"] == DEBILITATION_SIGN["Venus"]
            or is_in_enemy_sign("Venus", venus_info["sign_idx"])
        ):
            cancel_factors(
                ["venus_6th"],
                kind="targeted",
                title="Weak Venus in 6th cancelled",
                detail="Venus in the 6th is debilitated or in an enemy sign",
                source="Muhurta Chintamani 6.88",
                arsha=False,
            )
        if moon_h in (6, 8, 12) and (
            moon_info["sign_idx"] == DEBILITATION_SIGN["Moon"]
            or moon_info["nav_idx"] == DEBILITATION_SIGN["Moon"]
        ):
            cancel_factors(
                ["moon_6_8_12"],
                kind="targeted",
                title="Debilitated Moon in 6th/8th/12th cancelled",
                detail="Moon in the 6th, 8th, or 12th is debilitated in rashi or navamsha",
                source="Muhurta Chintamani 6.88",
                arsha=False,
            )

    # ------------------------------------------------------------------
    # 2. BLANKET CANCELLATIONS (ARSHA TEXTS FIRST, WITH MAHADOSHA GUARD)
    # ------------------------------------------------------------------
    remaining = [
        f for f in list(active_fails) + list(active_contested) if f not in cancelled_set
    ]
    if remaining:
        guard = opts["mahadosha_guard"]
        cancellable = [
            f
            for f in remaining
            if not _factor_is_mahadosha(f, facts, ctx, out["vetoes"], guard)
        ]

        if cancellable:
            # 2a. Abhijit muhurta at midday (not Wednesday) — Arsha.
            if facts.get("abhijit") and vara != "Wednesday":
                cancel_factors(
                    cancellable,
                    kind="blanket",
                    title="Abhijit muhurta",
                    detail="Abhijit muhurta at midday cancels non-mahadosha faults",
                    source="Narada Purana 1.56.512-514; Narada Samhita 29.145-147; Vriddha Vasishtha Samhita 43.154",
                    arsha=True,
                )

            # Recompute still-uncancelled cancellable factors.
            still = [f for f in cancellable if f not in cancelled_set]

            # 2b. Strong benefic (Jupiter, Venus, Mercury) in kendra (Arsha)
            #     or kendra/trikona (option: MC 6.89-91).
            if still and lagna_idx is not None:
                allowed_houses = (
                    KENDRA_TRIKONA_HOUSES
                    if opts["blanket_benefic_houses"] == "kendra_trikona"
                    else KENDRA_HOUSES
                )
                # Prefer Jupiter, then Venus, then Mercury (MC 6.91 grading).
                for pname in ("Jupiter", "Venus", "Mercury"):
                    pinfo = pl.get(pname)
                    if not is_strong_benefic(pname, pinfo):
                        continue
                    h = house_from(lagna_idx, pinfo["sign_idx"])
                    if h in allowed_houses:
                        in_kendra = h in KENDRA_HOUSES
                        house_type = "kendra" if in_kendra else "trikona"
                        ord_h = {
                            1: "1st",
                            4: "4th",
                            5: "5th",
                            7: "7th",
                            9: "9th",
                            10: "10th",
                        }[h]
                        src = (
                            "Narada Purana 1.56.482; Narada Samhita 29.119-122"
                            if in_kendra
                            else "Muhurta Chintamani 6.89-91; Vivahapatala 40"
                        )
                        cancel_factors(
                            still,
                            kind="blanket",
                            title=f"Strong {pname} in {house_type}",
                            detail=f"Strong {pname} in {pinfo['sign']} ({ord_h} house, {house_type}) cancels non-mahadosha faults",
                            source=src,
                            arsha=in_kendra,
                        )
                        break

            # 2c. Vargottama lagna — Arsha.
            still = [f for f in cancellable if f not in cancelled_set]
            if still and lagna_name and nav_name and lagna_name == nav_name:
                cancel_factors(
                    still,
                    kind="blanket",
                    title="Vargottama lagna",
                    detail=f"Vargottama {lagna_name} lagna cancels non-mahadosha faults",
                    source="Narada Samhita 29.120; Muhurta Chintamani 6.85, 6.90",
                    arsha=True,
                )

    # ------------------------------------------------------------------
    # 3. UPDATE VERDICT
    # ------------------------------------------------------------------
    out["cancellations_applied"] = applied
    if not cancelled_set:
        return out

    new_fails = [f for f in active_fails if f not in cancelled_set]
    new_contested = [f for f in active_contested if f not in cancelled_set]
    out["fail_factors"] = new_fails
    out["contested"] = new_contested

    if not new_fails and not new_contested:
        out["vetoes"] = []
        out["status"] = "doable"
        if out.get("grade") is None:
            out["grade"] = "B"
    elif not new_fails and new_contested:
        out["status"] = "contested"
        out["grade"] = None
    else:
        out["status"] = "not_now"
        out["grade"] = None

    return out


__all__ = [
    "DEFAULT_CANCELLATION_OPTIONS",
    "apply_vivah_cancellations",
    "cancellation_cuts",
    "cancellation_options",
    "cancellations_enabled",
    "is_in_godhuli",
    "is_strong_benefic",
    "planet_snapshot",
    "vishti_span_at",
]
