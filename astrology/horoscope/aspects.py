"""
Centralized Aspect Calculations Module

This module provides the canonical implementations of aspect calculations
used throughout the astrology engine. Includes both Parashara Graha Drishti
and Rashi Drishti.

Based on: BPHS Ch. 26 (Aspects of Planets)
"""

from astrology.constants import (
    ASPECT_RULES as GRAHA_DRISHTI_RULES,
)
from astrology.constants import (
    KP_ASPECTS as WESTERN_ASPECTS,
)
from astrology.core import get_angular_distance, get_sign

# Node graha drishti (open_questions/q19.md). Default "none": Varahamihira /
# Bhattotpala - Rahu is not a graha, so no aspect is stated (BJ 2.13 lists the
# seven only); the Rahu-aspect verse is absent from the sanskritdocuments BPHS.
# Options: "7_only"; "5_7_9" (popular; Phalit Sutra "attrib. Parashara",
# unverified); "jyotistattva_full" (Jyotistattva via Vachaspatyam /
# Shabdakalpadruma: full on 5, 7, 9, 12). Rashi drishti always includes nodes.
NODE_GRAHA_DRISHTI = "none"
KETU_FOLLOWS_RAHU = True
_NODE_MODES = {
    "none": [],
    "7_only": [7],
    "5_7_9": [5, 7, 9],
    "jyotistattva_full": [5, 7, 9, 12],
}
_NODES = ("Rahu", "Ketu")


def _node_houses(planet, node_mode=None, ketu_aspects=None):
    mode = NODE_GRAHA_DRISHTI if node_mode is None else node_mode
    if mode not in _NODE_MODES:
        raise ValueError(f"node_mode {mode!r}")
    kf = KETU_FOLLOWS_RAHU if ketu_aspects is None else ketu_aspects
    if planet == "Ketu" and not kf:
        return []
    return list(_NODE_MODES[mode])


def get_graha_drishti_houses(
    planet: str, node_mode=None, ketu_aspects=None
) -> list[int]:
    """Returns the list of houses (1-based) a planet aspects via graha drishti.
    Nodes: governed by node_mode / NODE_GRAHA_DRISHTI (default none, q19)."""
    if planet in _NODES:
        return _node_houses(planet, node_mode, ketu_aspects)
    return GRAHA_DRISHTI_RULES.get(planet, [7])


def get_aspects_to_house(
    house_num: int, asc_sign_idx: int, planets: dict[str, float], node_mode=None
) -> list[str]:
    """
    Returns list of planets aspecting a given house via Parashara Graha Drishti.

    Args:
        house_num: House number (1-12)
        asc_sign_idx: Ascendant sign index (0-11)
        planets: Dict of planet names to longitudes

    Returns:
        List of planet names that aspect the house
    """
    target_sign = (asc_sign_idx + house_num - 1) % 12
    aspecting_planets = []

    for p, lon in planets.items():
        if p not in GRAHA_DRISHTI_RULES:
            continue
        p_sign = get_sign(lon)
        count = ((target_sign - p_sign) % 12) + 1
        if count in get_graha_drishti_houses(p, node_mode):
            aspecting_planets.append(p)

    return aspecting_planets


def get_aspects_to_planet(
    target_planet: str, planets: dict[str, float], node_mode=None
) -> list[str]:
    """
    Returns list of planets aspecting the target planet via Parashara Graha Drishti.

    Args:
        target_planet: Name of the target planet
        planets: Dict of planet names to longitudes

    Returns:
        List of planet names that aspect the target
    """
    if target_planet not in planets:
        return []

    target_sign = get_sign(planets[target_planet])
    aspecting = []

    for p, lon in planets.items():
        if p == target_planet:
            continue
        if p not in GRAHA_DRISHTI_RULES:
            continue
        p_sign = get_sign(lon)
        count = ((target_sign - p_sign) % 12) + 1
        if count in get_graha_drishti_houses(p, node_mode):
            aspecting.append(p)

    return aspecting


def has_mutual_aspect(p1_name: str, p2_name: str, planets: dict[str, float]) -> bool:
    """
    Checks if P1 aspects P2 AND P2 aspects P1 (mutual aspect).
    Includes standard 7th aspect and special aspects.
    """
    if p1_name not in planets or p2_name not in planets:
        return False

    p1_aspects_p2 = p1_name in get_aspects_to_planet(p2_name, planets)
    p2_aspects_p1 = p2_name in get_aspects_to_planet(p1_name, planets)

    return p1_aspects_p2 and p2_aspects_p1


def check_aspect_by_planet(
    aspector: str,
    planets: dict[str, float],
    target_planet: str,
    all_planets: dict[str, float],
) -> bool:
    """
    Checks if aspector planet aspects the target planet.

    Args:
        aspector: Name of the aspecting planet
        planets: Dict containing aspector's position
        target_planet: Name of the target planet
        all_planets: Dict containing target's position

    Returns:
        True if aspector aspects target
    """
    if aspector not in planets or target_planet not in all_planets:
        return False
    if aspector == target_planet:
        return False

    aspecting_list = get_aspects_to_planet(target_planet, {**planets, **all_planets})
    return aspector in aspecting_list


# =============================================================================
# RASHI DRISHTI (Sign-based Aspects - Jaimini)
# =============================================================================


def get_rashi_aspects(sign_idx: int) -> list[int]:
    """
    Returns the signs aspected by a given sign (Jaimini Rashi Drishti).

    Rule:
    - Movable signs (0, 3, 6, 9) aspect Fixed signs except adjacent ones
    - Fixed signs (1, 4, 7, 10) aspect Movable signs except adjacent ones
    - Dual signs (2, 5, 8, 11) aspect other Dual signs except itself
    """
    from astrology.constants import DUAL_SIGNS, FIXED_SIGNS, MOVABLE_SIGNS

    if sign_idx in MOVABLE_SIGNS:
        return [
            x
            for x in FIXED_SIGNS
            if x not in [(sign_idx + 1) % 12, (sign_idx - 1) % 12]
        ]
    if sign_idx in FIXED_SIGNS:
        return [
            x
            for x in MOVABLE_SIGNS
            if x not in [(sign_idx + 1) % 12, (sign_idx - 1) % 12]
        ]
    return [x for x in DUAL_SIGNS if x != sign_idx]


# =============================================================================
# WESTERN ASPECTS (KP System) - Uses WESTERN_ASPECTS imported from constants.py
# =============================================================================


def get_western_aspect_type(diff: float, max_orb: float = 8.0) -> tuple[str, float]:
    """
    Returns the aspect name and the orb (deviation) if within max_orb.

    Args:
        diff: Angular distance (0-180)
        max_orb: Maximum orb for aspect detection

    Returns:
        (aspect_name, orb) or (None, None)
    """
    closest_aspect = None
    min_dev = float("inf")

    for name, angle in WESTERN_ASPECTS.items():
        dev = abs(diff - angle)
        if dev < min_dev:
            min_dev = dev
            closest_aspect = name

    if min_dev <= max_orb:
        return closest_aspect, min_dev

    return None, None


def calculate_western_aspects(
    planets: dict[str, float], max_orb: float = 6.0
) -> list[dict]:
    """
    Calculates Western-style aspects between planets.

    Returns:
        List of dicts: {"Planet": p1, "Type": type, "Target": p2, "Orb": orb}
    """
    aspects = []
    planet_names = sorted(planets.keys())

    for p1 in planet_names:
        lon1 = planets[p1]
        for p2 in planet_names:
            if p1 == p2:
                continue
            lon2 = planets[p2]

            diff = get_angular_distance(lon1, lon2)
            name, orb = get_western_aspect_type(diff, max_orb)

            if name:
                aspects.append({"Planet": p1, "Type": name, "Target": p2, "Orb": orb})

    return aspects
