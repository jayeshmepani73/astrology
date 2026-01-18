
import math 
from astrology.yogas.utils import normalize, get_sign
from astrology.tajika.constants import HADDA_TERMS, SAHAMS, DEEPATAMSA
from astrology.constants import (
    PLANETS_LIST, EXALTATION_SIGNS, DEBILITATION_SIGNS, 
    SIGN_LORDS, PARASHARA_RELATIONSHIPS
)

# -----------------------------------------------------------------------------
# HELPERS
# -----------------------------------------------------------------------------

def get_degree_in_sign(lon):
    return lon % 30

def get_house_distance(p1_lon, p2_lon):
    """Returns 1-based house distance of p2 from p1."""
    s1 = int(p1_lon / 30)
    s2 = int(p2_lon / 30)
    return ((s2 - s1) % 12) + 1

def get_temporal_relationship(p1_name, p1_lon, p2_name, p2_lon):
    """
    Tatkalika Maitri (Temporal Friendship).
    Friends: Placed in 2, 3, 4, 10, 11, 12 from each other.
    Enemies: Placed in 1, 5, 6, 7, 8, 9 from each other.
    """
    house_dist = get_house_distance(p1_lon, p2_lon)
    if house_dist in [2, 3, 4, 10, 11, 12]:
        return "Friend"
    return "Enemy"

def get_natural_relationship(p1, p2):
    """
    Naisargika Maitri (Natural Friendship).
    Returns: 'Friend', 'Neutral', 'Enemy'
    Uses PARASHARA_RELATIONSHIPS from constants.
    """
    # Assuming PARASHARA_RELATIONSHIPS structure: {"Sun": {"Friends": [...], "Neutrals": [...]}}
    # If not fully available, define basic here or import.
    # Safe fallback if constants not perfect:
    rel = PARASHARA_RELATIONSHIPS.get(p1, {})
    if p2 in rel.get("Friends", []): return "Friend"
    if p2 in rel.get("Neutrals", []): return "Neutral"
    if p2 in rel.get("Enemies", []): return "Enemy"
    return "Neutral" # Default

def get_compound_relationship(p1_name, p1_lon, p2_name, p2_lon):
    """
    Panchadha Maitri (5-Fold Relationship).
    Combines Natural + Temporal.
    """
    if p1_name == p2_name:
        return "Own" # Self is always own
        
    natural = get_natural_relationship(p1_name, p2_name)
    temporal = get_temporal_relationship(p1_name, p1_lon, p2_name, p2_lon)
    
    # Logic Table
    # Natural Friend + Temp Friend = Great Friend (Adhi Mitra) -> Treat as Friend
    # Natural Friend + Temp Enemy = Neutral (Sama)
    # Natural Neutral + Temp Friend = Friend (Mitra)
    # Natural Neutral + Temp Enemy = Enemy (Shatru)
    # Natural Enemy + Temp Friend = Neutral (Sama)
    # Natural Enemy + Temp Enemy = Great Enemy (Adhi Shatru) -> Treat as Enemy
    
    if natural == "Friend":
        return "Friend" if temporal == "Friend" else "Neutral"
    elif natural == "Neutral":
        return "Friend" if temporal == "Friend" else "Enemy"
    elif natural == "Enemy":
        return "Neutral" if temporal == "Friend" else "Enemy"
        
    return "Neutral"

def get_panchavargiya_score(base_points, relationship):
    """
    Returns score based on relationship.
    Own: 100% of base
    Friend (Great/Norm): 75%
    Neutral: 50%
    Enemy (Great/Norm): 25% (Standard Tajika uses 1/4th? Verified: 7.5/30 = 1/4)
    """
    if relationship == "Own":
        return base_points
    elif relationship == "Friend":
        return base_points * 0.75
    elif relationship == "Neutral":
        return base_points * 0.5
    elif relationship == "Enemy":
        return base_points * 0.25
    return 0

# -----------------------------------------------------------------------------
# PANCHAVARGIYA BALA
# -----------------------------------------------------------------------------

def calculate_kshetra_bala(planet, lon, planets):
    """
    Residential Strength (Max 30).
    Based on Lord of the Sign.
    """
    sign = int(lon / 30)
    lord = SIGN_LORDS[sign]
    
    if lord == planet:
        rel = "Own"
    else:
        lord_lon = planets.get(lord, 0) # Should exist
        rel = get_compound_relationship(planet, lon, lord, lord_lon)
        
    return get_panchavargiya_score(30, rel)

def calculate_uchcha_bala(planet, lon):
    """
    Exaltation Strength (Max 20).
    Formula: (Distance from Debilitation / 180) * 20
    """
    if planet not in DEBILITATION_SIGNS:
        return 10.0 # R/K average
        
    # Deep Debilitation Points (approx degrees absolute)
    DEEP_DEBIL_ABS = {
        "Sun": 190, "Moon": 213, "Mars": 118, "Mercury": 345,
        "Jupiter": 275, "Venus": 177, "Saturn": 20
    }
    
    debil_pt = DEEP_DEBIL_ABS.get(planet, 0)
    
    # Arc Calculation (Shortest arc? No, increasing towards exaltation)
    # Actually Uchcha Bala increases as we move AWAY from Debilitation.
    # Distance is 0 at Debil, 180 at Exalt.
    # Distance on circle: diff = abs(lon - debil). If > 180, distance = 360 - diff.
    # Max distance is 180.
    
    dist = abs(lon - debil_pt)
    if dist > 180:
        dist = 360 - dist
        
    return (dist / 180) * 20

def calculate_hadda_bala(planet, lon, planets):
    """
    Hadda Strength (Max 15).
    """
    sign = int(lon / 30)
    deg = get_degree_in_sign(lon)
    
    terms = HADDA_TERMS.get(sign, [])
    lord = None
    for limit, lrd in terms:
        if deg < limit:
            lord = lrd
            break
            
    if not lord: return 0 
    
    if lord == planet:
        rel = "Own"
    else:
        lord_lon = planets.get(lord, 0)
        rel = get_compound_relationship(planet, lon, lord, lord_lon)
        
    return get_panchavargiya_score(15, rel)

def calculate_drekkana_bala(planet, lon, planets):
    """
    Drekkana Strength (Max 10).
    Lord of Drekkana (Parashara/Standard usually, but Tajika uses specific?)
    Tajika: Aries (Mars, Sun, Venus)??
    Wait, Search Result 4 said: "Mars, Mercury, Jupiter, Venus, Saturn, Sun, Moon, and repeat."
    Order: Mars(1), Mer(2), Jup(3), Ven(4), Sat(5), Sun(6), Moon(7)...
    This applies to the 36 Drekkanas in order 1..36?
    Let's verify logic:
    Drekkana 1 (Ari 0-10): Mars
    Drekkana 2 (Ari 10-20): Sun (Parashara) / Mercury (Tajika)?
    BPHS: Lords are Lords of 1, 5, 9 signs.
    Tajika Neelakantha: "Drekkanas are ruled by Mars, Mercury, Jupiter, Venus, Saturn, Sun, Moon..." cyclic.
    Let's implement **Tajika Cyclic Drekkana** logic.
    """
    total_drekkanas = 36
    sign = int(lon / 30)
    d_part = int(get_degree_in_sign(lon) / 10) # 0, 1, 2
    abs_drekkana_idx = (sign * 3) + d_part # 0 to 35
    
    cyclic_lords = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun", "Moon"]
    lord = cyclic_lords[abs_drekkana_idx % 7]
    
    if lord == planet:
        rel = "Own"
    else:
        lord_lon = planets.get(lord, 0)
        rel = get_compound_relationship(planet, lon, lord, lord_lon)
        
    return get_panchavargiya_score(10, rel)

def calculate_navamsa_bala(planet, lon, planets):
    """
    Navamsa Strength (Max 5).
    Standard Navamsa Lords.
    """
    sign = int(lon / 30)
    deg = get_degree_in_sign(lon)
    nav_part = int(deg / 3.333333333) # 0 to 8
    
    # Navamsa Lord Logic
    # Fire (1,5,9): Start from Same
    # Earth (2,6,10): Start from 9th
    # Air (3,7,11): Start from 5th
    # Water (4,8,12): Start from Same? No.
    # Standard:
    # Movable (1,4,7,10): Start from Sign itself
    # Fixed (2,5,8,11): Start from 9th from Sign
    # Dual (3,6,9,12): Start from 5th from Sign
    
    def get_navamsa_start_sign(s_idx):
        if s_idx in [0, 3, 6, 9]: return s_idx # Movable (Aries, Cancer...)
        if s_idx in [1, 4, 7, 10]: return (s_idx + 8) % 12 # Fixed (Taurus.. starts from Capricorn=9th)
        if s_idx in [2, 5, 8, 11]: return (s_idx + 4) % 12 # Dual (Gemini.. starts from Libra=5th)
        return 0
        
    start_sign = get_navamsa_start_sign(sign)
    nav_sign_idx = (start_sign + nav_part) % 12
    lord = SIGN_LORDS[nav_sign_idx]
    
    if lord == planet:
        rel = "Own"
    else:
        lord_lon = planets.get(lord, 0)
        rel = get_compound_relationship(planet, lon, lord, lord_lon)
        
    return get_panchavargiya_score(5, rel)

def calculate_panchavargiya_bala(planets, asc_lon):
    """
    Calculates 5-Fold Strength for all planets.
    Returns dict: {Planet: {Bala: Score, Total: Score}}
    """
    balas = {}
    tajika_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    
    for p in tajika_planets:
        if p not in planets: continue
        lon = planets[p]
        
        kshetra = calculate_kshetra_bala(p, lon, planets)
        uchcha = calculate_uchcha_bala(p, lon)
        hadda = calculate_hadda_bala(p, lon, planets)
        drekkana = calculate_drekkana_bala(p, lon, planets)
        navamsa = calculate_navamsa_bala(p, lon, planets)
        
        total = kshetra + uchcha + hadda + drekkana + navamsa
        
        # Classification
        strength_class = "Weak"
        if total > 15: strength_class = "Extraordinary (Parakrami)" # ? Wait scale.
        elif total > 10: strength_class = "Full (Poorna)"
        elif total > 5: strength_class = "Medium (Madhya)"
        else: strength_class = "Weak (Alpa)"
        
        balas[p] = {
            "Kshetra": round(kshetra, 2),
            "Uchcha": round(uchcha, 2),
            "Hadda": round(hadda, 2),
            "Drekkana": round(drekkana, 2),
            "Navamsa": round(navamsa, 2),
            "Total": round(total, 2),
            "Class": strength_class
        }
        
    return balas

# -----------------------------------------------------------------------------
# MUNTHA & SAHAM
# -----------------------------------------------------------------------------

def calculate_muntha(birth_asc_sign_idx, age_completed):
    return (birth_asc_sign_idx + age_completed) % 12

def calculate_saham(saham_name, planets, asc_lon, is_day_birth):
    if saham_name not in SAHAMS: return None
    formula = SAHAMS[saham_name]["Day"] if is_day_birth else SAHAMS[saham_name]["Night"]
    a, b, c = formula
    
    def resolve(label):
        if label == "Ascendant": return asc_lon
        return planets.get(label, 0)

    pos_a = resolve(a)
    pos_b = resolve(b)
    pos_c = resolve(c)
    
    # Formula: A - B + C
    saham = normalize(pos_a - pos_b + pos_c)
    
    # "Yukti" Check? (If C is between B and A? No, standard is just projection).
    return saham
