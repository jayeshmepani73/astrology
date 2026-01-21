from astrology.core import get_angular_distance as get_angle_diff


# Western Aspects used in KP
# Name, Angle, Orb (Default generic orb, can be refined)
KP_ASPECTS = {
    "Conjunction": 0,
    "Opposition": 180,
    "Trine": 120,
    "Square": 90,
    "Sextile": 60,
    "Semi Sextile": 30,
    "Quincunx": 150,
    "Semi Square": 45,
    "Sesquiquadrate": 135,
    "Quintile": 72,
    "Biquintile": 144
}

# Standard Orbs (approximate, usually +/- 6 degrees for major, less for minor)
# But we will return the actual orb (deviation) so user can filter.
# The user image shows Orbs up to ~6 degrees.

def get_aspect_type(diff: float, max_orb: float = 8.0):
    """
    Returns the aspect name and the orb (deviation) if within max_orb.
    diff must be the shortest distance (0-180).
    """
    closest_aspect = None
    min_dev = float('inf')
    
    for name, angle in KP_ASPECTS.items():
        dev = abs(diff - angle)
        if dev < min_dev:
            min_dev = dev
            closest_aspect = name
            
    if min_dev <= max_orb:
        return closest_aspect, round(min_dev, 2)
    
    return None, None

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
