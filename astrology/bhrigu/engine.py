# -*- coding: utf-8 -*-
"""
Bhṛgu Saṁhitā Engine.

Implements the combinatorial logic of the Bhṛgu system, primarily the generation
of Permutation Keys (Index Keys) used to locate specific charts in the massive
Bhṛgu Saṁhitā databases (or conceptual equivalents).

The Bhṛgu system relies on the specific permutation of planetary positions 
(by House or Sign) rather than just mathematical strength.
"""

from typing import Dict, List, Any
from astrology.core import get_sign
from astrology.yogas.utils import get_house_num_from_lagna
from astrology.constants import ZODIAC_SIGNS

# Standard Bhrigu Planet Order
# Note: Some Bhrigu collections exclude Rahu/Ketu in the primary key, 
# but most comprehensive ones include them. We will generate keys for both.
BHRIGU_PLANETS = [
    "Sun", "Moon", "Mars", "Mercury", "Jupiter", 
    "Venus", "Saturn", "Rahu", "Ketu"
]

def get_bhrigu_permutation_keys(
    planets: Dict[str, float],
    ascendant: float
) -> Dict[str, str]:
    """
    Generates unique permutation keys for the chart.
    
    Returns:
        dict:
            'house_key_full': Key based on House positions of all 9 planets.
            'house_key_7': Key based on House positions of 7 planets (no nodes).
            'sign_key_full': Key based on Sign placements (Nadi style).
            'bhrigu_nandi_key': Key grouping planets by Sign (Conjunctions).
    """
    
    asc_sign = int(get_sign(ascendant))
    
    planet_houses = {}
    planet_signs = {}
    
    # 1. Calculate Positions
    for p in BHRIGU_PLANETS:
        if p not in planets:
            continue
        
        lon = planets[p]
        s_idx = int(get_sign(lon))
        
        # House (1-12)
        h_num = get_house_num_from_lagna(s_idx, asc_sign)
        
        planet_houses[p] = h_num
        planet_signs[p] = ZODIAC_SIGNS[s_idx] # e.g. "Aries"

    # 2. Generate House Keys (The primary Bhrigu Index)
    # Format: "Sun1-Moon4-Mars10..."
    # Sorting ensures uniqueness (canonical form)
    
    def make_h_key(p_list):
        parts = []
        for p in p_list:
            if p in planet_houses:
                parts.append(f"{p}{planet_houses[p]}")
        return "-".join(parts)

    house_key_full = make_h_key(BHRIGU_PLANETS)
    house_key_7 = make_h_key(BHRIGU_PLANETS[:7])
    
    # 3. Generate Sign Keys (Nadi / Transit Reference)
    # Format: "SunLeo-MoonCap..."
    
    def make_s_key(p_list):
        parts = []
        for p in p_list:
            if p in planet_signs:
                parts.append(f"{p}{planet_signs[p][:3]}") # SunLeo
        return "-".join(parts)
        
    sign_key_full = make_s_key(BHRIGU_PLANETS)
    
    # 4. Bhrigu Nadi Key (Grouping by Sign)
    # Useful for finding charts with similar conjunctions.
    # Format: "Ari:Sun,Mer|Tau:Ven|..." (Only populated signs)
    
    sign_groups = {i: [] for i in range(12)}
    for p in BHRIGU_PLANETS:
        if p not in planets: continue
        s_idx = int(get_sign(planets[p]))
        sign_groups[s_idx].append(p)
        
    nandi_parts = []
    for s_idx in range(12):
        if sign_groups[s_idx]:
            p_str = ",".join(sorted(sign_groups[s_idx])) # Sorted planets in sign
            s_name = ZODIAC_SIGNS[s_idx][:3]
            nandi_parts.append(f"{s_name}:{p_str}")
            
    bhrigu_nandi_key = "|".join(nandi_parts)

    return {
        "house_key_full": house_key_full,
        "house_key_7": house_key_7,
        "sign_key_full": sign_key_full,
        "bhrigu_nandi_key": bhrigu_nandi_key,
        "ascendant_sign": ZODIAC_SIGNS[asc_sign]
    }

def calculate_bhrigu_chakra_paddhati(asc_sign_idx: int, current_age_years: float) -> Dict[str, Any]:
    """
    Calculates the active house/sign according to Bhṛgu Chakra Paddhati (BCP).
    BCP Cycle is 12 years.
    Age 0-1 (1st year): 1st House
    Age 1-2 (2nd year): 2nd House
    ...
    Age 11-12 (12th year): 12th House
    Age 12-13 (13th year): 1st House
    
    Formula: (int(Age) % 12) + 1 -> Active House Number
    """
    age_int = int(current_age_years)
    # 0-based cycle index (0 = 1st house)
    cycle_idx = age_int % 12
    
    active_house_num = cycle_idx + 1
    active_sign_idx = (asc_sign_idx + cycle_idx) % 12
    
    return {
        "current_age": round(current_age_years, 2),
        "active_house_number": active_house_num,
        "active_sign_name": ZODIAC_SIGNS[active_sign_idx],
        "active_sign_id": active_sign_idx,
        "cycle_number": (age_int // 12) + 1
    }
