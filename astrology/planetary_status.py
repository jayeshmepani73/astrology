"""
Canonical planetary status helpers for chart export and UI consumers.
"""

from __future__ import annotations

from astrology.constants import DEBILITATION_SIGNS, EXALTATION_SIGNS, ZODIAC_SIGNS
from astrology.horoscope.relationships import own_signs_of
from astrology.strengths.combustion import is_combust as compute_combustion
from astrology.utils import (
    get_moolatrikona_status,
    get_node_sign_quality_bphs,
    get_planet_dignity,
    get_sign,
    get_sign_relationship_for_planet,
)
from astrology.utils import (
    is_vargottama as check_vargottama,
)

STANDARD_PLANETS = {
    "Sun",
    "Moon",
    "Mars",
    "Mercury",
    "Jupiter",
    "Venus",
    "Saturn",
    "Rahu",
    "Ketu",
}

NODES = {"Rahu", "Ketu"}


def build_chart_planetary_states(
    chart_planets: dict[str, float],
    natal_states: dict[str, dict] | None = None,
) -> dict[str, dict]:
    """
    Build chart-relative planetary states.

    Retrograde/stationary/speed come from natal motion, while combustion is
    recomputed from the chart's own Sun longitude.
    """
    sun_lon = chart_planets.get("Sun")
    states: dict[str, dict] = {}

    for planet, lon in chart_planets.items():
        natal_state = natal_states.get(planet, {}) if natal_states else {}
        is_retrograde = bool(natal_state.get("is_retrograde", False))

        if sun_lon is None or planet in {"Sun", "Rahu", "Ketu"}:
            is_combust = False
            separation_from_sun = 0.0 if planet == "Sun" else None
            combustion_orb = None
        else:
            is_combust, separation_from_sun, combustion_orb = compute_combustion(
                planet,
                lon,
                sun_lon,
                is_retrograde=is_retrograde,
            )

        states[planet] = {
            **natal_state,
            "lon": lon,
            "is_retrograde": is_retrograde,
            "is_combust": is_combust,
            "separation_from_sun": separation_from_sun,
            "orb_used": combustion_orb,
        }

    return states


def get_sign_dignity(planet: str, lon: float) -> str | None:
    """Classify dignity from actual sign placement without retrograde override."""
    if planet not in STANDARD_PLANETS:
        return None

    sign_idx = get_sign(lon)

    if planet in NODES:
        return get_node_sign_quality_bphs(planet, sign_idx)

    exalt_sign = EXALTATION_SIGNS.get(planet)
    if exalt_sign is not None and sign_idx == exalt_sign:
        return "Exalted"

    debilitation_sign = DEBILITATION_SIGNS.get(planet)
    if debilitation_sign is not None and sign_idx == debilitation_sign:
        return "Debilitated"

    if get_moolatrikona_status(planet, lon):
        return "Moolatrikona"

    if sign_idx in own_signs_of(planet):
        return "Own"

    relation = get_sign_relationship_for_planet(planet, sign_idx)
    if relation == "friend":
        return "Friend"
    if relation == "enemy":
        return "Enemy"
    return "Neutral"


def get_planet_status(
    planet: str,
    lon: float,
    planetary_states: dict[str, dict] | None = None,
    d1_planets: dict[str, float] | None = None,
    d9_planets: dict[str, float] | None = None,
) -> dict[str, object]:
    """Build a normalized status payload for one planet-like body."""
    sign_idx = get_sign(lon)
    state = planetary_states.get(planet, {}) if planetary_states else {}

    is_retrograde = bool(state.get("is_retrograde", False))
    is_combust = bool(state.get("is_combust", False))

    if planet not in STANDARD_PLANETS:
        return {
            "dignity": None,
            "strength_dignity": None,
            "sign_relationship": None,
            "is_exalted": False,
            "is_debilitated": False,
            "is_moolatrikona": False,
            "is_own_sign": False,
            "is_vargottama": False,
            "is_retrograde": is_retrograde,
            "is_combust": is_combust,
        }

    dignity = get_sign_dignity(planet, lon)
    if planet in NODES:
        # Nodes are intrinsically retrograde; do not let the generic retrograde
        # exaltation override flatten their dignity to "Exalted" in every chart.
        strength_dignity = dignity
    elif is_retrograde and planet in {"Mars", "Mercury", "Jupiter", "Venus", "Saturn"}:
        strength_dignity = "Exalted"
    else:
        strength_dignity = dignity
    sign_relationship = (
        None if planet in NODES else get_sign_relationship_for_planet(planet, sign_idx)
    )

    if planet in NODES:
        is_exalted = dignity == "Exalted"
        is_debilitated = dignity == "Debilitated"
        is_moolatrikona = dignity == "Moolatrikona"
        is_own_sign = dignity is not None and dignity.startswith("Own")
    else:
        is_exalted = EXALTATION_SIGNS.get(planet) == sign_idx
        is_debilitated = DEBILITATION_SIGNS.get(planet) == sign_idx
        is_moolatrikona = get_moolatrikona_status(planet, lon)
        is_own_sign = sign_idx in own_signs_of(planet)

    is_vargottama = (
        bool(d1_planets)
        and bool(d9_planets)
        and planet in d1_planets
        and planet in d9_planets
        and check_vargottama(planet, d1_planets, d9_planets)
    )

    return {
        "dignity": dignity,
        "strength_dignity": strength_dignity,
        "sign_relationship": sign_relationship,
        "is_exalted": is_exalted,
        "is_debilitated": is_debilitated,
        "is_moolatrikona": is_moolatrikona,
        "is_own_sign": is_own_sign,
        "is_vargottama": is_vargottama,
        "is_retrograde": is_retrograde,
        "is_combust": is_combust,
        "separation_from_sun": state.get("separation_from_sun"),
        "combustion_orb": state.get("orb_used"),
    }
