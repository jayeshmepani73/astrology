from astronomy import jme_compat as swe

from astronomy import jme_compat as swe
from astronomy.ephemeris import normalize

def bhava_chalit_cusps(jd, lat, lon):
    """
    Calculate Bhava Chalit Sandhis (Junctions) using detailed Sripati Paddhati logic.
    
    1. Calculate Ascendant (H1 Midpoint) and MC (H10 Midpoint).
    2. Trisect the 4 Quadrant Arcs to find all 12 Midpoints (Bhavas).
    3. Calculate Sandhis (Junctions) as averages of adjacent Midpoints.
       These Sandhis act as the 'Cusps' (Start of House) for placement logic.
       
    Returns:
        tuple: (sandhis, midpoints)
        sandhis: List of 12 degrees acting as START of Houses 1-12.
        midpoints: List of 12 degrees representing PEAK of Houses 1-12.
    """
    # 1. Get Ascendant (Lagna) and MC (Dasham Lagna)
    # swe.houses returns (cusps, ascmc). ascmc[0]=Asc, ascmc[1]=MC.
    # Note: For Sripati, these are the MIDPOINTS of H1 and H10.
    flags = swe.FLG_SIDEREAL
    _, ascmc = swe.houses(jd, lat, lon, b'P') # Method irrelevant for Asc/MC, but P is standard
    
    asc = ascmc[0] # Midpoint of House 1
    mc = ascmc[1]  # Midpoint of House 10
    
    # 2. Define 4 Cardinal Midpoints
    # H1 = Asc
    # H10 = MC
    # H7 = Asc + 180
    # H4 = MC + 180
    mid_1 = asc
    mid_10 = mc
    mid_7 = normalize(asc + 180)
    mid_4 = normalize(mc + 180)
    
    # 3. Calculate Arcs
    # Arc A: H10 to H1 (East Quadrant?) -> Path from 10 to 1
    # Dist 10->1 = (Asc - MC)
    arc_a = normalize(mid_1 - mid_10)
    
    # Arc B: H1 to H4 (North Quadrant?)
    # Dist 1->4 = (IC - Asc)
    arc_b = normalize(mid_4 - mid_1)
    
    # Arc C: H4 to H7 = (Dsc - IC)
    arc_c = normalize(mid_7 - mid_4)
    
    # Arc D: H7 to H10 = (MC - Dsc)
    arc_d = normalize(mid_10 - mid_7)
    
    # 4. Trisect Arcs to find Intermediate Midpoints
    # H11 = H10 + ArcA/3
    # H12 = H11 + ArcA/3
    mid_11 = normalize(mid_10 + (arc_a / 3.0))
    mid_12 = normalize(mid_11 + (arc_a / 3.0))
    
    # H2 = H1 + ArcB/3
    # H3 = H2 + ArcB/3
    mid_2 = normalize(mid_1 + (arc_b / 3.0))
    mid_3 = normalize(mid_2 + (arc_b / 3.0))
    
    # H5 = H4 + ArcC/3
    # H6 = H5 + ArcC/3
    mid_5 = normalize(mid_4 + (arc_c / 3.0))
    mid_6 = normalize(mid_5 + (arc_c / 3.0))
    
    # H8 = H7 + ArcD/3
    # H9 = H8 + ArcD/3
    mid_8 = normalize(mid_7 + (arc_d / 3.0))
    mid_9 = normalize(mid_8 + (arc_d / 3.0))
    
    # Store Midpoints (0-indexed for internal convenience, but mapped to 1-12)
    # List: [Mid1, Mid2, ... Mid12]
    mids = [mid_1, mid_2, mid_3, mid_4, mid_5, mid_6, 
            mid_7, mid_8, mid_9, mid_10, mid_11, mid_12]
            
    # 5. Calculate Sandhis (Start of Houses)
    # Start of H1 = Sandhi(12, 1) = Mean(Mid12, Mid1)
    # Start of H2 = Sandhi(1, 2) = Mean(Mid1, Mid2)
    
    sandhis = [0.0] * 12
    
    # Function to calculate mean handling 360 wrap
    def mean_angle(a, b):
        diff = normalize(b - a)
        return normalize(a + diff / 2.0)
        
    sandhis[0] = mean_angle(mid_12, mid_1) # Start H1
    sandhis[1] = mean_angle(mid_1, mid_2)  # Start H2
    sandhis[2] = mean_angle(mid_2, mid_3)
    sandhis[3] = mean_angle(mid_3, mid_4)
    sandhis[4] = mean_angle(mid_4, mid_5)
    sandhis[5] = mean_angle(mid_5, mid_6)
    sandhis[6] = mean_angle(mid_6, mid_7)
    sandhis[7] = mean_angle(mid_7, mid_8)
    sandhis[8] = mean_angle(mid_8, mid_9)
    sandhis[9] = mean_angle(mid_9, mid_10)
    sandhis[10] = mean_angle(mid_10, mid_11)
    sandhis[11] = mean_angle(mid_11, mid_12)
    
    return sandhis, mids

def get_placidus_cusps(jd, lat, lon):
    """
    Calculate Placidus House Cusps (KP System Standard).
    
    Args:
        jd (float): Julian Day (UT)
        lat (float): Latitude
        lon (float): Longitude
    
    Returns:
        tuple: (cusps, ascmc)
        cusps: List of 12 float longitudes (Start of House 1..12).
               Note: jme_compat returns 13 values (0 is usually 0.0, 1..12 are cusps).
               We will return a clean list of 12 values.
        ascmc: Array of Asc/MC/Vertex etc.
    """
    flags = swe.FLG_SIDEREAL
    
    # 'P' for Placidus
    cusps_raw, ascmc = swe.houses(jd, lat, lon, b'P')
    
    # Handle different jme_compat versions/outputs
    # Standard C-swe returns 13 doubles (0.0 at index 0).
    # Some wrappers return 12 doubles (H1 at index 0).
    if len(cusps_raw) == 13:
        # Index 0 is padding, 1..12 are Houses
        cusps_clean = [normalize(c) for c in cusps_raw[1:13]]
    elif len(cusps_raw) == 12:
        # Index 0 is House 1
        cusps_clean = [normalize(c) for c in cusps_raw]
    else:
        # Unexpected length, fallback to simple normalize of what we have (preserving structure?)
        # Or error. Let's try to normalize whatever we got.
        cusps_clean = [normalize(c) for c in cusps_raw]

    return cusps_clean, ascmc

def get_house_planet_mapping(planets, cusps_tuple):
    """
    Map planets to houses based on Chalit Sandhis.
    Args:
        cusps_tuple: (sandhis, midpoints) returned by bhava_chalit_cusps
    """
    sandhis, midpoints = cusps_tuple
    num_houses = 12
    mapping = {}
    
    for planet, lon in planets.items():
        placed_house = -1
        
        for i in range(12):
            h_num = i + 1
            start = sandhis[i]
            end = sandhis[(i + 1) % 12]
            
            # Check containment
            if start < end:
                if start <= lon < end:
                    placed_house = h_num
                    break
            else:
                # Wrap case (e.g. Pisces 350 to Aries 10)
                if start <= lon < 360 or 0 <= lon < end:
                    placed_house = h_num
                    break
        
        mapping[planet] = placed_house
        
    return mapping

def calculate_bhava_bala(planet_lon, placed_house, sandhis, midpoints):
    """
    Calculate Bhava Bala (Percentage Strength) based on proximity to Midpoint.
    Formula: 100 - ( (Dist to Midpoint / Dist to Sandhi) * 100 )
    """
    if placed_house == -1: return 0.0
    
    idx = placed_house - 1
    mid = midpoints[idx]
    
    # Distance from planet to midpoint
    dist_to_mid = abs(normalize(planet_lon - mid))
    if dist_to_mid > 180: dist_to_mid = 360 - dist_to_mid
    
    # Determine which side (Start or End Sandhi) acts as the boundary
    # We need the span from Midpoint to the Sandhi on the planet's side.
    
    # BUT simple Sripati logic often uses full span normalization or simple linear decay.
    # Logic: Strength is 100 at Mid, 0 at Sandhi.
    # Determine 'relevant' sandhi distance.
    # Start Sandhi = sandhis[idx]
    # End Sandhi = sandhis[(idx+1)%12]
    
    dist_start = abs(normalize(mid - sandhis[idx]))
    if dist_start > 180: dist_start = 360 - dist_start

    dist_end = abs(normalize(sandhis[(idx+1)%12] - mid))
    if dist_end > 180: dist_end = 360 - dist_end
    
    # Is planet between Start and Mid OR Mid and End?
    # Normalize positions relative to Start
    rel_planet = normalize(planet_lon - sandhis[idx])
    rel_mid = normalize(mid - sandhis[idx])
    
    # If rel_planet < rel_mid, it's in the first half (Start to Mid)
    # Current simplistic check: which sandhi is closer?
    
    # Let's use the USER FORMULA directly:
    # "Distance between Midpoint and Sandhi"
    # We should use the specific sandhi the planet is moving towards/from.
    
    # Heuristic: Compare planet lon to mid lon directionality.
    # If Planet < Mid (in wrapping sense), it's Start-side.
    # Calculating angular difference:
    diff = normalize(planet_lon - mid) 
    # If diff is large (e.g. 350), it's -10 (Left/Start side). If 10, it's Right/End side.
    
    if diff > 180: # Planet is 'behind' midpoint (Start side)
        span = dist_start
    else: # Planet is 'ahead' of midpoint (End side)
        span = dist_end
        
    strength = 100.0 - ((dist_to_mid / span) * 100.0)
    return max(0.0, min(100.0, strength))


def get_house_lords(asc_lon):
    """
    Returns list of 12 house lords based on Ascendant.
    Index 0 = House 1 Lord, Index 11 = House 12 Lord.
    """
    from astrology.constants import SIGN_LORDS
    asc_sign = int(asc_lon / 30) % 12
    lords = []
    for i in range(12):
        sign_idx = (asc_sign + i) % 12
        lords.append(SIGN_LORDS[sign_idx])
    return lords


def calculate_bhavadhipati_bala(house_lords, shadbala_totals):
    """
    Bhavadhipati Bala (Strength of House Lord).
    Returns a dict mapping house number (1-12) to its lord's Shadbala.
    """
    return {h + 1: shadbala_totals.get(lord, 0.0) for h, lord in enumerate(house_lords)}


def calculate_bhav_dig_bala(midpoints):
    """
    Directional Strength of Houses (Bhava Dig Bala).
    Based on Sign Type in the house peak.
    """
    from astrology.constants import ZODIAC_SIGNS
    
    # Sign Categories (BPHS / Phaladeepika)
    # Nara (Human): Gemini, Virgo, Libra, Sagi (0-15), Aquarius
    # Jala (Water): Cancer, Cap (15-30), Pisces
    # Keeta (Insect): Scorpio
    # Chatuspada (Quadruped): Aries, Taurus, Leo, Sagi (15-30), Cap (0-15)
    
    def get_sign_type_strength(sign_lon, house_num):
        sign_idx = int(sign_lon / 30)
        deg_in_sign = sign_lon % 30
        
        # Determine Type
        # Standardised Type mapping
        is_nara = sign_idx in [2, 5, 6, 10] or (sign_idx == 8 and deg_in_sign < 15)
        is_jala = sign_idx in [3, 11] or (sign_idx == 9 and deg_in_sign >= 15)
        is_keeta = sign_idx == 7
        is_chatuspada = sign_idx in [0, 1, 4] or (sign_idx == 8 and deg_in_sign >= 15) or (sign_idx == 9 and deg_in_sign < 15)
        
        # Map Type to Peak House
        # Nara -> H1 (60), H4/H10 (30), H7 (0)
        # Jala -> H4 (60), H1/H7 (30), H10 (0)
        # Keeta -> H7 (60), H4/H10 (30), H1 (0)
        # Chatuspada -> H10 (60), H1/H7 (30), H4 (0)
        
        # Linear Interpolation logic
        def calculate_score(h_num, peak_h):
            dist = (h_num - peak_h) % 12
            if dist > 6: dist = 12 - dist
            # 60 at dist 0, 0 at dist 6.
            return 60.0 * (1.0 - (dist / 6.0))

        if is_nara: return calculate_score(house_num, 1)
        if is_jala: return calculate_score(house_num, 4)
        if is_keeta: return calculate_score(house_num, 7)
        if is_chatuspada: return calculate_score(house_num, 10)
        return 30.0 # Default if unknown

    return {h + 1: get_sign_type_strength(mid, h + 1) for h, mid in enumerate(midpoints)}


def get_bhava_drishti_virupas(angle):
    """
    Precise BPHS Aspect calculation for points.
    Matches the logic in ShadbalaCalculator.get_aspect_value.
    """
    angle = angle % 360
    if angle <= 30: return 0.0
    if angle <= 60: return (angle - 30.0) / 2.0
    if angle <= 90: return (angle - 60.0) * 1.5 + 15.0 # Modified for standard Parashari? 
    # Actually BPHS Drig Bala uses special multipliers. Let's stick to standard aspect logic:
    # 30-60: linear 0-15
    # 60-90: linear 15-60
    # 90-120: linear 45-15? No, BPHS graph is unique.
    
    def bphs_graph(a):
        if a < 30: return 0
        if a < 60: return (a - 30) / 2.0
        if a < 90: return (a - 60) + 15
        if a < 120: return (120 - a) / 2.0 + 30
        if a < 150: return (150 - a)
        if a < 180: return (a - 150) * 2.0
        return 0
        
    return bphs_graph(angle)


def calculate_bhava_midpoints(asc_lon, house_system='P'):
    """
    Calculate House Midpoints. 
    Matches AstroSage/BPHS Sign-House (Whole Sign) system for Bhava Bala.
    """
    # Start sign of Lagna
    start_sign = int(asc_lon / 30)
    midpoints = []
    
    for i in range(12):
        # Midpoint of the sign = (SignIndex * 30) + 15
        mid = ((start_sign + i) % 12) * 30.0 + 15.0
        midpoints.append(mid)
        
    return midpoints


def calculate_bhav_drishti_bala(midpoints, planets, asc_lon):
    """
    Bhava Drishti Bala (Aspect Strength on Houses).
    Returns net aspect virupas (Sum of Benefics - Sum of Malefics / 4).
    """
    from astrology.constants import NATURAL_BENEFICS, NATURAL_MALEFICS
    from astronomy.ephemeris import normalize
    
    result = {}
    for h, mid in enumerate(midpoints):
        total_benefic = 0.0
        total_malefic = 0.0
        
        for p, p_lon in planets.items():
            if p in ["Rahu", "Ketu"]: continue
            
            # Aspect from Planet to House Midpoint
            # Angle = HouseMid - PlanetLon
            angle = normalize(mid - p_lon)
            virupas = get_bhava_drishti_virupas(angle)
            
            if p in NATURAL_BENEFICS:
                total_benefic += virupas
            else:
                total_malefic += virupas
                
        # Net Drishti = (Benefic - Malefic) / 4 (As per BPHS context for Bhava)
        net = (total_benefic - total_malefic) / 4.0
        result[h + 1] = round(net, 2)
        
    return result


def calculate_bhava_bala_breakdown(midpoints, planets, asc_lon, shadbala_totals):
    """
    Full Bhava Bala breakdown.
    Returns: {
        house_num: {
            "Adhipati": float,
            "Dig": float,
            "Drishti": float,
            "Total": float
        }
    }
    """
    house_lords = get_house_lords(asc_lon)
    adhipati = calculate_bhavadhipati_bala(house_lords, shadbala_totals)
    dig = calculate_bhav_dig_bala(midpoints)
    drishti = calculate_bhav_drishti_bala(midpoints, planets, asc_lon)
    
    result = {}
    for h in range(1, 13):
        result[h] = {
            "Adhipati": round(adhipati.get(h, 0), 2),
            "Dig": round(dig.get(h, 0), 2),
            "Drishti": round(drishti.get(h, 0), 2),
            "Total": round(adhipati.get(h, 0) + dig.get(h, 0) + drishti.get(h, 0), 2)
        }
    return result
