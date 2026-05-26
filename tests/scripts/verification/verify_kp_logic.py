
import sys
import os
from astronomy import jme_compat as jme

# Patch Path for Config FIRST
sys.path.append(os.path.abspath("tests/scripts/debug"))
# Add project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    import config as user_config
    print(f"DEBUG: Loaded config from {user_config.__file__}")
except ImportError:
    print("CRITICAL: User config not found found in tests/scripts/debug")
    sys.exit(1)

from astronomy.time_utils import to_jd_utc
from astronomy.ephemeris import get_planets, get_ayanamsa
from astrology.bhava_chalit import get_placidus_cusps, get_house_planet_mapping
from astrology.kp import calculate_all_kp_significators

def verify_kp():
    print("--- Verifying KP Logic ---")
    
    # Test Data: User Config
    birth_data = user_config.BIRTH
    print(f"Planets for: {user_config.NAME}")

    jd, _ = to_jd_utc(birth_data)
    print(f"Julian Day: {jd}")
    
    # Set KP Ayanamsa
    jme.set_sid_mode(jme.SIDM_LAHIRI)
    
    # 1. Calc Placidus Cusps
    lat = birth_data['latitude']
    lon = birth_data['longitude']
    cusps, ascmc = get_placidus_cusps(jd, lat, lon)
    print("\nPlacidus Cusps:")
    for i, c in enumerate(cusps):
        print(f"House {i+1}: {c:.4f}")
        
    # 2. Calc Planets
    # get_planets takes 'birth_data' and returns {Name: Lon} directly
    planets_lon = get_planets(birth_data)
    
    print("\nPlanets:")
    for p, l in planets_lon.items():
        print(f"{p}: {l:.4f}")
        
    # 3. House Mapping
    house_map = get_house_planet_mapping(planets_lon, (cusps, cusps)) # Passing cusps as midpoints too for mapping logic specific to this func
    # Note: get_house_planet_mapping expects (sandhis, midpoints).
    # For Placidus/KP, Cusps = Sandhis (Start). 
    # Midpoints are not strictly used for placement unless Bhava Bala.
    # We pass (cusps, cusps) just to satisfy tuple unpacking, as mapping only needs sandhis (start).
    
    print("\nHouse Mapping:")
    for p, h in house_map.items():
        print(f"{p}: {h}")
        
    # 4. KP Significators
    sigs = calculate_all_kp_significators(planets_lon, cusps, house_map)
    
    print("\nKP Significators (4-Step):")
    for h in range(1, 13):
        res = sigs[h]
        print(f"House {h}: Type A={res['A']}, B={res['B']}, C={res['C']}, D={res['D']}")
        
if __name__ == "__main__":
    verify_kp()
