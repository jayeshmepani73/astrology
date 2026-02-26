
import math

from astrology.yogas.utils import get_sign, get_house_num_from_lagna, get_navamsa_sign
from astrology.constants import (
    PLANETS_LIST, EXALTATION_SIGNS, DEBILITATION_SIGNS,
    ODD_SIGNS, EVEN_SIGNS, MOOLATRIKONA_SIGNS,
    NAKSHATRAS, SAYANAADI_AVASTHAS_LIST, PLANET_INDICES, PLANET_ADD_CONSTANTS
)
from astronomy.sun_times import get_sunrise_sunset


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
    from astrology.panchanga.panchanga import get_nakshatra_info
    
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
    sunrise, _ = get_sunrise_sunset(birth_data)
    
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

# -----------------------------------------------------------------------------
# 4. LAJJITADI AVASTHA (BPHS Ch. 45)
# -----------------------------------------------------------------------------

def get_lajjitadi_avasthas(planet, lon, planets, asc_lon, houses_map=None):
    """
    Computes Lajjitadi Avasthas (Lajjita, Garvita, Kshudhita, Trishita, Mudita, Kshobhita).
    A planet can be in multiple states simultaneously.
    
    Rules (BPHS):
    1. Lajjita (Ashamed): In 5th Bhava with Sun/Sat/Mars/Rahu/Ketu.
    2. Garvita (Proud): In Exaltation or Moolatrikona.
    3. Kshudhita (Starved): In Enemy sign, or with Enemy, or aspected by Enemy, or with Saturn.
    4. Trishita (Thirsty): In Watery sign aspected by Malefic and NOT by Benefic.
    5. Mudita (Delighted): In Friend sign, or with Friend/Jupiter, or aspected by Friend.
    6. Kshobhita (Agitated): With Sun, or with Enemy, or aspected by Enemy.
    """
    from astrology.yogas.utils import (
        get_house_num_from_lagna, get_planet_dignity, get_sign, 
        check_conjunction, check_aspect_by_planet
    )
    from astrology.constants import (
        NATURAL_MALEFICS, NATURAL_BENEFICS, 
        SIGN_LORDS, EXALTATION_SIGNS, MOOLATRIKONA_RANGES
    )
    
    states = []
    
    # Pre-calc
    sign_idx = int(lon / 30)
    house_num = get_house_num_from_lagna(sign_idx, int(asc_lon/30))
    dignity = get_planet_dignity(planet, lon)
    
    # 1. Lajjita
    # In 5th House
    if house_num == 5:
        # Check conjunction with Su, Sa, Ma, Ra, Ke
        malefics = ["Sun", "Saturn", "Mars", "Rahu", "Ketu"]
        is_lajjita = False
        for m in malefics:
            if m == planet: continue
            if check_conjunction(planet, m, planets):
                is_lajjita = True
                break
        if is_lajjita:
            states.append("Lajjita (Ashamed)")
            
    # 2. Garvita
    # Exaltation or Moolatrikona
    # Dignity logic usually handles Exalt/MT/Own...
    if dignity in ["Exalted", "Moolatrikona"]:
        states.append("Garvita (Proud)")
        
    # 3. Kshudhita
    # In Enemy sign OR with Enemy OR aspected by Enemy OR with Saturn
    is_kshudhita = False
    if dignity in ["Enemy", "GreatEnemy", "Debilitated"]:
        is_kshudhita = True
    
    if not is_kshudhita:
        # Check with Saturn
        if planet != "Saturn" and check_conjunction(planet, "Saturn", planets):
            is_kshudhita = True
            
    # Need relation checking for "With Enemy" / "Aspected by Enemy"
    # Assuming standard Friend/Enemy logic from dignity module
    # We need specific relation check. 
    # Let's verify relation of conjoined/aspecting planets.
    # For now, relying on dignity being the summary of relations.
    # But rule says "Conjoined with Enemy". Dignity is about Sign Lord.
    # We need 'is_enemy(planet, other)'
    from astrology.horoscope.relationships import temporary_relation, permanent_relation, compound_relation
    # Wait, simple permanent relation? Or compound? Usually compound in chart.
    
    # Let's iterate all planets
    if not is_kshudhita:
        for other, other_lon in planets.items():
            if other == planet: continue
            
            # Relation (Compound)
            rel = compound_relation(planet, other, planets)
            is_enemy = (rel in ["Enemy", "GreatEnemy"])
            
            # Conjunction
            if check_conjunction(planet, other, planets) and is_enemy:
                is_kshudhita = True
                break
            # Aspect
            if check_aspect_by_planet(other, planets, planet, planets) and is_enemy:
                is_kshudhita = True
                break
                
    if is_kshudhita:
        states.append("Kshudhita (Starved)")
        
    # 4. Trishita
    # Watery Sign (4, 8, 12 -> Cancer, Scorpio, Pisces)
    watery_signs = [3, 7, 11]
    if sign_idx in watery_signs:
        # Aspected by Malefic AND Not Aspected by Benefic
        received_malefic = False
        received_benefic = False
        
        for other in planets:
            if other == planet: continue
            if check_aspect_by_planet(other, planets, planet, planets):
                if other in NATURAL_MALEFICS: received_malefic = True
                if other in NATURAL_BENEFICS: received_benefic = True
        
        if received_malefic and not received_benefic:
            states.append("Trishita (Thirsty)")
            
    # 5. Mudita
    # Friend Sign OR With Friend OR With Jupiter OR Aspected by Friend
    is_mudita = False
    if dignity in ["Friend", "GreatFriend", "Own", "Exalted", "Moolatrikona"]:
        is_mudita = True
        
    if not is_mudita:
        # With Jupiter
        if planet != "Jupiter" and check_conjunction(planet, "Jupiter", planets):
            is_mudita = True
            
    if not is_mudita:
        for other in planets:
            if other == planet: continue
            rel = compound_relation(planet, other, planets)
            is_friend = (rel in ["Friend", "GreatFriend"])
            
            if is_friend:
                if check_conjunction(planet, other, planets):
                    is_mudita = True; break
                if check_aspect_by_planet(other, planets, planet, planets):
                    is_mudita = True; break
                    
    if is_mudita:
        states.append("Mudita (Delighted)")
        
    # 6. Kshobhita
    # With Sun AND (With Enemy OR Aspected by Enemy OR With Malefic)
    is_kshobhita = False
    is_with_sun = planet != "Sun" and check_conjunction(planet, "Sun", planets)
    
    if is_with_sun:
        # Check for Enemy or Malefic association
        associated_badly = False
        for other in planets:
            if other == planet: continue
            rel = compound_relation(planet, other, planets)
            is_enemy = (rel in ["Enemy", "GreatEnemy"])
            is_malefic = (other in NATURAL_MALEFICS)
            
            if is_enemy or is_malefic:
                if check_conjunction(planet, other, planets):
                    associated_badly = True; break
                if check_aspect_by_planet(other, planets, planet, planets):
                    associated_badly = True; break
        
        if associated_badly:
            is_kshobhita = True
            
    if is_kshobhita:
        states.append("Kshobhita (Agitated)")
        
    return states

# -----------------------------------------------------------------------------
# 5. DEEPTADI AVASTHA (BPHS Ch. 45)
# -----------------------------------------------------------------------------

def get_deeptadi_avastha(planet, lon, planets):
    """
    Computes Deeptadi Avasthas (9 States).
    Deepta, Svastha, Pramudita, Shanta, Dina, Duhkhita, Vikala, Khala, Kopi.
    """
    from astrology.yogas.utils import get_planet_dignity, check_conjunction
    from astrology.constants import NATURAL_MALEFICS
    
    # 1. Deepta (Exalted)
    dignity = get_planet_dignity(planet, lon)
    if dignity == "Exalted": return "Deepta (Radiant)"
    
    # 2. Svastha (Own Sign)
    if dignity in ["Own", "Moolatrikona"]: return "Svastha (Content)"
    
    # 3. Pramudita (Great Friend)
    if dignity == "GreatFriend": return "Pramudita (Delighted)"
    
    # 4. Shanta (Friend)
    if dignity == "Friend": return "Shanta (Peaceful)"
    
    # 5. Dina (Neutral)
    if dignity == "Neutral": return "Dina (Depressed)"
    
    # 6. Duhkhita (Enemy)
    if dignity == "Enemy": return "Duhkhita (Miserable)"
    
    # 7. Khala (Great Enemy / Debilitated)
    if dignity in ["GreatEnemy", "Debilitated"]: return "Khala (Wicked)"
    
    # Special Overrides:
    
    # 9. Kopi (Combust) - Overrides others usually? BPHS lists it as specific state.
    # Usually listed as 'Kopa' or 'Kopi'.
    # Check combustion
    # We need Sun lon
    sun_lon = planets.get("Sun", 0.0)
    # Simple combust check
    if planet != "Sun":
        # Check dist
        dist = abs(lon - sun_lon)
        if dist > 180: dist = 360 - dist
        # Approx standard orbs or use constant
        from astrology.constants import COMBUSTION_ORBS
        orb = COMBUSTION_ORBS.get(planet, 10.0)
        if dist < orb:
            return "Kopi (Angry/Combust)"
            
    # 8. Vikala (With Malefic)
    # Check conjunction with Malefic (if not Kopi)
    for mal in NATURAL_MALEFICS:
        if mal == planet: continue
        if check_conjunction(planet, mal, planets):
            # If with Malefic -> Vikala.
            # But what if Exalted with Malefic?
            # BPHS order implies priority or state definition.
            # Usually Dignity based is primary, Modifiers are overrides.
            # Combustion (Kopi) is severe.
            # Conjunction with Malefic (Vikala) is severe.
            return "Vikala (Impaired)"
            
    # Fallback to dignity if no modifiers
    return f"{dignity} (Generic)"

def calculate_graha_samaya(planet, lon, sign_idx, house_num, dasha_years):
    """
    Graha Samaya (27 States) - BPHS related logic.
    Formula: ((Sign# + House#) * 2 * DashaYears) / 27 -> Remainder
    """
    from astrology.constants import GRAHA_SAMAYA_NAMES
    
    # 1-based sign and house
    s_idx_1 = sign_idx + 1
    h_idx_1 = house_num
    
    val = (s_idx_1 + h_idx_1) * 2 * dasha_years
    rem = int(val % 27)
    if rem == 0: rem = 27
    
    name = GRAHA_SAMAYA_NAMES[rem - 1]
    return {
        "samaya_id": rem,
        "name": name,
        "calc": f"(({s_idx_1}+{h_idx_1})*2*{dasha_years}) % 27"
    }

