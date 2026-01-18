import sys
import os
import datetime
import pytz

# Add path for astronomy module
sys.path.append(os.getcwd())

try:
    from astronomy.ephemeris import calculate_planets, get_julian_date
except ImportError:
    print("Could not import astronomy.ephemeris.")
    sys.exit(1)

# COPIED CONSTANTS
SIGN_LORDS = {
    0: "Mars",      # Aries
    1: "Venus",     # Taurus
    2: "Mercury",   # Gemini
    3: "Moon",      # Cancer
    4: "Sun",       # Leo
    5: "Mercury",   # Virgo
    6: "Venus",     # Libra
    7: "Mars",      # Scorpio (Ketu co-lord)
    8: "Jupiter",   # Sagittarius
    9: "Saturn",    # Capricorn
    10: "Saturn",   # Aquarius (Rahu co-lord)
    11: "Jupiter"   # Pisces
}

DUAL_LORDS = {
    7: ["Mars", "Ketu"],     # Scorpio
    10: ["Saturn", "Rahu"]   # Aquarius (Index 10)
}

# COPIED LOGIC
def get_degree_in_sign(lon):
    return lon % 30

def get_planet_strength_score(planet_name, planets, signs_occupants):
    if planet_name not in planets: return 0
    lon = planets[planet_name]
    sign = int(lon / 30)
    count = len(signs_occupants.get(sign, []))
    deg = get_degree_in_sign(lon)
    return (count * 100) + deg

def get_stronger_lord_sign(sign_idx, planets, signs_occupants):
    if sign_idx not in DUAL_LORDS:
        lord = SIGN_LORDS[sign_idx]
        return planets.get(lord), lord
        
    l1, l2 = DUAL_LORDS[sign_idx]
    s1 = get_planet_strength_score(l1, planets, signs_occupants)
    s2 = get_planet_strength_score(l2, planets, signs_occupants)
    
    stronger = l1 if s1 >= s2 else l2
    return planets.get(stronger), stronger

def calculate_chara_years_debug(sign_idx, planets, signs_occupants):
    lord_lon, lord_name = get_stronger_lord_sign(sign_idx, planets, signs_occupants)
    if lord_lon is None: return 1
    
    lord_sign = int(lord_lon / 30)
    
    # Direction
    is_odd = ((sign_idx + 1) % 2) != 0
    is_scorpio = (sign_idx == 7)
    is_aquarius = (sign_idx == 10)
    
    if is_scorpio:
        is_forward = True
    elif is_aquarius:
        is_forward = False
    else:
        is_forward = is_odd
    
    count = 0
    if is_forward:
        if lord_sign >= sign_idx:
            count = (lord_sign - sign_idx) + 1
        else:
            count = (12 - sign_idx + lord_sign) + 1
    else:
        if lord_sign <= sign_idx:
            count = (sign_idx - lord_sign) + 1
        else:
            count = (sign_idx + 12 - lord_sign) + 1
            
    years = count - 1
    if years == 0: years = 12
    
    print(f"Sign: {sign_idx}, Lord: {lord_name} in Sign {lord_sign}. Direction: {'Fwd' if is_forward else 'Bwd'}. Count: {count}. Years: {years}")
    return years

# Main Execution
# 2002-09-16 23:37:00 IST
dt = datetime.datetime(2002, 9, 16, 23, 37, 0, tzinfo=pytz.FixedOffset(330))
jd = get_julian_date(dt)
planets = calculate_planets(jd, lat=23.25, lon=69.666667)

print("\nPlanets:", planets)

occupants = {}
for p, lon in planets.items():
    if p == "Ascendant": continue
    s = int(lon / 30)
    if s not in occupants: occupants[s] = []
    occupants[s].append(p)

print("Occupants:", occupants)

print("\n--- DEBUGGING TAURUS (1) ---")
# Expectation: 5 Years
calculate_chara_years_debug(1, planets, occupants)

print("\n--- DEBUGGING ARIES (0) ---")
# Expectation: 4 Years
calculate_chara_years_debug(0, planets, occupants)

print("\n--- DEBUGGING PISCES (11) ---")
# Expectation: 8 Years
calculate_chara_years_debug(11, planets, occupants)

print("\n--- DEBUGGING AQUARIUS (10) ---")
# Expectation: 9 Years
calculate_chara_years_debug(10, planets, occupants)
