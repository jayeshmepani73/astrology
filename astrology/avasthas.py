
import math

from astrology.yogas.utils import get_sign, get_house_num_from_lagna, get_navamsa_sign
from astrology.constants import (
    PLANETS_LIST, EXALTATION_SIGNS, DEBILITATION_SIGNS, 
    ODD_SIGNS, EVEN_SIGNS, MOOLATRIKONA_SIGNS,
    NAKSHATRAS
)
from astronomy.sun_times import get_sunrise_sunset_time

# -----------------------------------------------------------------------------
# CONSTANTS FOR SAYANAADI
# -----------------------------------------------------------------------------

SAYANAADI_AVASTHAS_LIST = [
    "Sayana (Lying Down)",       # 1
    "Upavesana (Sitting)",       # 2
    "Netrapani (Hand on Eye)",   # 3
    "Prakasana (Shining)",       # 4
    "Gamana (Going)",            # 5
    "Agamana (Coming)",          # 6
    "Sabha (Assembly)",          # 7
    "Agama (Acquiring)",         # 8
    "Bhojana (Eating)",          # 9
    "Nrityalipsa (Desire to Dance)", # 10
    "Kautuka (Eager/Curious)",   # 11
    "Nidra (Sleeping)"           # 12 / 0
]

PLANET_INDICES = {
    "Sun": 1, "Moon": 2, "Mars": 3, "Mercury": 4, 
    "Jupiter": 5, "Venus": 6, "Saturn": 7, "Rahu": 8, "Ketu": 9
}

# Additive constants for Sub-state
PLANET_ADD_CONSTANTS = {
    "Sun": 5, "Moon": 2, "Mars": 2, "Mercury": 3,
    "Jupiter": 5, "Venus": 3, "Saturn": 3, "Rahu": 4, "Ketu": 4
}

# -----------------------------------------------------------------------------
# 1. BAALADI AVASTHA (Age)
# -----------------------------------------------------------------------------

def get_baaladi_avastha(planet, lon):
    """
    Returns the Baaladi (Age) Avastha: Bala, Kumara, Yuva, Vriddha, Mrityu.
    Based on 5 parts of 6 degrees each.
    Odd Signs: Forward order.
    Even Signs: Reverse order.
    """
    # 1. Get Degree within Sign (0-30)
    deg = lon % 30
    sign_idx = int(lon / 30) # 0-11
    
    # 2. Determine Part (1 to 5)
    # Part 1: 0-6, Part 2: 6-12, etc.
    part = int(deg / 6) + 1 # 1, 2, 3, 4, 5
    if part > 5: part = 5 # Handle exactly 30.0 edge case
    
    # 3. Handle Odd/Even Logic
    is_odd = (sign_idx in ODD_SIGNS) or ((sign_idx + 1) % 2 != 0)
    
    # Standard Order mapping
    states = ["Bala (Infant)", "Kumara (Adolescent)", "Yuva (Youth)", "Vriddha (Old)", "Mrityu (Dead)"]
    
    if not is_odd:
        # even signs -> Reverse order
        # Part 1 -> Mrityu (Index 4)
        # Part 2 -> Vriddha (Index 3)
        # Part 3 -> Yuva (Index 2)
        # Part 4 -> Kumara (Index 1)
        # Part 5 -> Bala (Index 0)
        # Formula: Index = 5 - part
        final_idx = 5 - part
    else:
        # Odd signs -> Forward order
        final_idx = part - 1
        
    return states[final_idx]

# -----------------------------------------------------------------------------
# 2. JAGRADADI AVASTHA (Alertness)
# -----------------------------------------------------------------------------

def get_jagradadi_avastha(planet, lon, planets):
    """
    Returns Jagradadi (Alertness) Avastha: Jagrata, Swapna, Nidra.
    Logic:
    - Jagrata (Awake): Exaltation or Own Sign.
    - Swapna (Dreaming): Friend or Neutral Sign.
    - Nidra (Sleeping): Enemy or Debilitation Sign.
    """
    from astrology.yogas.utils import get_planet_dignity
    
    dignity = get_planet_dignity(planet, lon)
    
    # Map Dignity to State
    # Dignities: "Exalted", "Moolatrikona", "Own", "Friend", "Neutral", "Enemy", "Debilitated"
    
    if dignity in ["Exalted", "Moolatrikona", "Own"]:
        return "Jagrata (Awake)"
    elif dignity in ["Friend", "Neutral"]:
        return "Swapna (Dreaming)"
    elif dignity in ["Enemy", "Debilitated"]:
        return "Nidra (Sleeping)"
        
    return "Swapna (Dreaming)" # Default fallback

# -----------------------------------------------------------------------------
# 3. SAYANAADI AVASTHA (Activity / Mood)
# -----------------------------------------------------------------------------

def get_sayanaadi_avastha(planet, lon, birth_data, name_first_syllable_value=1):
    """
    Calculates the 12 Sayanaadi Avasthas and the 3 Sub-states (Drishti, Cheshta, Vicheshta).
    
    Formula: (C * P * A + M + G + L) / 12
    C = Nakshatra Index of Planet (1-27)
    P = Planet Index (Sun=1... Sat=7)
    A = Navamsa Index occupied by Planet (1-12? Or 1-9? BPHS says 'Amsa').
        Research clarifies: 'A' is the count of Navamsa from Aries (Navamsa Sign Index + 1). (1-12).
    M = Moon's Nakshatra Index (1-27)
    G = Ghati running at birth (Time since sunrise / 24 mins).
    L = Lagna Sign Index (Aries=1... Pisces=12).
    
    Args:
        planet (str): Planet Name
        lon (float): Planet Longitude
        birth_data (dict): Includes 'ascendant', 'date', 'lat', 'lon' for sunrise calc.
        name_first_syllable_value (int): 'Anka' value of name (Default 1 if unknown).
    
    Returns:
        dict: {
            "primary": "Sayana",
            "sub_state": "Cheshta (Effort)",
            "description": "..."
        }
    """
    from astrology.panchanga import get_nakshatra_info
    
    if planet not in PLANET_INDICES:
        return None # Rahu/Ketu usually excluded or special
        
    # --- 1. Gather Variables ---
    
    # C: Planet Nakshatra (1-based)
    _, nak_idx_p, _ = get_nakshatra_info(lon)
    C = nak_idx_p + 1
    
    # P: Planet Index
    P = PLANET_INDICES[planet]
    
    # A: Navamsa Sign Index (1-12) occupied by Planet
    # Caution: Some sources say "Navamsa count within sign (1-9)".
    # BPHS translation: "Multiply that by the number of the Navamsa..." often implies the absolute Sign of the Navamsa.
    # Let's check reliability. Many calculators use the Navamsa Rashi (1-12).
    # We will use Navamsa Sign (1-12).
    nav_sign = int(get_navamsa_sign(lon) + 1) # 1-based
    A = nav_sign
    
    # M: Moon's Nakshatra (1-based)
    moon_lon = birth_data["planets"].get("Moon")
    if not moon_lon: return None
    _, nak_idx_m, _ = get_nakshatra_info(moon_lon)
    M = nak_idx_m + 1
    
    # G: Ghatis elapsed since Sunrise
    # 1 Ghati = 24 minutes.
    # Need Ishta Kaal (Time since Sunrise).
    sunrise, _ = get_sunrise_sunset_time(birth_data["date"], birth_data["latitude"], birth_data["longitude"])
    
    # Calculate difference in minutes
    # Note: sunrise is datetime with TZ. birth_data['date'] is datetime with TZ.
    # Ensure TZ compatibility.
    
    diff = birth_data["date"] - sunrise
    minutes_elapsed = diff.total_seconds() / 60.0
    
    if minutes_elapsed < 0:
        # Born before sunrise? Should use previous sunrise?
        # Usually standard implementation handles this by taking prevalent sunrise.
        # Assuming birth_data["date"] is correct local time and sunrise is for that day.
        # If negative, it means birth is 'before' sunrise of that civil day.
        # Vedic day starts at Sunrise. So we might need Sunrise of PREVIOUS civil day.
        # For simplicity, if negative, add 24 hours? No, Ishta counts from Sunrise.
        # If negative, it implies birth is late night previous Vedic day.
        minutes_elapsed += (24 * 60)
        
    G = minutes_elapsed / 24.0 # Ghatis
    
    # L: Lagna Sign (1-12)
    asc_lon = birth_data["ascendant"]
    L = int((asc_lon / 30) + 1)
    
    # --- 2. Primary Formula ---
    
    # Product = C * P * A
    prod = C * P * A
    
    # Sum = Product + M + G + L
    total = prod + M + G + L
    
    # Remainder mod 12
    # If using float G, the result is float. Avastha is discrete.
    # BPHS: "Ghatis elapsed". Usually integer Ghatis or rounded?
    # "The number of Ghatis...".
    # Research: Usually taken as Integer Ghati count (e.g. 5th Ghati running).
    # So ceil(G) or floor(G)? "Running" means current (ceil). 0-1 Ghati = 1st Ghati.
    
    G_int = int(G) + 1
    
    total = prod + M + G_int + L
    
    remainder = int(total % 12)
    if remainder == 0: remainder = 12
    
    primary_state = SAYANAADI_AVASTHAS_LIST[remainder - 1]
    
    # --- 3. Sub-State (Cheshta etc.) ---
    
    # Formula: (Remainder * Remainder + Anka) / 12 -> Remainder2
    # Then (Remainder2 + PlanetConstant) / 3 -> Remainder3
    
    rem_sq = remainder * remainder
    val2 = rem_sq + name_first_syllable_value # Anka (Name Sound Value)
    
    rem2 = val2 % 12
    # Add Planet Constant
    p_const = PLANET_ADD_CONSTANTS.get(planet, 0)
    
    val3 = rem2 + p_const
    
    rem3 = val3 % 3
    
    sub_state = ""
    sub_desc = ""
    
    if rem3 == 1:
        sub_state = "Drishti (Sight)"
        sub_desc = "Giving medium results."
    elif rem3 == 2:
        sub_state = "Cheshta (Vigour)" # Full
        sub_desc = "Giving full results. Extremely intense."
    else: # 0
        sub_state = "Vicheshta (Deprived)"
        sub_desc = "Giving negligible results."
        
    return {
        "primary_id": remainder,
        "primary_name": primary_state,
        "sub_state": sub_state,
        "description": sub_desc,
        "calc_details": {
            "C": C, "P": P, "A": A, "M": M, "G": G_int, "L": L,
            "Total": total, "Rem": remainder
        }
    }

# -----------------------------------------------------------------------------
# WRAPPER
# -----------------------------------------------------------------------------

def calculate_all_avasthas(birth_data):
    """
    Computes Baaladi, Jagradadi, and Sayanaadi for all planets.
    """
    output = {}
    
    planets = birth_data["planets"]
    
    for p in PLANETS_LIST: # Sun to Ketu
        if p not in planets: continue
        lon = planets[p]
        
        baaladi = get_baaladi_avastha(p, lon)
        jagradadi = get_jagradadi_avastha(p, lon, planets)
        sayanaadi = get_sayanaadi_avastha(p, lon, birth_data)
        
        output[p] = {
            "Baaladi": baaladi,
            "Jagradadi": jagradadi,
            "Sayanaadi": sayanaadi
        }
        
    return output
