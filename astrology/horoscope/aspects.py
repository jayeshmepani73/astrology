# -*- coding: utf-8 -*-
"""
Centralized Aspect Calculations Module

This module provides the canonical implementations of aspect calculations
used throughout the astrology engine. Includes both Parashara Graha Drishti
and Rashi Drishti.

Based on: BPHS Ch. 26 (Aspects of Planets)
"""

from typing import Dict, List, Tuple
from astrology.core import normalize, get_sign, get_angular_distance
from astrology.constants import ASPECT_RULES as GRAHA_DRISHTI_RULES, KP_ASPECTS as WESTERN_ASPECTS


def get_graha_drishti_houses(planet: str) -> List[int]:
    """Returns the list of houses (1-based) a planet aspects via graha drishti."""
    return GRAHA_DRISHTI_RULES.get(planet, [7])


def get_aspects_to_house(house_num: int, asc_sign_idx: int, planets: Dict[str, float]) -> List[str]:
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
        if count in GRAHA_DRISHTI_RULES[p]:
            aspecting_planets.append(p)
    
    return aspecting_planets


def get_aspects_to_planet(target_planet: str, planets: Dict[str, float]) -> List[str]:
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
        if count in GRAHA_DRISHTI_RULES[p]:
            aspecting.append(p)
    
    return aspecting


def has_mutual_aspect(p1_name: str, p2_name: str, planets: Dict[str, float]) -> bool:
    """
    Checks if P1 aspects P2 AND P2 aspects P1 (mutual aspect).
    Includes standard 7th aspect and special aspects.
    """
    if p1_name not in planets or p2_name not in planets:
        return False
    
    p1_aspects_p2 = p1_name in get_aspects_to_planet(p2_name, planets)
    p2_aspects_p1 = p2_name in get_aspects_to_planet(p1_name, planets)
    
    return p1_aspects_p2 and p2_aspects_p1


def check_aspect_by_planet(aspector: str, planets: Dict[str, float], 
                           target_planet: str, all_planets: Dict[str, float]) -> bool:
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

def get_rashi_aspects(sign_idx: int) -> List[int]:
    """
    Returns the signs aspected by a given sign (Jaimini Rashi Drishti).
    
    Rule:
    - Movable signs (0, 3, 6, 9) aspect Fixed signs except adjacent ones
    - Fixed signs (1, 4, 7, 10) aspect Movable signs except adjacent ones
    - Dual signs (2, 5, 8, 11) aspect other Dual signs except itself
    """
    from astrology.constants import MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS
    
    if sign_idx in MOVABLE_SIGNS:
        return [x for x in FIXED_SIGNS if x not in [(sign_idx + 1) % 12, (sign_idx - 1) % 12]]
    if sign_idx in FIXED_SIGNS:
        return [x for x in MOVABLE_SIGNS if x not in [(sign_idx + 1) % 12, (sign_idx - 1) % 12]]
    return [x for x in DUAL_SIGNS if x != sign_idx]


# =============================================================================
# WESTERN ASPECTS (KP System) - Uses WESTERN_ASPECTS imported from constants.py
# =============================================================================


def get_western_aspect_type(diff: float, max_orb: float = 8.0) -> Tuple[str, float]:
    """
    Returns the aspect name and the orb (deviation) if within max_orb.
    
    Args:
        diff: Angular distance (0-180)
        max_orb: Maximum orb for aspect detection
    
    Returns:
        (aspect_name, orb) or (None, None)
    """
    closest_aspect = None
    min_dev = float('inf')
    
    for name, angle in WESTERN_ASPECTS.items():
        dev = abs(diff - angle)
        if dev < min_dev:
            min_dev = dev
            closest_aspect = name
    
    if min_dev <= max_orb:
        return closest_aspect, round(min_dev, 2)
    
    return None, None


def calculate_western_aspects(planets: Dict[str, float], max_orb: float = 6.0) -> List[dict]:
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
                aspects.append({
                    "Planet": p1,
                    "Type": name,
                    "Target": p2,
                    "Orb": orb
                })
    
    return aspects
