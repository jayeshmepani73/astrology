# from astronomy.ephemeris import normalize

def normalize(x):
    """Normalize angle to 0-360."""
    return x % 360


# -----------------------------------------------------------------------------
# CONSTANTS & DEFINITIONS
# -----------------------------------------------------------------------------

SIGNS_EN = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

# Sign Ownership
# 0=Ar(Mar), 1=Ta(Ven), 2=Ge(Mer), 3=Cn(Mo), 4=Le(Su), 5=Vi(Mer)
# 6=Li(Ven), 7=Sc(Mar), 8=Sg(Jup), 9=Cp(Sat), 10=Aq(Sat), 11=Pi(Jup)
SIGN_LORDS = {
    0: "Mars", 1: "Venus", 2: "Mercury", 3: "Moon", 4: "Sun", 5: "Mercury",
    6: "Venus", 7: "Mars", 8: "Jupiter", 9: "Saturn", 10: "Saturn", 11: "Jupiter"
}

# Nakshatra Lords (Nadi/Vimshottari order)
# 0: Ashwini (Ketu), 1: Bharani (Venus)...
NAKSHATRA_LORDS = [
    "Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"
] * 3

NATURAL_BENEFICS = ["Jupiter", "Venus", "Moon", "Mercury"] 
NATURAL_MALEFICS = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

# -----------------------------------------------------------------------------
# PARASHARA NATURAL PLANETARY RELATIONSHIPS (BPHS)
# -----------------------------------------------------------------------------
# NOTE: Relationships are NOT reciprocal! A may see B as friend, but B sees A as enemy.
# This table defines how PLANET (key) views OTHER planets (values)

# BPHS (naisargika maitri) - 7 classical grahas only
# Planet-Centric View: From Planet's Moolatrikona.
PARASHARA_RELATIONSHIPS = {
    "Sun": {
        "friends": ['Moon', 'Mars', 'Jupiter'],
        "neutrals": ['Mercury'],
        "enemies": ['Venus', 'Saturn', 'Rahu', 'Ketu']
    },
    "Moon": {
        "friends": ['Sun', 'Mercury'],
        "neutrals": ['Mars', 'Jupiter', 'Venus', 'Saturn'],
        "enemies": ['Rahu', 'Ketu']
    },
    "Mars": {
        "friends": ['Sun', 'Moon', 'Jupiter', 'Ketu'],
        "neutrals": ['Venus', 'Saturn'],
        "enemies": ['Mercury', 'Rahu']
    },
    "Mercury": {
        "friends": ['Sun', 'Venus'],
        "neutrals": ['Mars', 'Jupiter', 'Saturn', 'Rahu', 'Ketu'],
        "enemies": ['Moon']
    },
    "Jupiter": {
        "friends": ['Sun', 'Moon', 'Mars'],
        "neutrals": ['Saturn', 'Rahu', 'Ketu'],
        "enemies": ['Mercury', 'Venus']
    },
    "Venus": {
        "friends": ['Mercury', 'Saturn', 'Rahu', 'Ketu'],
        "neutrals": ['Mars', 'Jupiter'],
        "enemies": ['Sun', 'Moon']
    },
    "Saturn": {
        "friends": ['Mercury', 'Venus', 'Rahu', 'Ketu'],
        "neutrals": ['Jupiter'],
        "enemies": ['Sun', 'Moon', 'Mars']
    },
}

# Nodes: BPHS Ch 3 is silent.
# Sourced from consensus of Garga Hora, Jaimini, and Nadi texts.
NODE_RELATIONSHIPS = {
    "Rahu":  {
        "friends": ["Jupiter", "Venus", "Saturn"],
        "neutrals": ["Mercury"], 
        "enemies": ["Sun", "Moon", "Mars"],
        "source": "Garga Hora / Jaimini / Nadi Consensus"
    },
    "Ketu":  {
        "friends": ["Mars", "Venus", "Saturn"],
        "neutrals": ["Mercury", "Jupiter"],
        "enemies": ["Sun", "Moon"],
        "source": "Garga Hora / Jaimini / Nadi Consensus"
    },
}

def get_planetary_relationship(planet, target_planet, system="parashara"):
    """
    Get how PLANET views TARGET_PLANET.
    Returns: 'friend', 'neutral', 'enemy', or None
    
    Example: get_planetary_relationship("Moon", "Saturn") -> "neutral"
             get_planetary_relationship("Saturn", "Moon") -> "enemy"
    """
    if system.lower() == "parashara":
        relations = PARASHARA_RELATIONSHIPS.get(planet, {})
        if target_planet in relations.get("friends", []):
            return "friend"
        if target_planet in relations.get("neutrals", []):
            return "neutral"
        if target_planet in relations.get("enemies", []):
            return "enemy"
    return None

# -----------------------------------------------------------------------------
# BPHS SPECIFIC DEFINITIONS (User Request)
# -----------------------------------------------------------------------------

ENEMY_HOUSES = [6, 8, 12]  # Dusthanas

# Rahu/Ketu Dignities per BPHS
RAHU_KETU_DIGNITIES_BPHS = {
    "Rahu": {
        "exaltation_sign": 1,      # Taurus
        "moolatrikona_sign": 2,    # Gemini
        "own_signs": [10],         # Aquarius
        "alt_own_signs_some_sages": [5],  # Virgo
        "debilitation_sign_inferred": 7,  # Scorpio
    },
    "Ketu": {
        "exaltation_sign": 7,      # Scorpio
        "moolatrikona_sign": 8,    # Sagittarius
        "own_signs": [7],          # Scorpio
        "alt_own_signs_some_sages": [11], # Pisces
        "debilitation_sign_inferred": 1,  # Taurus
    }
}

# Optional: BPHS "4-rashi ownership" scheme (separate statement in BPHS)
# Often used in Dasha context.
RAHU_KETU_4RASI_OWNERSHIP_BPHS = {
    "Rahu": [10, 11, 0, 1],  # Aquarius, Pisces, Aries, Taurus
    "Ketu": [7, 8, 9, 10],   # Scorpio, Sagittarius, Capricorn, Aquarius
}

def get_node_sign_quality_bphs(node, sign_idx, use_some_sages=False):
    """
    Strict BPHS-only sign-quality classifier for Nodes.
    """
    if node not in RAHU_KETU_DIGNITIES_BPHS:
        return "Neutral/Unspecified"
        
    d = RAHU_KETU_DIGNITIES_BPHS[node]

    if sign_idx == d["exaltation_sign"]:
        return "Exalted"

    if sign_idx == d["moolatrikona_sign"]:
        return "Moolatrikona"

    if sign_idx in d["own_signs"]:
        return "Own"

    if use_some_sages and sign_idx in d["alt_own_signs_some_sages"]:
        return "Own (Some Sages)"

    if sign_idx == d["debilitation_sign_inferred"]:
        return "Debilitated"

    return "Neutral/Unspecified"

def is_enemy_sign(planet, sign_idx, text='BPHS'):
    """
    Check if planet is in an enemy sign using Host-Centric Asymmetric Logic.
    """
    # Nodes special handling if text is BPHS (using dignity table first?)
    # Usually Enmity check applies to all. For Nodes, BPHS gives specific Dignities.
    # But if we strictly restrict to Relation Table:
    # BPHS Logic: Planet-Centric.
    # "Is the planet in a sign owned by an enemy of the planet?"
    # We check: Does PLANET view HOST as an enemy?
    
    if internal_is_node(planet):
       # BPHS does not define standard relationships for Nodes in Ch 3.
       # Checking "Enemy Sign" for Node is undefined in this strict context.
       # Use Dignity checks (Exalted/Own) via get_node_sign_quality_bphs separately.
       return False

    host_name = SIGN_LORDS.get(sign_idx)
    if not host_name: return False
    
    # Check if PLANET views HOST as Enemy
    relation = get_planetary_relationship(planet, host_name, system="parashara")
    return relation == "enemy"

def is_enemy_house(house_num):
    return house_num in ENEMY_HOUSES

def check_yoga_condition(planet, sign_idx, house_num, text='BPHS'):
    """
    Helper to check standard negative conditions for Yogas.
    Returns True if condition allows Yoga (NOT in enemy sign/house).
    """
    if is_enemy_sign(planet, sign_idx, text) or is_enemy_house(house_num):
        return False
    return True

def internal_is_node(planet):
    return planet in ["Rahu", "Ketu"]
# TODO: Add Nadi/Jaimini relationship tables if needed

def get_sign_relationship_for_planet(planet, sign_idx, system="parashara"):
    """
    Check if a planet is in a friendly, neutral, or enemy sign.
    Uses the sign lord to determine relationship.
    
    Returns: 'friend', 'neutral', 'enemy', or 'own'
    """
    sign_lord = SIGN_LORDS.get(sign_idx)
    if not sign_lord:
        return None
    
    # Check if it's the planet's own sign
    owned_signs = [s for s, l in SIGN_LORDS.items() if l == planet]
    if sign_idx in owned_signs:
        return "own"
    
    # User Research: Relationship is Host-Centric.
    # A sign is enemy for a planet if the sign's lord (Host) treats the planet (Guest) as enemy.
    # e.g. Moon in Capricorn: Host Saturn treats Guest Moon as Enemy -> Enemy Sign.
    return get_planetary_relationship(sign_lord, planet, system)

# Combustion Degrees (BPHS/Standard)
COMBUSTION_ORBS = {
    "Moon": 12.0,
    "Mars": 17.0,
    "Mercury": 14.0,
    "Jupiter": 11.0,
    "Venus": 10.0,
    "Saturn": 15.0
}

# Moolatrikona Ranges (BPHS)
# Format: Planet: (Sign Index, Start Deg, End Deg)
# Sun: Leo 0-20
# Moon: Taurus 4-20 (After 3 deg exaltation)
# Mars: Aries 0-12 (Remaining is Own)
# Mercury: Virgo 16-20 (15 is Exalt, 16-20 MT, 21-30 Own)
# Jupiter: Sagittarius 0-10 (Rest is Own)
# Venus: Libra 0-15 (Rest is Own) -- Some sources say 0-10, using 0-15 standard
# Saturn: Aquarius 0-20 (Rest is Own)
MOOLATRIKONA_RANGES = {
    "Sun": (4, 0, 20),
    "Moon": (1, 3, 30), # Updated to standard BPHS 3-30 deg
    "Mars": (0, 0, 12),
    "Mercury": (5, 16, 20),
    "Jupiter": (8, 0, 10),
    "Venus": (6, 0, 15),
    "Saturn": (10, 0, 20)
}

# Exaltation Signs (Uchcha)
EXALTATION_SIGNS = {
    "Sun": 0,      # Aries
    "Moon": 1,     # Taurus
    "Mars": 9,     # Capricorn
    "Mercury": 5,  # Virgo
    "Jupiter": 3,  # Cancer
    "Venus": 11,   # Pisces
    "Saturn": 6,   # Libra
    "Rahu": 2,     # Gemini (some say Taurus)
    "Ketu": 8      # Sagittarius (some say Scorpio)
}

DEBILITATION_SIGNS = {
    "Sun": 6, "Moon": 7, "Mars": 3, "Mercury": 11,
    "Jupiter": 9, "Venus": 5, "Saturn": 0,
    "Rahu": 7, "Ketu": 1
}

# Conjunction Orb (Strict Parashari/functional influence)
# Report suggests 8-10 degrees. using 8.0 as effective orb.
CONJUNCTION_ORB_STRICT = 8.0

# Planetary Aspects (Graha Drishti)
ASPECT_RULES = {
    "Sun": [7], "Moon": [7], "Mercury": [7], "Venus": [7],
    "Mars": [4, 7, 8],
    "Jupiter": [5, 7, 9],
    "Saturn": [3, 7, 10],
    # Rahu/Ketu aspects are debated (some say no physical drishti per Parashara).
    # 5, 7, 9 is common in practice and used here.
    "Rahu": [5, 7, 9],
    "Ketu": [5, 7, 9]
}

# Jaimini Rashi Drishti (Sign Aspects)
# Chara (Movable) aspects Sthira (Fixed) except adjacent.
# Sthira (Fixed) aspects Chara (Movable) except adjacent.
# Dwiswabhava (Dual) aspects other Dwiswabhava.
JAIMINI_RASHI_ASPECTS = {
    0: [4, 7, 10],   # Aries aspects Leo, Scorpio, Aquarius
    1: [3, 6, 9],    # Taurus aspects Cancer, Libra, Capricorn
    2: [5, 8, 11],   # Gemini aspects Virgo, Sagittarius, Pisces
    3: [1, 7, 10],   # Cancer aspects Scorpio, Aquarius, Taurus
    4: [0, 6, 9],    # Leo aspects Libra, Capricorn, Aries
    5: [2, 8, 11],   # Virgo aspects Sagittarius, Pisces, Gemini
    6: [1, 4, 10],   # Libra aspects Aquarius, Taurus, Leo
    7: [0, 3, 9],    # Scorpio aspects Capricorn, Aries, Cancer
    8: [2, 5, 11],   # Sagittarius aspects Pisces, Gemini, Virgo
    9: [1, 4, 7],    # Capricorn aspects Taurus, Leo, Scorpio
    10: [0, 3, 6],   # Aquarius aspects Aries, Cancer, Libra
    11: [2, 5, 8]    # Pisces aspects Gemini, Virgo, Sagittarius
}

# -----------------------------------------------------------------------------
# HOUSE CLASSIFICATIONS (14 TYPES)
# -----------------------------------------------------------------------------

def check_kendra(house_num):
    """Kendra (Angular): 1, 4, 7, 10. Pillars of strength."""
    return house_num in [1, 4, 7, 10]

def check_trikona(house_num):
    """Trikona (Trinal): 1, 5, 9. Houses of Dharma/Luck."""
    return house_num in [1, 5, 9]

def check_panapara(house_num):
    """Panapara (Succedent): 2, 5, 8, 11. Accumulation/Stability."""
    return house_num in [2, 5, 8, 11]

def check_apoklima(house_num):
    """Apoklima (Cadent): 3, 6, 9, 12. Decline/Change."""
    return house_num in [3, 6, 9, 12]

def check_dusthana(house_num):
    """Dusthana: 6, 8, 12. Houses of Suffering."""
    return house_num in [6, 8, 12]

def check_trik(house_num):
    """Trik: 6, 8, 12. Same as Dusthana."""
    return house_num in [6, 8, 12]

def check_upachaya(house_num):
    """Upachaya (Growth): 3, 6, 10, 11. Improve with time."""
    return house_num in [3, 6, 10, 11]

def check_trishadaya(house_num):
    """Trishadaya: 3, 6, 11. Houses of Desire/Proclivity to darker nature."""
    return house_num in [3, 6, 11]

def check_maraka(house_num):
    """Maraka (Killer): 2, 7. Houses of death infliction."""
    return house_num in [2, 7]

def check_badhaka(house_num, lagna_sign_idx):
    """
    Badhaka Sthana (Obstruction).
    Depends on Lagna Rashi:
    - Chara (Movable) Lagna -> 11th House
    - Sthira (Fixed) Lagna -> 9th House
    - Dwiswabhava (Dual) Lagna -> 7th House
    """
    if check_chara_rashi(lagna_sign_idx):
        return house_num == 11
    elif check_sthira_rashi(lagna_sign_idx):
        return house_num == 9
    elif check_dwiswabhava_rashi(lagna_sign_idx):
        return house_num == 7
    return False

def check_chara_rashi(sign_idx):
    """Chara (Movable) Signs: Aries, Cancer, Libra, Capricorn (0, 3, 6, 9)"""
    return sign_idx in [0, 3, 6, 9]

check_cardinal = check_chara_rashi # Alias
check_movable = check_chara_rashi # Alias for engine

def check_sthira_rashi(sign_idx):
    """Sthira (Fixed) Signs: Taurus, Leo, Scorpio, Aquarius (1, 4, 7, 10)"""
    return sign_idx in [1, 4, 7, 10]

check_fixed = check_sthira_rashi # Alias

def check_dwiswabhava_rashi(sign_idx):
    """Dwiswabhava (Dual) Signs: Gemini, Virgo, Sagittarius, Pisces (2, 5, 8, 11)"""
    return sign_idx in [2, 5, 8, 11]

check_mutable = check_dwiswabhava_rashi # Alias
check_dual = check_dwiswabhava_rashi # Alias for engine

def check_purushartha(house_num):
    """
    Returns 'Dharma', 'Artha', 'Kama', or 'Moksha'.
    """
    if house_num in [1, 5, 9]: return "Dharma"
    if house_num in [2, 6, 10]: return "Artha"
    if house_num in [3, 7, 11]: return "Kama"
    if house_num in [4, 8, 12]: return "Moksha"
    return None

# -----------------------------------------------------------------------------
# CORE HELPERS
# -----------------------------------------------------------------------------

def get_sign(lon):
    return int(lon / 30) % 12

def get_degree_in_sign(lon):
    return lon % 30

def get_house_num_from_lagna(sign_idx, asc_sign_idx):
    return ((sign_idx - asc_sign_idx) % 12) + 1

def get_sign_lord(sign_idx):
    return SIGN_LORDS.get(sign_idx)

def get_nakshatra(lon):
    """Returns nakshatra index (0-26) for given longitude"""
    return int((lon % 360) / (13 + (20/60)))

def get_nakshatra_lord(lon):
    """Returns the lord of the nakshatra for a given longitude (Nadi)."""
    idx = get_nakshatra(lon)
    if 0 <= idx < 27:
        return NAKSHATRA_LORDS[idx]
    return None

def get_dispositor(planet_name, planets, system="parashari"):
    """
    Get dispositor based on system.
    Parashari: Sign Lord.
    Jaimini: Sign Lord (Aquarius->Rahu/Sat, Scorpio->Ketu/Mars). simplified to Rahu/Ketu preference for now or strength check (TODO).
             For tracing, we often check the sign lord. If node rule applies, Jaimini defines Sc=Key/Mar, Aq=Rah/Sat.
             Current implementation: Use standard sign lord for basic tracing, or system specific.
    Nadi: Nakshatra Lord.
    """
    if planet_name not in planets: return None
    lon = planets[planet_name]
    
    if system == "nadi":
        return get_nakshatra_lord(lon)
        
    if system == "jaimini":
        # Jaimini Co-Lordship Logic (Simplified for tracing)
        # Scorpio (7) -> Ketu usually preferred in some contexts, or Mars.
        # Aquarius (10) -> Rahu usually preferred, or Saturn.
        # For a basic deterministic chain, we might need a tie-breaker (Strength).
        # Without strength calc, we might default to Parashari or specific Node mapping.
        # Let's check typical usage: "Aquarius is owned by Rahu and Saturn".
        sign = get_sign(lon)
        if sign == 7: return "Ketu" # Testing Node preference
        if sign == 10: return "Rahu"
        return get_sign_lord(sign)

    # Default Parashari
    sign = get_sign(lon)
    return get_sign_lord(sign)

def get_planet_dignity(planet, lon):
    """
    Returns: 'Exalted', 'Moolatrikona', 'Own', 'Debilitated', 'Neutral'
    """
    sign = get_sign(lon)
    deg = get_degree_in_sign(lon)
    
    # 1. Exaltation
    ex_sign = EXALTATION_SIGNS.get(planet)
    if ex_sign is not None and sign == ex_sign:
        return "Exalted"
        
    # 2. Debilitation
    deb_sign = DEBILITATION_SIGNS.get(planet)
    if deb_sign is not None and sign == deb_sign:
        return "Debilitated"
        
    # 3. Moolatrikona
    if get_moolatrikona_status(planet, lon):
        return "Moolatrikona"
        
    # 4. Own Sign
    owned = [s for s, l in SIGN_LORDS.items() if l == planet]
    if sign in owned:
        return "Own"
        
    return "Neutral" # TODO: Add Friendly/Enemy based on compound relationships if needed

def is_conjunct(planet1, planet2, planets, orb_deg=None, strict=False):
    """
    Checks if two planets are conjunct.
    orb_deg: Manual float orb
    strict: If True, uses CONJUNCTION_ORB_STRICT (8 deg) instead of Sign match.
    """
    if planet1 not in planets or planet2 not in planets: return False
    
    if strict and orb_deg is None:
        orb_deg = CONJUNCTION_ORB_STRICT
        
    if orb_deg is None:
        return get_sign(planets[planet1]) == get_sign(planets[planet2])
    else:
        diff = abs(normalize(planets[planet1] - planets[planet2]))
        if diff > 180: diff = 360 - diff
        return diff <= orb_deg

def get_aspects_to_house(house_num, asc_sign_idx, planets):
    target_sign = (asc_sign_idx + (house_num - 1)) % 12
    aspecting_planets = []
    for p, lon in planets.items():
        if p not in ASPECT_RULES: continue
        p_sign = get_sign(lon)
        count = ((target_sign - p_sign) % 12) + 1
        if count in ASPECT_RULES[p]:
            aspecting_planets.append(p)
    return aspecting_planets

def get_aspects_to_planet(target_planet, planets):
    if target_planet not in planets: return []
    target_sign = get_sign(planets[target_planet])
    aspecting = []
    for p, lon in planets.items():
        if p == target_planet: continue
        if p not in ASPECT_RULES: continue
        p_sign = get_sign(lon)
        count = ((target_sign - p_sign) % 12) + 1
        if count in ASPECT_RULES[p]:
            aspecting.append(p)
    return aspecting

def has_mutual_aspect(p1_name, p2_name, planets):
    """
    Checks if P1 aspects P2 AND P2 aspects P1.
    Includes standard 7th aspect and special aspects (e.g. Mars 4/8, Sat 3/10, Jup 5/9).
    Example: Saturn in Aries (aspects Capricorn via 10th) AND Mars in Capricorn (aspects Aries via 4th).
    """
    if p1_name not in planets or p2_name not in planets: return False
    
    # Check if P1 aspects P2
    # means P1 should be in the list of planets aspecting P2
    p1_aspects_p2 = p1_name in get_aspects_to_planet(p2_name, planets)
    
    # Check if P2 aspects P1
    p2_aspects_p1 = p2_name in get_aspects_to_planet(p1_name, planets)
    
    return p1_aspects_p2 and p2_aspects_p1

def get_planet_in_house(house_num, asc_sign, planets):
    target_sign = (asc_sign + (house_num - 1)) % 12
    found = []
    for p, lon in planets.items():
        if get_sign(lon) == target_sign:
            found.append(p)
    return found

def get_moolatrikona_status(planet_name, lon):
    """
    Checks if a planet is in its Moolatrikona range.
    Returns True/False.
    """
    if planet_name not in MOOLATRIKONA_RANGES: return False
    
    mt_sign, start, end = MOOLATRIKONA_RANGES[planet_name]
    curr_sign = get_sign(lon)
    curr_deg = get_degree_in_sign(lon)
    
    if curr_sign == mt_sign:
        if start <= curr_deg <= end:
            return True
    return False

def get_functional_nature(planet_name, asc_sign_idx):
    """
    Determine Functional Nature (Benefic/Malefic/Neutral).
    Refined logic using Trishadaya/Kendra/Trikona definitions.
    """
    # 1. Identify Signs owned by Planet
    owned_signs = []
    for sign_idx, lord in SIGN_LORDS.items():
        if lord == planet_name:
            owned_signs.append(sign_idx)
            
    if not owned_signs: return "Neutral" # Nodes
    
    owned_houses = [get_house_num_from_lagna(s, asc_sign_idx) for s in owned_signs]
    
    is_trikona_lord = any(check_trikona(h) for h in owned_houses)
    is_kendra_lord = any(check_kendra(h) for h in owned_houses)
    is_trishadaya_lord = any(check_trishadaya(h) for h in owned_houses)
    is_dusthana_8_12 = any(h in [8, 12] for h in owned_houses)
    
    # 1. Yogakaraka: Rules Kendra AND Trikona (e.g. 9 and 10)
    if is_kendra_lord and is_trikona_lord:
        return "Yogakaraka (Benefic)"
        
    # 2. Trikona Lord: Always Auspicious
    # (Even if owning 8th, Trikona lordship dominates)
    if is_trikona_lord:
        return "Benefic"
        
    # 3. Trishadaya Lords (3, 6, 11): Functional Malefics
    # (Unless they are also Lagna Lord, caught by Trikona check above)
    if is_trishadaya_lord:
        return "Malefic"
        
    # 4. 8th Lord: Malefic unless Trikona/Lagna lord
    if 8 in owned_houses:
        return "Malefic"
        
    # 5. Kendra Lords (Neutrality / Dosha)
    if is_kendra_lord:
        # Natural Benefic -> Malefic (Dosha)
        # Natural Malefic -> Neutral
        is_nat_benefic = planet_name in NATURAL_BENEFICS or planet_name in ["Mercury", "Moon"]
        if is_nat_benefic:
            return "Malefic (Kendradhipati Dosha)"
        else:
            return "Neutral"
            
    # 6. Neutral (2nd or 12th only)
    return "Neutral"

# -----------------------------------------------------------------------------
# ADVANCED UTILS: DISPOSITOR CHAINS
# -----------------------------------------------------------------------------

def get_dispositor_chain(start_planet, planets, system="parashari"):
    """
    Traces the dispositor chain with System Awareness (Parashari, Jaimini, Nadi).
    Returns dict with loop detection.
    """
    chain = [] # List of dicts: {"planet": p, "dignity": d}
    visited_map = {} # planet -> index in chain
    
    curr = start_planet
    
    while True:
        if curr not in planets: 
            return {"type": "Broken", "chain": chain, "final_lord": None, "loop_planets": None}
        
        # Calculate dignity (System specific? Use generic for now)
        curr_lon = planets[curr]
        dignity = get_planet_dignity(curr, curr_lon)
        
        node = {"planet": curr, "dignity": dignity}
        
        # 1. Check Loop (if curr seen before)
        if curr in visited_map:
            # Cycle detected.
            start_index = visited_map[curr]
            # Content of the loop is from start_index to end.
            loop_part_nodes = chain[start_index:]
            loop_planets = [x["planet"] for x in loop_part_nodes]
            
            return {
                "type": "Parivartana" if len(loop_planets) == 2 else "Loop",
                "chain": chain,
                "final_lord": None,
                "loop_planets": loop_planets
            }

        # Add to history
        visited_map[curr] = len(chain)
        chain.append(node)
              
        # 2. Determine next dispositor
        disp = get_dispositor(curr, planets, system=system)
        
        if not disp:
             return {"type": "Broken", "chain": chain, "final_lord": None, "loop_planets": None}
        
        # 3. Check Final Lord (Own Sign Termination)
        # If the dispositor is the planet itself, it terminates here as Final.
        if disp == curr:
            return {
                "type": "Own" if len(chain) == 1 else "Final",
                "chain": chain,
                "final_lord": curr,
                "loop_planets": None
            }
            
        curr = disp

        if len(chain) > 15: # Safety break
            return {"type": "Infinite", "chain": chain, "final_lord": None, "loop_planets": None}

# -----------------------------------------------------------------------------
# MISSING HELPERS FOR FULL COVERAGE
# -----------------------------------------------------------------------------

def get_house_lord(house_num, asc_sign):
    """
    Returns the planet ruling the sign of a specific house.
    """
    target_sign = (asc_sign + house_num - 1) % 12
    return get_sign_lord(target_sign)

def get_rashi_aspects(sign_idx):
    """
    Returns list of signs aspected by the input sign (Jaimini Rashi Drishti).
    """
    return JAIMINI_RASHI_ASPECTS.get(sign_idx, [])

def is_vargottama(planet_name, d1_planets, d9_planets):
    """
    Checks if a planet is Vargottama (Same sign in D1 and D9).
    """
    if planet_name not in d1_planets or planet_name not in d9_planets:
        return False
    
    d1_sign = get_sign(d1_planets[planet_name])
    d9_sign = get_sign(d9_planets[planet_name])
    
    return d1_sign == d9_sign
