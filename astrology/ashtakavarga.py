import math

# Use standard normalization from existing module logic or define local if simple
def normalize(lon):
    return lon % 360

def get_sign(lon):
    return int(lon / 30) % 12

def get_house_from_source(target_sign, source_sign):
    """
    Returns 1-based house number of target_sign relative to source_sign.
    Example: Target Aries (0) from Source Aries (0) is House 1.
    Target Taurus (1) from Source Aries (0) is House 2.
    """
    return ((target_sign - source_sign) % 12) + 1

# -----------------------------------------------------------------------------
# ASHTAKAVARGA BINDU TABLES (BPHS Basis)
# Signs (Houses) from the Reference Planet where a dot (Bindu/Point) is contributed.
# -----------------------------------------------------------------------------

# Format: "SourcePlanet": [List of Houses from SourcePlanet]
from astrology.ashtakavarga_constants import BAV_POINTS

# -----------------------------------------------------------------------------
# CORE FUNCTIONS
# -----------------------------------------------------------------------------

def calculate_bav(planet_name, planets, asc_lon):
    """
    Calculates the Bhinnashtakavarga (BAV) for a single planet.
    
    Args:
        planet_name (str): The planet for whom BAV is calculated (e.g., "Sun").
        planets (dict): Dictionary of planet longitudes {name: lon}.
        asc_lon (float): Ascendant longitude.
        
    Returns:
        listMap: A dictionary {sign_index (0-11): points (int)}.
                 (Points will likely compute to 0-8 max per sign).
    """
    if planet_name not in BAV_POINTS:
        return {}
        
    # Initialize 12 signs with 0 points
    bav_sign_counts = {i: 0 for i in range(12)}
    
    contributions = BAV_POINTS[planet_name]
    
    # Iterate through each source planet (Sun, Moon, ..., Saturn, Ascendant)
    # The Ascendant is treated as a source here.
    
    sources = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Ascendant"]
    
    for source in sources:
        if source == "Ascendant":
            source_lon = asc_lon
        else:
            source_lon = planets.get(source)
            
        if source_lon is None:
            continue
            
        source_sign = get_sign(source_lon)
        benefic_places = contributions.get(source, [])
        
        # Add a point to each sign corresponding to the benefic house from source
        for house_num in benefic_places:
            # House 1 is source_sign itself.
            # House N is (source_sign + N - 1) % 12
            target_sign = (source_sign + house_num - 1) % 12
            bav_sign_counts[target_sign] += 1
            
    return bav_sign_counts

def calculate_sav(planets, asc_lon):
    """
    Calculates the Sarvashtakavarga (SAV) - The sum of all BAVs.
    
    Returns:
        dict: {sign_index: total_points}
        dict: {planet_name: bav_dict} (All BAVs details)
    """
    sav_counts = {i: 0 for i in range(12)}
    all_bavs = {}
    
    # Standard 7 planets for Ashtakavarga
    bav_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    
    for p in bav_planets:
        bav = calculate_bav(p, planets, asc_lon)
        all_bavs[p] = bav
        
        for sign_idx, points in bav.items():
            sav_counts[sign_idx] += points
            
    return sav_counts, all_bavs

def get_kakshya_lord(sign_deg):
    """
    Returns the Kakshya lord for a given degree in a sign.
    Each sign (30 deg) is divided into 8 Kakshyas (3 deg 45 min each).
    Order: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, Ascendant.
    (Note: Ascendant is strictly not a planet but a point, treated as lord here)
    """
    kakshya_span = 3.75 # 3 deg 45 min
    idx = int(sign_deg / kakshya_span)
    if idx > 7: idx = 7 # Cap at 8th
    
    # Standard order of Kakshya Lords (Slowest to Fastest)
    lords = ["Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon", "Ascendant"]
    return lords[idx]


def calculate_prasthara_table(planet_name, planets, asc_lon):
    """
    Generate full Prastharashtakavarga (8x12 grid) for a planet.
    Shows which source contributes a dot in which sign.
    
    Returns:
        dict: {source_planet: {sign_index (0-11): 0 or 1}}
    """
    if planet_name not in BAV_POINTS:
        return {}
    
    sources = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Ascendant"]
    contributions = BAV_POINTS[planet_name]
    
    table = {}
    
    for source in sources:
        row = {i: 0 for i in range(12)}
        
        if source == "Ascendant":
            source_lon = asc_lon
        else:
            source_lon = planets.get(source)
        
        if source_lon is None:
            table[source] = row
            continue
            
        source_sign = get_sign(source_lon)
        benefic_places = contributions.get(source, [])
        
        for house_num in benefic_places:
            target_sign = (source_sign + house_num - 1) % 12
            row[target_sign] = 1
            
        table[source] = row
        
    # Add Total row
    total_row = {i: 0 for i in range(12)}
    for source in sources:
        for sign_idx in range(12):
            total_row[sign_idx] += table[source][sign_idx]
    table["Total"] = total_row
    
    return table
