# -----------------------------------------------------------------------------
# CONSTANTS & DEFINITIONS
# -----------------------------------------------------------------------------
from astrology.constants import (
    APOKLIMA_HOUSES,
    BPHS_FUNCTIONAL_NATURE,
    CONJUNCTION_ORB_STRICT,
    DEBILITATION_SIGNS,
    DUAL_SIGNS,
    DUSTHANA_HOUSES,
    ENEMY_HOUSES,
    EXALTATION_SIGNS,
    FIXED_SIGNS,
    JAIMINI_RASHI_ASPECTS,
    KENDRA_HOUSES,
    MARAKA_HOUSES,
    MOOLATRIKONA_RANGES,
    MOVABLE_SIGNS,
    NAKSHATRA_LORDS,
    PANAPARA_HOUSES,
    PARASHARA_RELATIONSHIPS,
    RAHU_KETU_DIGNITIES_BPHS,
    SIGN_LORDS,
    TAJIKA_DEEPTAMSHA,
    TAJIKA_SPEED_ORDER,
    TRIKONA_HOUSES,
    TRISHADAYA_HOUSES,
    UPACHAYA_HOUSES,
)
from astrology.core import (
    get_house_num_from_lagna as get_house_num_from_lagna,
)
from astrology.core import (
    get_sign,
    normalize,
)
from astrology.core import (
    get_sign_lon as get_degree_in_sign,
)
from astrology.horoscope.aspects import (
    get_aspects_to_planet,
)
from astrology.zodiac_division import nakshatra_index

# -----------------------------------------------------------------------------
# RESTORED LOGIC FUNCTIONS
# -----------------------------------------------------------------------------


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


def is_enemy_sign(planet, sign_idx, text="BPHS"):
    """
    Check if planet is in an enemy sign (BPHS, planet-centric): the sign is
    an enemy sign when the planet counts the sign lord as its enemy.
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
    if not host_name:
        return False

    # Check if PLANET views HOST as Enemy
    relation = get_planetary_relationship(planet, host_name, system="parashara")
    return relation == "enemy"


def is_enemy_house(house_num):
    return house_num in ENEMY_HOUSES


def check_yoga_condition(planet, sign_idx, house_num, text="BPHS"):
    """
    Helper to check standard negative conditions for Yogas.
    Returns True if condition allows Yoga (NOT in enemy sign/house).
    """
    if is_enemy_sign(planet, sign_idx, text) or is_enemy_house(house_num):
        return False
    return True


def internal_is_node(planet):
    return planet in ["Rahu", "Ketu"]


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
    owned_signs = [s for s, lord in SIGN_LORDS.items() if lord == planet]
    if sign_idx in owned_signs:
        return "own"

    # User Research: Relationship is Host-Centric.
    # A sign is enemy for a planet if the sign's lord (Host) treats the planet (Guest) as enemy.
    # e.g. Moon in Capricorn: Host Saturn treats Guest Moon as Enemy -> Enemy Sign.
    return get_planetary_relationship(sign_lord, planet, system)


# -----------------------------------------------------------------------------
# HOUSE CLASSIFICATIONS (14 TYPES)
# -----------------------------------------------------------------------------


def check_kendra(house_num):
    """Kendra (Angular): 1, 4, 7, 10. Pillars of strength."""
    return house_num in KENDRA_HOUSES


def check_trikona(house_num):
    """Trikona (Trinal): 1, 5, 9. Houses of Dharma/Luck."""
    return house_num in TRIKONA_HOUSES


def check_panapara(house_num):
    """Panapara (Succedent): 2, 5, 8, 11. Accumulation/Stability."""
    return house_num in PANAPARA_HOUSES


def check_apoklima(house_num):
    """Apoklima (Cadent): 3, 6, 9, 12. Decline/Change."""
    return house_num in APOKLIMA_HOUSES


def check_dusthana(house_num):
    """Dusthana: 6, 8, 12. Houses of Suffering."""
    return house_num in DUSTHANA_HOUSES


def check_trik(house_num):
    """Trik: 6, 8, 12. Same as Dusthana."""
    return house_num in DUSTHANA_HOUSES


def check_upachaya(house_num):
    """Upachaya (Growth): 3, 6, 10, 11. Improve with time."""
    return house_num in UPACHAYA_HOUSES


def check_trishadaya(house_num):
    """Trishadaya: 3, 6, 11. Houses of Desire/Proclivity to darker nature."""
    return house_num in TRISHADAYA_HOUSES


def check_maraka(house_num):
    """Maraka (Killer): 2, 7. Houses of death infliction."""
    return house_num in MARAKA_HOUSES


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
    return sign_idx in MOVABLE_SIGNS


check_cardinal = check_chara_rashi  # Alias
check_movable = check_chara_rashi  # Alias for engine


def check_sthira_rashi(sign_idx):
    """Sthira (Fixed) Signs: Taurus, Leo, Scorpio, Aquarius (1, 4, 7, 10)"""
    return sign_idx in FIXED_SIGNS


check_fixed = check_sthira_rashi  # Alias


def check_dwiswabhava_rashi(sign_idx):
    """Dwiswabhava (Dual) Signs: Gemini, Virgo, Sagittarius, Pisces (2, 5, 8, 11)"""
    return sign_idx in DUAL_SIGNS


check_mutable = check_dwiswabhava_rashi  # Alias
check_dual = check_dwiswabhava_rashi  # Alias for engine


def check_purushartha(house_num):
    """
    Returns 'Dharma', 'Artha', 'Kama', or 'Moksha'.
    """
    if house_num in [1, 5, 9]:
        return "Dharma"
    if house_num in [2, 6, 10]:
        return "Artha"
    if house_num in [3, 7, 11]:
        return "Kama"
    if house_num in [4, 8, 12]:
        return "Moksha"
    return None


# -----------------------------------------------------------------------------
# CORE HELPERS
# -----------------------------------------------------------------------------

# (normalize, get_sign, get_degree_in_sign, get_house_num_from_lagna imported from astrology.core)


def get_sign_lord(sign_idx):
    return SIGN_LORDS.get(sign_idx)


def get_nakshatra(lon):
    """Returns nakshatra index (0-26) for given longitude"""
    return nakshatra_index(lon)


def get_nakshatra_lord(lon):
    """Returns the lord of the nakshatra for a given longitude (Nadi)."""
    idx = get_nakshatra(lon)
    if 0 <= idx < 27:
        return NAKSHATRA_LORDS[idx]
    return None


def get_dispositor(planet_name, planets, system="parashari"):
    """
    Get dispositor based on system.

    Parashari: Sign Lord (standard rulership).

    Jaimini: Sign Lord with dual-lordship resolution for Scorpio and Aquarius.
             Scorpio: Mars vs Ketu (resolved by strength).
             Aquarius: Saturn vs Rahu (resolved by strength).
             Resolution uses BPHS Ch 46 method: occupancy, planetary count, degrees.

    Nadi: Nakshatra Lord.
    """
    if planet_name not in planets:
        return None
    lon = planets[planet_name]

    if system == "nadi":
        return get_nakshatra_lord(lon)

    if system == "jaimini":
        # Jaimini Co-Lordship Logic (BPHS Ch 46 / Jaimini Sutras)
        sign = get_sign(lon)

        # Helper to get sign strength (number of planets in sign)
        def get_sign_occupancy_count(target_sign, all_planets):
            count = 0
            for _p, p_lon in all_planets.items():
                if get_sign(p_lon) == target_sign:
                    count += 1
            return count

        def resolve_lord(p1, p2, sign_idx, all_planets):
            # 1. Occupancy: If one is in the sign itself, it is stronger
            s1 = get_sign(all_planets.get(p1, 0))
            s2 = get_sign(all_planets.get(p2, 0))

            if s1 == sign_idx and s2 != sign_idx:
                return p1
            if s2 == sign_idx and s1 != sign_idx:
                return p2

            # 2. Number of Planets: Lord in sign with more planets is stronger
            count1 = get_sign_occupancy_count(s1, all_planets)
            count2 = get_sign_occupancy_count(s2, all_planets)
            if count1 > count2:
                return p1
            if count2 > count1:
                return p2

            # 3. Degrees: Higher degree planet wins (Standard Jaimini)
            d1 = all_planets.get(p1, 0) % 30
            d2 = all_planets.get(p2, 0) % 30

            # Note: For Nodes, Jaimini sometimes counts degrees from end of sign (30-deg)
            # but degree dominance usually uses absolute sign distance.
            return p1 if d1 >= d2 else p2

        if sign == 7:  # Scorpio (Mars vs Ketu)
            return resolve_lord("Mars", "Ketu", 7, planets)

        if sign == 10:  # Aquarius (Saturn vs Rahu)
            return resolve_lord("Saturn", "Rahu", 10, planets)

        return get_sign_lord(sign)

    # Default Parashari
    sign = get_sign(lon)
    return get_sign_lord(sign)


def get_planet_dignity(planet, lon, is_retro=False):
    """Sign dignity: Exalted, Moolatrikona, Own, Debilitated, Friend, Enemy, Neutral.

    Retrograde motion is cheshta, not a change of sign dignity. Callers that
    want the Phaladeepika strength bonus read is_retro separately.
    """
    del is_retro
    sign = get_sign(lon)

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
    owned = [s for s, lord in SIGN_LORDS.items() if lord == planet]
    if sign in owned:
        return "Own"

    # 5. Relationship (Friend/Enemy/Neutral)
    rel = get_sign_relationship_for_planet(planet, sign)
    if rel == "friend":
        return "Friend"
    if rel == "enemy":
        return "Enemy"

    return "Neutral"


def is_conjunct(planet1, planet2, planets, orb_deg=None, strict=False):
    """
    Checks if two planets are conjunct.
    orb_deg: Manual float orb
    strict: If True, uses CONJUNCTION_ORB_STRICT (8 deg) instead of Sign match.
    """
    if planet1 not in planets or planet2 not in planets:
        return False

    if strict and orb_deg is None:
        orb_deg = CONJUNCTION_ORB_STRICT

    if orb_deg is None:
        return get_sign(planets[planet1]) == get_sign(planets[planet2])
    else:
        diff = abs(normalize(planets[planet1] - planets[planet2]))
        if diff > 180:
            diff = 360 - diff
        return diff <= orb_deg


# -----------------------------------------------------------------------------
# CORE HELPERS
# -----------------------------------------------------------------------------

# (normalize, get_sign, get_degree_in_sign, get_house_num_from_lagna imported from astrology.core)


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
    if planet_name not in MOOLATRIKONA_RANGES:
        return False

    mt_sign, start, end = MOOLATRIKONA_RANGES[planet_name]
    curr_sign = get_sign(lon)
    curr_deg = get_degree_in_sign(lon)

    if curr_sign == mt_sign:
        if start <= curr_deg <= end:
            return True
    return False


def get_functional_nature(planet_name: str, asc_sign_idx: int) -> str:
    """
    Determine Functional Nature exactly as defined in BPHS Chapter 34.
    Nodes are considered Neutral directly, yielding results based on placement.
    """
    if planet_name in ["Rahu", "Ketu"]:
        return "Neutral"

    nature = BPHS_FUNCTIONAL_NATURE.get(asc_sign_idx, {}).get(planet_name, "Neutral")
    return nature


# -----------------------------------------------------------------------------
# ADVANCED UTILS: DISPOSITOR CHAINS
# -----------------------------------------------------------------------------


def get_dispositor_chain(start_planet, planets, system="parashari"):
    """
    Traces the dispositor chain with System Awareness (Parashari, Jaimini, Nadi).
    Returns dict with loop detection.
    """
    chain = []  # List of dicts: {"planet": p, "dignity": d}
    visited_map = {}  # planet -> index in chain

    curr = start_planet

    while True:
        if curr not in planets:
            return {
                "type": "Broken",
                "chain": chain,
                "final_lord": None,
                "loop_planets": None,
            }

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
                "loop_planets": loop_planets,
            }

        # Add to history
        visited_map[curr] = len(chain)
        chain.append(node)

        # 2. Determine next dispositor
        disp = get_dispositor(curr, planets, system=system)

        if not disp:
            return {
                "type": "Broken",
                "chain": chain,
                "final_lord": None,
                "loop_planets": None,
            }

        # 3. Check Final Lord (Own Sign Termination)
        # If the dispositor is the planet itself, it terminates here as Final.
        if disp == curr:
            return {
                "type": "Own" if len(chain) == 1 else "Final",
                "chain": chain,
                "final_lord": curr,
                "loop_planets": None,
            }

        curr = disp

        if len(chain) > 15:  # Safety break
            return {
                "type": "Infinite",
                "chain": chain,
                "final_lord": None,
                "loop_planets": None,
            }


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


def get_navamsa_sign(lon):
    """
    Returns the Navamsa sign index (0-11).
    """
    from astrology.horoscope.divisional import divisional

    s, _ = divisional(lon, 9)
    return int(s)


check_conjunction = is_conjunct


def check_aspect_by_planet(
    source_planet, planets_source, target_planet, planets_target
):
    """
    Checks if source_planet aspects target_planet.
    """
    # Use planets_source for both if they are the same context
    aspecting_list = get_aspects_to_planet(target_planet, planets_source)
    return source_planet in aspecting_list


# -----------------------------------------------------------------------------
# NADI / BHRIGU SPECIFIC HELPERS
# -----------------------------------------------------------------------------


def check_nadi_trine_connection(planet1, planet2, planets):
    """
    Checks if two planets are connected via Nadi Trines (1-5-9).
    In Nadi, planets in the same Element (Fire/Earth/Air/Water) are considered connected.
    Signs 1, 5, 9 from a sign are always the same element.
    """
    if planet1 not in planets or planet2 not in planets:
        return False

    s1 = get_sign(planets[planet1])
    s2 = get_sign(planets[planet2])

    # Check if they are in the same Trine group
    # 0,4,8 (Fire); 1,5,9 (Earth); 2,6,10 (Air); 3,7,11 (Water)
    return (s1 % 4) == (s2 % 4)


def check_nadi_opposition(planet1, planet2, planets):
    """
    Checks if two planets are in Opposition (1-7 axis).
    """
    if planet1 not in planets or planet2 not in planets:
        return False

    s1 = get_sign(planets[planet1])
    s2 = get_sign(planets[planet2])

    # Opposition means 7th sign interaction
    return (s1 - s2) % 12 == 6


# -----------------------------------------------------------------------------
# TAJIKA / VARSHAPHALA SPECIFIC HELPERS
# -----------------------------------------------------------------------------


def get_tajika_aspect(lon1, lon2):
    """
    Returns the Tajika aspect type ('Friendly', 'Hostile', 'Neutral')
    based on the geometric relationship between two longitudes.
    """
    s1 = int(lon1 // 30)
    s2 = int(lon2 // 30)

    # Calculate house distance (1-based)
    # distance = (s2 - s1) % 12 + 1
    # Actually Tajika looks at the angular relation.
    # Count from s1 to s2 (inclusive? usually it's mutual).
    # Distance forward:
    dist = (s2 - s1) % 12 + 1

    # Friendly: 5, 9, 3, 11
    # Hostile: 1, 7, 4, 10
    # Neutral: 2, 12, 6, 8

    if dist == 1:
        return "Conjunction"
    if dist in [5, 9, 3, 11]:
        return "Friendly"
    elif dist in [7, 4, 10]:
        return "Hostile"
    elif dist in [2, 12, 6, 8]:
        return "Neutral"
    return "Neutral"


def check_tajika_orb(p1_name, p1_lon, p2_name, p2_lon):
    """
    Checks if two planets are within the Tajika Deeptamsha (mean orb).
    Returns (True/False, orb_diff).
    """
    orb1 = TAJIKA_DEEPTAMSHA.get(p1_name, 0.0)
    orb2 = TAJIKA_DEEPTAMSHA.get(p2_name, 0.0)
    mean_orb = (orb1 + orb2) / 2.0

    # Calculate shortest angular distance
    diff = abs(p1_lon - p2_lon)
    if diff > 180:
        diff = 360 - diff

    return diff <= mean_orb, diff


def check_tajika_orb_diff(p1_name, p2_name, deg_diff):
    """
    Checks if degree difference is within Tajika Deeptamsha.
    """
    orb1 = TAJIKA_DEEPTAMSHA.get(p1_name, 0.0)
    orb2 = TAJIKA_DEEPTAMSHA.get(p2_name, 0.0)
    mean_orb = (orb1 + orb2) / 2.0
    return deg_diff <= mean_orb, mean_orb


def get_faster_planet(p1, p2):
    """
    Returns the faster planet name based on standard speed order.
    Mo > Me > Ve > Su > Ma > Ju > Sa
    """
    try:
        idx1 = TAJIKA_SPEED_ORDER.index(p1)
        idx2 = TAJIKA_SPEED_ORDER.index(p2)
        return p1 if idx1 < idx2 else p2
    except ValueError:
        return p1  # Default if one is Node/Unknown


def check_ithasala(p1, p2, planets_lon):
    """
    Checks for Ithasala Yoga (Application).
    """
    lon1 = planets_lon.get(p1)
    lon2 = planets_lon.get(p2)

    if lon1 is None or lon2 is None:
        return False, None

    faster = get_faster_planet(p1, p2)
    slower = p2 if faster == p1 else p1

    f_lon = lon1 if faster == p1 else lon2
    s_lon = lon2 if faster == p1 else lon1

    # 1. Check Aspect
    aspect = get_tajika_aspect(f_lon, s_lon)
    if aspect == "Neutral":
        return False, None

    # 2. Calculate Degree Difference
    f_deg = f_lon % 30
    s_deg = s_lon % 30

    # Check Wrapping?
    # Usually: abs(f_deg - s_deg).
    # But for Ithasala: Fast < Slow.
    # So we strictly look at f_deg < s_deg.
    if f_deg >= s_deg:
        return False, None

    diff = s_deg - f_deg

    # 3. Check Orb
    in_orb, _ = check_tajika_orb_diff(faster, slower, diff)

    if in_orb:
        return True, aspect

    return False, None


def check_eshapha(p1, p2, planets_lon):
    """
    Checks for Isharafa/Eshapha (Separation).
    Condition: Within Orb, but Fast > Slow.
    """
    lon1 = planets_lon.get(p1)
    lon2 = planets_lon.get(p2)

    if lon1 is None or lon2 is None:
        return False, None

    faster = get_faster_planet(p1, p2)
    slower = p2 if faster == p1 else p1

    f_lon = lon1 if faster == p1 else lon2
    s_lon = lon2 if faster == p1 else lon1

    # 1. Check Aspect
    aspect = get_tajika_aspect(f_lon, s_lon)
    if aspect == "Neutral":
        return False, None

    # 2. Check Degree Relation
    f_deg = f_lon % 30
    s_deg = s_lon % 30

    # Separation: Fast > Slow
    if f_deg <= s_deg:
        return False, None

    diff = f_deg - s_deg

    # 3. Check Orb
    in_orb, _ = check_tajika_orb_diff(faster, slower, diff)

    if in_orb:
        return True, aspect

    return False, None


# -----------------------------------------------------------------------------
# PANCHANGA & ELECTIONAL UTILS (Ported 1:1)
# -----------------------------------------------------------------------------
from typing import Any


def calculate_transit_moorthy(nak_name: str) -> dict[str, Any]:
    """Moorthy classification for transits."""
    from astrology.enums import Nakshatra

    normalized = nak_name.replace(" ", "").lower()
    nak_num = 1
    for nak in Nakshatra:
        if nak.name.lower() == normalized:
            nak_num = int(nak) + 1
            break
    mapping = {
        1: ("Suvarna", "Excellent", 4),
        2: ("Rajata", "Good", 3),
        3: ("Tamra", "Mixed", 2),
        0: ("Lauha", "Challenging", 1),
    }
    name, qual, score = mapping[nak_num % 4]
    return {"moorthy": name, "quality": qual, "score": score}


def calculate_panchaka_dosha(
    tithi: int, vara: int, nak: int, lagna: int
) -> dict[str, Any]:
    """Panchaka validation logic."""
    from astrology.panchanga.electional_evaluator import ElectionalEvaluator

    v_num = vara + 1
    total = tithi + v_num + nak + lagna
    remainder = total % 9
    info = ElectionalEvaluator.PANCHAKA_TYPES[remainder]
    has_dosha = remainder in [1, 2, 4, 6, 8]
    return {
        "sum": total,
        "remainder": remainder,
        "panchaka_name": info["name"],
        "has_dosha": has_dosha,
        "is_panchaka_rahita": not has_dosha,
        "severity": info["severity"],
    }


def calculate_dagdha_tithi(tithi_num: int, moon_sign_idx: int) -> dict[str, Any]:
    from astrology.panchanga.electional_evaluator import ElectionalEvaluator

    is_dagdha = tithi_num in ElectionalEvaluator.DAGDHA_TITHI_MAP.get(moon_sign_idx, [])
    return {
        "is_dagdha": is_dagdha,
        "has_dosha": is_dagdha,
        "severity": "high" if is_dagdha else "none",
    }


def calculate_bhadra_status(moon_sign_idx: int) -> dict[str, Any]:
    from astrology.panchanga.electional_evaluator import ElectionalEvaluator

    abode = "unknown"
    if moon_sign_idx in ElectionalEvaluator.BHADRA_ABODES["earth"]:
        abode = "Earth"
    elif moon_sign_idx in ElectionalEvaluator.BHADRA_ABODES["heaven"]:
        abode = "Heaven"
    elif moon_sign_idx in ElectionalEvaluator.BHADRA_ABODES["underworld"]:
        abode = "Underworld"
    return {"abode_name": abode, "is_auspicious": abode != "Earth"}


def determine_viddha_tithi(
    t_num: int,
    start_jd: float,
    end_jd: float,
    sr1: float,
    sr2: float,
    prev_end_jd: float,
) -> dict[str, Any]:
    """Logic for Shuddha/Viddha/Kshaya Tithi resolution."""
    at_sr1 = start_jd <= sr1 < end_jd
    at_sr2 = start_jd <= sr2 < end_jd
    pierced = prev_end_jd > sr1
    if at_sr1 and not pierced:
        status, obs_jd = "Shuddha", sr1
    elif at_sr1:
        status, obs_jd = "Viddha", (sr2 if at_sr2 else sr1)
    elif at_sr2:
        status, obs_jd = "Shuddha", sr2
    else:
        status, obs_jd = "Kshaya", sr2
    return {"status": status, "observance_jd": obs_jd}


def determine_ekadashi(
    e_start: float,
    e_end: float,
    d_end: float,
    dv_start: float,
    sr: float,
    nsr: float,
    tradition: str = "Vaishnava",
    previous_sunrise_jd: float | None = None,
    dvadashi_end_jd: float | None = None,
    third_sunrise_jd: float | None = None,
    dashami_start_jd: float | None = None,
    following_paksha_end_vriddhi: bool | None = None,
) -> dict[str, Any]:
    """Resolves Ekadashi fasting day based on tradition and Vedha."""
    from astrology.panchanga.kala_nirnaya import KalaNirnayaEngine

    arunodaya_ghatikas = KalaNirnayaEngine.ARUNODAYA_GHATIKAS
    arunodaya_minutes = arunodaya_ghatikas * KalaNirnayaEngine.GHATI_IN_MINUTES
    arun = sr - (arunodaya_minutes / 1440.0)
    previous_sunrise = (
        previous_sunrise_jd if previous_sunrise_jd is not None else sr - 1.0
    )
    dashami_vedha_threshold_jd = previous_sunrise + (
        KalaNirnayaEngine.DASHAMI_VEDHA_THRESHOLD_MINUTES_FROM_PREVIOUS_SUNRISE / 1440.0
    )

    at_sr = e_start <= sr < e_end
    at_nsr = e_start <= nsr < e_end
    at_previous_sr = (
        previous_sunrise_jd is not None and e_start <= previous_sunrise_jd < e_end
    )
    dash_at_sr = d_end > sr
    dash_at_arun = d_end > arun
    dash_at_previous_sr = (
        dashami_start_jd is not None
        and previous_sunrise_jd is not None
        and dashami_start_jd <= previous_sunrise_jd < d_end
    )
    dashami_kshaya = (
        dashami_start_jd is not None
        and previous_sunrise_jd is not None
        and not dash_at_previous_sr
        and not dash_at_sr
    )
    ekadashi_vriddhi = at_sr and at_nsr
    ekadashi_kshaya = (not at_sr) and (not at_nsr)
    if third_sunrise_jd is None:
        third_sunrise_jd = nsr + max(0.0, nsr - sr)
    dvadashi_at_next_sr = (
        dvadashi_end_jd is not None and dv_start <= nsr < dvadashi_end_jd
    )
    dvadashi_at_third_sr = (
        dvadashi_end_jd is not None and dv_start <= third_sunrise_jd < dvadashi_end_jd
    )
    dvadashi_vriddhi = dvadashi_at_next_sr and dvadashi_at_third_sr
    dvadashi_kshaya = (
        dvadashi_end_jd is not None
        and not dvadashi_at_next_sr
        and not dvadashi_at_third_sr
    )
    result = {
        "tradition": tradition,
        "ekadashi_start_jd": e_start,
        "ekadashi_end_jd": e_end,
        "dashami_end_jd": d_end,
        "sunrise_jd": sr,
        "arunodaya_jd": arun,
        "arunodaya_ghatikas": arunodaya_ghatikas,
        "arunodaya_minutes": arunodaya_minutes,
        "arunodaya_basis": "fixed_ghati_elapsed_before_dynamic_local_sunrise",
        "fixed_ghati_minutes": KalaNirnayaEngine.GHATI_IN_MINUTES,
        "dashami_vedha_threshold_jd": dashami_vedha_threshold_jd,
        "dashami_vedha_threshold_ghatikas_from_previous_sunrise": (
            KalaNirnayaEngine.DASHAMI_VEDHA_THRESHOLD_GHATIKAS_FROM_PREVIOUS_SUNRISE
        ),
        "dashami_vedha_threshold_basis": (
            "fixed_ghati_elapsed_from_previous_sunrise"
            if previous_sunrise_jd is not None
            else "fixed_ghati_elapsed_before_sunrise"
        ),
        "status": "",
        "fasting_day": "",
        "ekadashi_at_sunrise": at_sr,
        "ekadashi_at_next_sunrise": at_nsr,
        "ekadashi_at_previous_sunrise": at_previous_sr,
        "dashami_at_sunrise": dash_at_sr,
        "dashami_at_arunodaya": dash_at_arun,
        "dashami_start_jd": dashami_start_jd,
        "dashami_at_previous_sunrise": dash_at_previous_sr,
        "is_dashami_kshaya": dashami_kshaya,
        "is_ekadashi_vriddhi": ekadashi_vriddhi,
        "is_ekadashi_kshaya": ekadashi_kshaya,
        "dvadashi_end_jd": dvadashi_end_jd,
        "third_sunrise_jd": third_sunrise_jd,
        "dvadashi_at_next_sunrise": dvadashi_at_next_sr,
        "dvadashi_at_third_sunrise": dvadashi_at_third_sr,
        "is_dvadashi_vriddhi": dvadashi_vriddhi,
        "is_dvadashi_kshaya": dvadashi_kshaya,
        "is_following_paksha_end_vriddhi": bool(following_paksha_end_vriddhi),
    }

    if tradition == "Vaishnava":
        dashami_pierces_nirnay_vedha = d_end > dashami_vedha_threshold_jd
        result["dashami_pierces_nirnay_vedha"] = dashami_pierces_nirnay_vedha
        if at_previous_sr and at_sr:
            result.update(
                {
                    "status": "Vriddhi_Ekadashi",
                    "case_key": "vaishnava_satsangijivan_ekadashi_vriddhi_second_day",
                    "fasting_day": "Today",
                }
            )
        elif ekadashi_vriddhi and dvadashi_kshaya:
            result.update(
                {
                    "status": "Vriddhi_Ekadashi_Dvadashi_Kshaya",
                    "case_key": "vaishnava_satsangijivan_ekadashi_vriddhi_dwadashi_kshaya",
                    "fasting_day": "Tomorrow",
                }
            )
        elif ekadashi_vriddhi:
            result.update(
                {
                    "status": "Vriddhi_Ekadashi",
                    "case_key": "vaishnava_satsangijivan_ekadashi_vriddhi_second_day",
                    "fasting_day": "Tomorrow",
                }
            )
        elif following_paksha_end_vriddhi:
            result.update(
                {
                    "status": "Pakshavarddhini_Mahadvadashi",
                    "case_key": "vaishnava_pakshavarddhini_mahadvadashi",
                    "fasting_day": "Tomorrow_Mahadvadashi",
                }
            )
        elif dashami_pierces_nirnay_vedha:
            result.update(
                {
                    "status": "Viddha_Ekadashi",
                    "case_key": "vaishnava_dashami_55_ghati_vedha",
                    "fasting_day": "Tomorrow_Mahadvadashi",
                }
            )
        elif dvadashi_kshaya:
            result.update(
                {
                    "status": "Trisparsha_Mahadvadashi",
                    "case_key": "vaishnava_trisparsha_dwadashi_kshaya",
                    "fasting_day": "Today",
                }
            )
        elif dashami_kshaya:
            result.update(
                {
                    "status": "Dashami_Kshaya",
                    "case_key": "vaishnava_satsangijivan_dashami_kshaya_mahadvadashi",
                    "fasting_day": "Tomorrow_Mahadvadashi",
                }
            )
        elif ekadashi_kshaya:
            result.update(
                {
                    "status": "Kshaya_Ekadashi",
                    "case_key": "vaishnava_kshaya_mahadvadashi",
                    "fasting_day": "Tomorrow_Mahadvadashi",
                }
            )
        elif dvadashi_vriddhi:
            result.update(
                {
                    "status": "Dvadashi_Vriddhi_Mahadvadashi",
                    "case_key": "vaishnava_satsangijivan_dwadashi_vriddhi_mahadvadashi",
                    "fasting_day": "Tomorrow_Mahadvadashi",
                    "capable_devotee_fast_option": "Today_And_Tomorrow",
                    "primary_fast_day": "Tomorrow_Mahadvadashi",
                }
            )
        elif at_sr and not dashami_pierces_nirnay_vedha:
            result.update(
                {
                    "status": "Shuddha_Ekadashi",
                    "case_key": "vaishnava_shuddha_clean",
                    "fasting_day": "Today",
                }
            )
        elif at_nsr:
            result.update(
                {
                    "status": "Ekadashi_Next_Day",
                    "case_key": "vaishnava_ekadashi_next_sunrise",
                    "fasting_day": "Tomorrow",
                }
            )
        else:
            result.update(
                {
                    "status": "Unmillani_Mahadvadashi",
                    "case_key": "vaishnava_unmillani_mahadvadashi",
                    "fasting_day": "Tomorrow_Mahadvadashi",
                }
            )
        return result

    if ekadashi_vriddhi and not dash_at_sr:
        result.update(
            {
                "status": "Vriddhi_Ekadashi",
                "case_key": "smarta_vriddhi_first_day",
                "fasting_day": "Today",
            }
        )
    elif at_sr and not dash_at_sr:
        result.update(
            {
                "status": "Shuddha_Ekadashi",
                "case_key": "smarta_shuddha_arunodaya_dashami_tolerated"
                if dash_at_arun
                else "smarta_shuddha_clean",
                "fasting_day": "Today",
            }
        )
    elif at_sr:
        result.update(
            {
                "status": "Viddha_Ekadashi",
                "case_key": "smarta_dashami_at_sunrise_rejected",
                "fasting_day": "Tomorrow",
            }
        )
    else:
        result.update(
            {
                "status": "Ekadashi_Next_Day",
                "case_key": "smarta_kshaya_next_day"
                if ekadashi_kshaya
                else "smarta_ekadashi_next_sunrise",
                "fasting_day": "Tomorrow",
            }
        )
    return result


def calculate_punya_kaal(
    name: str, s_jd: float, sr: float, ss: float
) -> dict[str, Any]:
    """Sankranti Punya Kaal windows."""
    from astrology.panchanga.kala_nirnaya import KalaNirnayaEngine

    cfg = KalaNirnayaEngine.SANKRANTI_PUNYA_KAAL.get(
        name, {"before": 7, "after": 7, "type": "Punya_Kaal"}
    )
    start, end = (
        s_jd - (cfg["before"] * 24.0 / 1440.0),
        s_jd + (cfg["after"] * 24.0 / 1440.0),
    )
    if not (sr <= s_jd <= ss):
        if s_jd < sr:
            start, end = (
                s_jd - (cfg["before"] * 24.0 / 1440.0),
                sr + (cfg["after"] * 24.0 / 1440.0),
            )
        else:
            start, end = (
                s_jd - (cfg["before"] * 24.0 / 1440.0),
                (sr + 1.0) + (cfg["after"] * 24.0 / 1440.0),
            )
    return {"start_jd": start, "end_jd": end, "type": cfg["type"]}


def calculate_abhijit_cancellation(
    sunrise: float, sunset: float, vara_num: int, current_time: float
) -> dict[str, Any]:
    day_dur = (sunset - sunrise) * 3600.0
    muhurta_dur = day_dur / 15.0
    start = sunrise + (7 * muhurta_dur / 3600.0)
    end = start + (muhurta_dur / 3600.0)
    is_in = start <= current_time < end
    is_wed = vara_num == 3
    has_power = is_in and not is_wed
    return {
        "is_in_abhijit": is_in,
        "is_wednesday": is_wed,
        "has_cancellation_power": has_power,
        "abhijit_start": start,
        "abhijit_end": end,
    }
