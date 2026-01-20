
# Sudarshana Chakra Engine
# View the chart from 3 reference points: Lagna, Moon, Sun.

def get_sudarshana_chakra(asc_lon, planet_positions):
    """
    Returns the planetary positions for the three rings of Sudarshana Chakra.
    Ring 1: Lagna (Standard Chart)
    Ring 2: Chandra Lagna (Moon Chart)
    Ring 3: Surya Lagna (Sun Chart)
    
    Args:
        asc_lon (float): Ascendant Longitude.
        planet_positions (dict): {PlanetName: Longitude}
        
    Returns:
        dict: {
            "Lagna_Chart": {HouseNum: [Planets]},
            "Moon_Chart": {HouseNum: [Planets]},
            "Sun_Chart": {HouseNum: [Planets]}
        }
    """
    from astrology.yogas.utils import get_house_num_from_lagna, get_sign
    
    # 1. Ring 1: Lagna
    # asc_lon is degrees. get_sign converts to 0-11 index.
    asc_sign = get_sign(asc_lon)
    lagna_houses = {}
    for i in range(1, 13): lagna_houses[i] = []
    
    for p, lon in planet_positions.items():
        p_sign = get_sign(lon)
        h = get_house_num_from_lagna(p_sign, asc_sign)
        lagna_houses[h].append(p)
        
    # 2. Ring 2: Moon
    moon_lon = planet_positions.get("Moon", 0.0)
    moon_sign = get_sign(moon_lon)
    moon_houses = {}
    for i in range(1, 13): moon_houses[i] = []
    
    for p, lon in planet_positions.items():
        p_sign = get_sign(lon)
        h = get_house_num_from_lagna(p_sign, moon_sign)
        moon_houses[h].append(p)
        
    # 3. Ring 3: Sun
    sun_lon = planet_positions.get("Sun", 0.0)
    sun_sign = get_sign(sun_lon)
    sun_houses = {}
    for i in range(1, 13): sun_houses[i] = []
    
    for p, lon in planet_positions.items():
        p_sign = get_sign(lon)
        h = get_house_num_from_lagna(p_sign, sun_sign)
        sun_houses[h].append(p)
        
    return {
        "Lagna_Chart": lagna_houses,
        "Moon_Chart": moon_houses,
        "Sun_Chart": sun_houses
    }

def analyze_sudarshana(house_num, sudarshana_data):
    """
    Analyze the convergence of a specific house across all 3 rings.
    E.g. House 10 for Career.
    """
    # Simply retrieves contents of House X from all 3 charts
    return {
        "Lagna_View": sudarshana_data["Lagna_Chart"].get(house_num, []),
        "Moon_View": sudarshana_data["Moon_Chart"].get(house_num, []),
        "Sun_View": sudarshana_data["Sun_Chart"].get(house_num, [])
    }
