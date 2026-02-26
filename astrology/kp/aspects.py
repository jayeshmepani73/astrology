from astrology.core import get_angular_distance as get_angle_diff
from astrology.constants import KP_ASPECTS

# Import centralized aspect calculation
from astrology.horoscope.aspects import get_western_aspect_type, WESTERN_ASPECTS

# Re-export for backward compatibility
def get_aspect_type(diff: float, max_orb: float = 8.0):
    """
    Returns the aspect name and the orb (deviation) if within max_orb.
    Wrapper around centralized get_western_aspect_type for KP compatibility.
    """
    return get_western_aspect_type(diff, max_orb)

def calculate_planetary_aspects(planets: dict, max_orb: float = 6.0) -> list:
    """
    Calculates aspects between planets.
    Returns list of dicts: {"Planet": p1, "Type": type, "Planet_B": p2, "Orb": orb}
    Excludes duplicates (A-B vs B-A) by sorting keys? 
    Image shows 'Sun' -> 'Trine Moon'. 'Moon' -> 'Trine Sun' usually shown too?
    Image 1 (Planetary Aspects) shows: 
    Sun -> Trine Moon
    Moon -> Trine Sun (Wait, list is sorted by Planet A).
    So we should calculate all permutations to allow grouping by Subject Planet.
    """
    aspects = []
    planet_names = sorted(planets.keys())
    
    for p1 in planet_names:
        lon1 = planets[p1]
        for p2 in planet_names:
            if p1 == p2: continue
            lon2 = planets[p2]
            
            diff = get_angle_diff(lon1, lon2) # 0-180
            
            # Check aspect
            name, orb = get_aspect_type(diff, max_orb)
            if name:
                aspects.append({
                    "Planet": p1,
                    "Type": name,
                    "Target": p2,
                    "Orb": orb
                })
    return aspects

def calculate_house_aspects(cusps: list, planets: dict, max_orb: float = 6.0) -> list:
    """
    Calculates aspects from Planets to House Cusps.
    Image Title: "House Aspects ... aspects on KP Cusp from bodies"
    Columns: "At House" (which cusp), "Type", "Of Planet" (body), "Orb".
    Wait. Image Col headers: "At House", "Type", "At Planet", "Orb".
    Rows Example: 
    "Sun" (At Planet?) | "Sextile" | "Tenth (10)" | "1.30".
    Actually the first column is "At House" ? No.
    Image 2 Col headers: "At Planet" (leftmost seems to be planet name? No, 'Sun', 'Sun', 'Moon'...), "Type", "At House", "Orb".
    Actually, let's look closer at Image 1.
    Headers (Blue bar): "At Planet" (No, it says "At House" first? No. "At House" is 3rd col?).
    Let's re-read Image 2.
    Header: "At Planet" | "Type" | "At House" | "Orb".
    Row 1: Sun | Sextile | Tenth (10) | 1.83.
    This implies Planet Sun aspects House 10.
    
    So we iterate Planets, check aspect to Cusps.
    """
    aspects = []
    p_names = sorted(planets.keys())
    
    # Pre-convert cusps dict if needed, or use list 0..11
    # Report Cusp as "House X"
    
    for p in p_names:
        lon_p = planets[p]
        for i, lon_c in enumerate(cusps):
            h_num = i + 1
            diff = get_angle_diff(lon_p, lon_c)
            name, orb = get_aspect_type(diff, max_orb)
            if name:
                aspects.append({
                    "Planet": p,
                    "Type": name,
                    "House": h_num,
                    "Orb": orb
                })
    return aspects
