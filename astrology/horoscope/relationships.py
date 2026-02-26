# -*- coding: utf-8 -*-
"""
Centralized Planetary Relationships Module

This module provides the canonical implementations of planetary relationship
functions used throughout the astrology engine. All other modules should
import relationship functions from here.

Based on: BPHS, Saravali, and Parashara traditions.
"""

from typing import Dict, List

from astrology.constants import PARASHARA_RELATIONSHIPS, SIGN_LORDS
from astrology.core import normalize


def sign_index(lon: float) -> int:
    """Get sign index (0-11) from longitude."""
    return int(normalize(lon) // 30.0)


def permanent_relation(p1: str, p2: str) -> str:
    """
    Returns the permanent (Naisargika) relationship between two planets.
    
    Returns: 'friend', 'neutral', or 'enemy'
    """
    rel = PARASHARA_RELATIONSHIPS.get(p1, {})
    if p2 in rel.get("friends", []):
        return "friend"
    if p2 in rel.get("neutrals", []):
        return "neutral"
    if p2 in rel.get("enemies", []):
        return "enemy"
    return "neutral"


def temporary_relation(p1: str, p2: str, planets_lon: Dict[str, float]) -> str:
    """
    Returns the temporary (Tatkalika) relationship between two planets based
    on their current positions.
    
    Rule: Planets in houses 2, 3, 4, 10, 11, 12 from each other are friends.
          Others are enemies.
    
    Returns: 'friend' or 'enemy'
    """
    if p1 not in planets_lon or p2 not in planets_lon:
        return "enemy"
    s1 = sign_index(planets_lon[p1])
    s2 = sign_index(planets_lon[p2])
    dist = (s2 - s1) % 12
    return "friend" if dist in {1, 2, 3, 9, 10, 11} else "enemy"


def compound_relation(p1: str, p2: str, planets_lon: Dict[str, float]) -> str:
    """
    Returns the compound (Panchadha) relationship - combining permanent and
    temporary relationships.
    
    Returns: 'GreatFriend', 'Friend', 'Neutral', 'Enemy', or 'GreatEnemy'
    """
    perm = permanent_relation(p1, p2)
    temp = temporary_relation(p1, p2, planets_lon)

    if perm == "friend" and temp == "friend":
        return "GreatFriend"
    if perm == "enemy" and temp == "enemy":
        return "GreatEnemy"
    if perm == "friend" and temp == "enemy":
        return "Neutral"
    if perm == "neutral" and temp == "friend":
        return "Friend"
    if perm == "neutral" and temp == "enemy":
        return "Enemy"
    if perm == "enemy" and temp == "friend":
        return "Neutral"
    return "Neutral"


def own_signs_of(planet: str) -> List[int]:
    """Returns list of sign indices (0-11) owned by the planet."""
    return [i for i in range(12) if SIGN_LORDS[i] == planet]


def get_planetary_relationship(planet: str, target_planet: str, system: str = "parashara") -> str:
    """
    Get how PLANET views TARGET_PLANET (permanent relationship).
    
    Returns: 'friend', 'neutral', 'enemy', or None
    
    Example: get_planetary_relationship("Moon", "Saturn") -> "neutral"
             get_planetary_relationship("Saturn", "Moon") -> "enemy"
    """
    return permanent_relation(planet, target_planet)
