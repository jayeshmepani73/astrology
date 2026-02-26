# -*- coding: utf-8 -*-
"""
Centralized Combustion Detection Module

This module provides the canonical implementations of combustion detection
used throughout the astrology engine. All other modules should import
combustion functions from here.

Based on: Surya-Siddhanta, BPHS (Astangata rules)
"""

from typing import Dict, Tuple, Optional
from astrology.core import normalize, get_angular_distance
from astrology.constants import COMBUSTION_ORBS, COMBUSTION_ORBS_RETRO


def minimal_angular_separation(a: float, b: float) -> float:
    """Calculate shortest arc between two longitudes (0-180 degrees)."""
    d = abs(normalize(a) - normalize(b))
    return min(d, 360.0 - d)


def is_combust(planet: str, planet_lon: float, sun_lon: float, 
               is_retrograde: bool = False) -> Tuple[bool, float, float]:
    """
    Check if a planet is combust.
    
    Args:
        planet: Planet name
        planet_lon: Planet's longitude
        sun_lon: Sun's longitude
        is_retrograde: Whether the planet is retrograde
    
    Returns:
        Tuple of (is_combust, separation, orb_used)
    """
    if planet == "Sun":
        return False, 0.0, 0.0
    
    # Calculate separation
    sep = minimal_angular_separation(planet_lon, sun_lon)
    
    # Select appropriate orb
    if is_retrograde and planet in COMBUSTION_ORBS_RETRO:
        orb = COMBUSTION_ORBS_RETRO[planet]
    else:
        orb = COMBUSTION_ORBS.get(planet)
    
    if orb is None:
        return False, sep, 0.0
    
    # Apply classical rule: outer planets cannot be combust when retrograde
    if planet in ('Mars', 'Jupiter', 'Saturn') and is_retrograde:
        return False, sep, orb
    
    combust = sep <= orb
    return combust, sep, orb


def check_combustion_simple(planet: str, planet_lon: float, sun_lon: float) -> bool:
    """
    Simple combustion check without retrograde consideration.
    
    Args:
        planet: Planet name
        planet_lon: Planet's longitude
        sun_lon: Sun's longitude
    
    Returns:
        True if combust, False otherwise
    """
    result, _, _ = is_combust(planet, planet_lon, sun_lon, is_retrograde=False)
    return result


def get_combustion_orb(planet: str, is_retrograde: bool = False) -> Optional[float]:
    """
    Get the combustion orb for a planet.
    
    Args:
        planet: Planet name
        is_retrograde: Whether to use retrograde orbs
    
    Returns:
        Combustion orb in degrees, or None if not applicable
    """
    if is_retrograde and planet in COMBUSTION_ORBS_RETRO:
        return COMBUSTION_ORBS_RETRO[planet]
    return COMBUSTION_ORBS.get(planet)


def get_all_combust_planets(planets: Dict[str, float], 
                             retrograde_states: Dict[str, bool] = None) -> Dict[str, dict]:
    """
    Check combustion for all planets in a chart.
    
    Args:
        planets: Dict of planet names to longitudes (must include Sun)
        retrograde_states: Optional dict of planet names to retrograde boolean
    
    Returns:
        Dict of planet names to combustion info
    """
    if "Sun" not in planets:
        return {}
    
    sun_lon = planets["Sun"]
    results = {}
    
    for planet, lon in planets.items():
        if planet == "Sun":
            continue
        
        is_retro = retrograde_states.get(planet, False) if retrograde_states else False
        combust, sep, orb = is_combust(planet, lon, sun_lon, is_retro)
        
        results[planet] = {
            "is_combust": combust,
            "separation": round(sep, 3),
            "orb_used": orb,
            "is_retrograde": is_retro
        }
    
    return results
