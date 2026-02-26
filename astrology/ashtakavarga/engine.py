from astrology.core import normalize, get_sign


def get_house_from_source(target_sign, source_sign):
    """
    Returns 1-based house number of target_sign relative to source_sign.
    Example: Target Aries (0) from Source Aries (0) is House 1.
    Target Taurus (1) from Source Aries (0) is House 2.
    """
    return ((target_sign - source_sign) % 12) + 1


# -----------------------------------------------------------------------------
# ASHTAKAVARGA BINDU TABLES (BPHS Basis)
# Signs (Houses) from the Reference Planet where a dot (Bindu/Point) is contributed.
# -----------------------------------------------------------------------------

# Format: "SourcePlanet": [List of Houses from SourcePlanet]
from astrology.constants import BAV_POINTS, RASHI_GUNAKARAS, GRAHA_GUNAKARAS

# -----------------------------------------------------------------------------
# CORE FUNCTIONS
# -----------------------------------------------------------------------------


def calculate_bav(planet_name, planets, asc_lon):
    """
    Calculates the Bhinnashtakavarga (BAV) for a single planet.

    Args:
        planet_name (str): The planet for whom BAV is calculated (e.g., "Sun").
        planets (dict): Dictionary of planet longitudes {name: lon}.
        asc_lon (float): Ascendant longitude.

    Returns:
        listMap: A dictionary {sign_index (0-11): points (int)}.
                 (Points will likely compute to 0-8 max per sign).
    """
    if planet_name not in BAV_POINTS:
        return {}

    # Initialize 12 signs with 0 points
    bav_sign_counts = {i: 0 for i in range(12)}

    contributions = BAV_POINTS[planet_name]

    # Iterate through each source planet (Sun, Moon, ..., Saturn, Ascendant)
    # The Ascendant is treated as a source here.

    sources = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Ascendant",
    ]

    for source in sources:
        if source == "Ascendant":
            source_lon = asc_lon
        else:
            source_lon = planets.get(source)

        if source_lon is None:
            continue

        source_sign = get_sign(source_lon)
        benefic_places = contributions.get(source, [])

        # Add a point to each sign corresponding to the benefic house from source
        for house_num in benefic_places:
            # House 1 is source_sign itself.
            # House N is (source_sign + N - 1) % 12
            target_sign = (source_sign + house_num - 1) % 12
            bav_sign_counts[target_sign] += 1

    return bav_sign_counts


def calculate_sav(planets, asc_lon):
    """
    Calculates the Sarvashtakavarga (SAV) - The sum of all BAVs.

    Returns:
        dict: {sign_index: total_points}
        dict: {planet_name: bav_dict} (All BAVs details)
    """
    sav_counts = {i: 0 for i in range(12)}
    all_bavs = {}

    # Standard 7 planets for Ashtakavarga
    bav_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

    for p in bav_planets:
        bav = calculate_bav(p, planets, asc_lon)
        all_bavs[p] = bav

        for sign_idx, points in bav.items():
            sav_counts[sign_idx] += points

    return sav_counts, all_bavs


def get_kakshya_lord(sign_deg):
    """
    Returns the Kakshya lord for a given degree in a sign.
    Each sign (30 deg) is divided into 8 Kakshyas (3 deg 45 min each).
    Order: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, Ascendant.
    (Note: Ascendant is strictly not a planet but a point, treated as lord here)
    """
    kakshya_span = 3.75  # 3 deg 45 min
    idx = int(sign_deg / kakshya_span)
    if idx > 7:
        idx = 7  # Cap at 8th

    # Standard order of Kakshya Lords (Slowest to Fastest)
    lords = [
        "Saturn",
        "Jupiter",
        "Mars",
        "Sun",
        "Venus",
        "Mercury",
        "Moon",
        "Ascendant",
    ]
    return lords[idx]


def calculate_prastara_ashtakavarga(planet_name, planets, asc_lon):
    """
    Generate full Prastara Ashtakavarga (PAV) grid for a specific planet.
    Maps exactly which Kakshya Lord contributes a bindu in which of the 12 signs.

    A sign is divided into 8 Kakshyas (3°45' each), ruled in order:
    Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, Ascendant.

    Returns:
        dict: A comprehensive layout representing the 8x12 grid.
              { "kakshya_lord": { sign_index (0-11): 0 or 1 } }
    """
    from astrology.constants import BAV_POINTS

    if planet_name not in BAV_POINTS:
        return {}

    pav_grid = {}

    # The strict sequence of Kakshya Lords (Slowest to Fastest + Ascendant)
    kakshya_sequence = [
        "Saturn",
        "Jupiter",
        "Mars",
        "Sun",
        "Venus",
        "Mercury",
        "Moon",
        "Ascendant",
    ]

    # Initialize the 8x12 grid with 0s
    for lord in kakshya_sequence:
        pav_grid[lord] = {i: 0 for i in range(12)}

    contributions = BAV_POINTS[planet_name]

    # Iterate through all 8 sources (planets + Ascendant)
    for source in kakshya_sequence:
        if source == "Ascendant":
            source_lon = asc_lon
        else:
            source_lon = planets.get(source)

        if source_lon is None:
            continue

        source_sign = get_sign(source_lon)
        benefic_places = contributions.get(source, [])

        # Add 1 bindu to the target signs in the SPECIFIC ROW of the source (who acts as Kakshya lord)
        for house_num in benefic_places:
            target_sign = (source_sign + house_num - 1) % 12
            pav_grid[source][target_sign] = 1

    # Add Total row
    total_row = {i: 0 for i in range(12)}
    for source in kakshya_sequence:
        for sign_idx in range(12):
            total_row[sign_idx] += pav_grid[source][sign_idx]

    return {
        "planet": planet_name,
        "kakshya_sequence": kakshya_sequence,
        "kakshya_span_degrees": 3.75,
        "grid": pav_grid,
        "totals": total_row,
    }


# -----------------------------------------------------------------------------
# REDUCTIONS (SHODHANA) & PINDA
# -----------------------------------------------------------------------------


def perform_trikona_shodhana(bav_counts):
    """
    Trikona Shodhana (Triangular Reduction).
    Groups:
    - Fire: Aries, Leo, Sag (0, 4, 8)
    - Earth: Tau, Vir, Cap (1, 5, 9)
    - Air: Gem, Lib, Aqu (2, 6, 10)
    - Water: Can, Sco, Pis (3, 7, 11)

    Rule:
    - Find min points in the triad.
    - Subtract min from all three.
    - If one has 0, no reduction in that triad?
      Wait, standard BPHS: "If one has 0, no reduction"?
      Correction: If one is 0, the subtrahend is 0, so no change.
      Wait, "If at least one is zero, leave them as is" vs "Subtract Min".
      If Min is 0, subtraction does nothing. So logic holds.
      BUT check exception: "If all equal, make all zero".
    """
    new_counts = bav_counts.copy()

    triads = [
        [0, 4, 8],  # Fire
        [1, 5, 9],  # Earth
        [2, 6, 10],  # Air
        [3, 7, 11],  # Water
    ]

    for triad in triads:
        vals = [new_counts[s] for s in triad]

        # Exception: If all equal -> All become 0
        # (Unless all are 0, which stays 0)
        if vals[0] == vals[1] == vals[2]:
            for s in triad:
                new_counts[s] = 0
            continue

        # Standard: Subtract Min
        min_val = min(vals)
        for s in triad:
            new_counts[s] = new_counts[s] - min_val

    return new_counts


def perform_ekadhipatya_shodhana(bav_counts, planets):
    """
    Ekadhipatya Shodhana (Dual Lordship Reduction).
    Performed AFTER Trikona Shodhana.
    Applies to Mars, Mer, Jup, Ven, Sat. (Sun/Moon ignored).
    """
    new_counts = bav_counts.copy()

    # Map signs to occupants
    # We need to know if a sign is occupied by ANY planet (excluding R/K usually? BPHS says "Occupied by Grahas")
    # Usually standard 7 planets count as occupants.

    signs_occupied = {i: False for i in range(12)}
    for p_name, lon in planets.items():
        if p_name in ["Rahu", "Ketu"]:
            continue  # Exclude nodes for occupancy check in Shodhana? Standard: Yes.
        s = int(lon / 30)
        signs_occupied[s] = True

    # Dual Lords
    # Mars: Aries(0), Scorpio(7)
    # Mer: Gem(2), Vir(5)
    # Jup: Sag(8), Pis(11)
    # Ven: Tau(1), Lib(6)
    # Sat: Cap(9), Aqu(10)

    pairs = [(0, 7), (2, 5), (8, 11), (1, 6), (9, 10)]

    for s1, s2 in pairs:
        val1 = new_counts[s1]
        val2 = new_counts[s2]

        occ1 = signs_occupied[s1]
        occ2 = signs_occupied[s2]

        # Case 1: Both Unoccupied
        if not occ1 and not occ2:
            # If values distinct, make both equal to Min
            # If values equal, make both 0
            if val1 == val2:
                new_counts[s1] = 0
                new_counts[s2] = 0
            else:
                m = min(val1, val2)
                new_counts[s1] = m
                new_counts[s2] = m

        # Case 2: One Occupied, One Empty
        elif occ1 and not occ2:
            # Reduce the EMPTY one (s2).
            # If Empty > Occupied, Empty = Occupied
            # If Empty < Occupied, Empty stays same?
            # Wait. Rule: "If occupied is greater, no change to empty?"
            # Rule: "Modify the non-occupied sign."
            # "If value in Unoccupied > Occupied, make Unoccupied = Occupied."
            # "If value in Unoccupied <= Occupied, it remains same."
            # Essentially: Unoccupied = min(Unoccupied, Occupied)
            if val2 > val1:
                new_counts[s2] = val1
            # Else no change

        elif not occ1 and occ2:
            # Reduce s1 (Empty)
            if val1 > val2:
                new_counts[s1] = val2

        # Case 3: Both Occupied
        else:
            # Case 3 (BPHS): If both signs of a dual-lord are occupied, no reduction is performed.
            # This 'pass' is intentional and follows standard Ashtakavarga logic.
            pass

    return new_counts


def calculate_shodhya_pinda(planet_name, original_bav, planets, asc_lon):
    """
    Calculates the Sodhya Pinda for a given planet's BAV.
    Steps:
    1. Trikona Shodhana
    2. Ekadhipatya Shodhana
    3. Rashi Pinda (Sum of Reduced * Rashi Multipliers)
    4. Graha Pinda (Sum of Reduced * Planet Multipliers)
    5. Sum
    """
    # 1. Trikona
    step1 = perform_trikona_shodhana(original_bav)

    # 2. Ekadhipatya
    step2 = perform_ekadhipatya_shodhana(step1, planets)

    # 3. Rashi Pinda
    rashi_pinda = 0
    for s in range(12):
        pts = step2[s]
        mult = RASHI_GUNAKARAS[s]
        rashi_pinda += pts * mult

    # 4. Graha Pinda
    graha_pinda = 0

    # Iterate over planets (Sun to Sat)
    # Add (Reduced Points in Sign occupied by Planet) * (Planet's Multiplier)
    # Check if planet exists in chart
    for p, mult in GRAHA_GUNAKARAS.items():
        if p not in planets:
            continue
        lon = planets[p]
        s = int(lon / 30)
        pts = step2[s]  # Reduced points in that sign
        graha_pinda += pts * mult

    shodhya_pinda = rashi_pinda + graha_pinda

    return {
        "trikona_values": step1,
        "ekadhipatya_values": step2,
        "rashi_pinda": rashi_pinda,
        "graha_pinda": graha_pinda,
        "shodhya_pinda": shodhya_pinda,
    }
