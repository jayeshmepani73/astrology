import swisseph as swe

def bhava_chalit_cusps(jd, lat, lon):
    """
    Calculate Bhava Chalit cusps using Porphyry system (Sripati approx).
    Method 'P' in Swiss Ephemeris corresponds to Porphyry.
    """
    try:
        # Method 'P' = Porphyry
        cusps, ascmc = swe.houses(jd, lat, lon, b'P')
        return cusps
    except Exception:
        # Fallback to default (Placidus usually, or whatever is default)
        return swe.houses(jd, lat, lon)[0]

def get_house_planet_mapping(planets, cusps):
    """
    Map planets to houses based on Chalit cusps.
    """
    mapping = {}
    
    # Normalize cusps to 0-360 just in case
    # Note: swe.houses returns 1-based tuple (0 index is usually 0 or None, real cusps 1..12)
    # usually swe.houses returns tuple of 13 elements, index 0 is irrelevant.
    
    # We need to handle the 1-based indexing of swe.houses output
    house_starts = list(cusps) # index 1 is house 1
    
    for planet, lon in planets.items():
        # Find which house the planet falls in
        # A planet is in House N if Lon >= Cusp N and Lon < Cusp N+1 (cyclical)
        
        placed_house = -1
        for i in range(1, 13):
            start = house_starts[i]
            end = house_starts[i+1] if i < 12 else house_starts[1]
            
            # Handle wrap around
            if start < end:
                if start <= lon < end:
                    placed_house = i
                    break
            else:
                # Wrap around case (e.g. Pisces to Aries)
                if start <= lon < 360 or 0 <= lon < end:
                    placed_house = i
                    break
        
        mapping[planet] = placed_house
        
    return mapping
