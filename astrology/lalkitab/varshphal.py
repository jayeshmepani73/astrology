
from astrology.tajika.varshphal import calculate_varshpravesh
from astronomy.ephemeris import calculate_planets, calculate_houses
from astrology.lalkitab.engine import get_lalkitab_house_mapping, detect_artificial_planets

def calculate_lk_varshphal(birth_data, target_year):
    """
    Calculates the Lal Kitab Varshphal (Annual Chart) for a specific year.
    Method:
    1. Calculate Exact Solar Return Time (Varsh Pravesh).
    2. Cast Planets for that time.
    3. Use 'Fixed House' system (Lagna is always Aries/House 1 for aspect purpose, 
       but physically we map planets to Houses 1-12 based on simple Chalit or Placidus Cusp logic?
       Actually LK uses Whole Sign or Equal House usually, but anchored to current Ascendant?
       NO. LK Varshphal uses the Solar Return Ascendant?
       Standard LK Practice: The House positions are determined by the Solar Return Chart.
       The SIGNS are irrelevant (or rather, Sign 1 is always House 1).
    """
    # 1. Varsh Pravesh Time
    vp_data = calculate_varshpravesh(birth_data, target_year)
    vp_dt = vp_data["datetime"]
    lat = birth_data["latitude"]
    lon = birth_data["longitude"]
    
    # 2. Cast Planets at Varsh Pravesh
    planets = calculate_planets(vp_dt, lat, lon)
    
    # 3. Houses
    # We must calculate which House each planet is in AT THAT MOMENT.
    # What House System? Placidus is common in modern LK software, but logic is simplified.
    # Let's use Placidus to find strictly "Which House is the planet in?".
    houses_dict = calculate_houses(vp_dt, lat, lon) # Returns dict of 12 cusps? 
    # Wait, 'calculate_houses' returns tuple (cusps, ascmc).
    # We need to map Planets to House Numbers (1-12).
    # We can use our existing 'get_house_for_planet' logic if available, or simple logic.
    
    # Simple House Mapping (Placidus-like)
    from astrology.yogas.utils import get_house_placements
    # Logic: Planet P is in House H if Cusp[H] <= P < Cusp[H+1].
    cusps = houses_dict[0]
    
    planet_houses = {}
    for p, p_lon in planets.items():
        # normalize
        p_lon_norm = p_lon % 360
        
        # Find house
        # Handle wrap around 360 for houses (e.g. 12th house crossing 0)
        found = False
        for i in range(12):
            h_start = cusps[i]
            h_end = cusps[(i+1)%12]
            
            if h_start < h_end:
                 if h_start <= p_lon_norm < h_end:
                     planet_houses[p] = i + 1
                     found = True
                     break
            else:
                 # Wrap case (e.g. 350 to 20)
                 if p_lon_norm >= h_start or p_lon_norm < h_end:
                     planet_houses[p] = i + 1
                     found = True
                     break
        if not found: planet_houses[p] = 1 # Fallback
        
    # 4. Apply Lal Kitab Transforms
    # In LK, Signs are ignored. House 1 is Aries-nature.
    # We construct a "Chart" where we only care about House Numbers.
    # We also discard the actual Signs for interpretation, treating House 1 as Mesh.
    
    # 5. Artificial Planets (Masnui)
    masnui = detect_artificial_planets(planet_houses)
    
    return {
        "year": target_year,
        "pravesh_time": vp_dt,
        "planets_in_houses": planet_houses,
        "masnui_grahas": masnui,
        "meta": "Lal Kitab Varshphal (Fixed Aries Lagna equivalent)"
    }
