
import swisseph as swe
from astrology.constants import NAKSHATRA_LORDS, VIMSHOTTARI_ORDER, DASHA_YEARS, TOTAL_DASHA_YEARS, NAK_SPAN_DEG
from astrology.kp import kp_sub_and_sublord
from astronomy.ephemeris import calculate_planets_and_houses

# -----------------------------------------------------------------------------
# 1-249 TABLE GENERATOR
# -----------------------------------------------------------------------------

def generate_kp_horary_table():
    """
    Generates the exact 1-249 Sub-Lord Table logic.
    Returns a list of dicts:
    [
      {
        "seed": 1, 
        "sign": "Aries", 
        "star": "Ketu", 
        "sub": "Ketu", 
        "start_deg_abs": 0.0, 
        "end_deg_abs": 0.46, ...
      }, ...
    ]
    """
    subs_list = []
    
    # Vimshottari Proportions (Years)
    # Total Cycle per Nakshatra = 120 years = 13deg 20min = 800 mins
    
    current_abs_deg = 0.0
    seed_counter = 1
    
    # Iterate 27 Nakshatras
    for nak_idx in range(27):
        star_lord = NAKSHATRA_LORDS[nak_idx]
        nak_start_deg = nak_idx * NAK_SPAN_DEG
        
        # Determine Start Index in Vimshottari Order
        start_lord_idx = VIMSHOTTARI_ORDER.index(star_lord)
        
        # Iterate 9 Subs within this Nakshatra
        current_nak_progress = 0.0 # deg
        
        for i in range(9):
            sub_lord_idx = (start_lord_idx + i) % 9
            sub_lord = VIMSHOTTARI_ORDER[sub_lord_idx]
            
            p_years = DASHA_YEARS[sub_lord]
            sub_span_deg = (p_years / TOTAL_DASHA_YEARS) * NAK_SPAN_DEG
            
            sub_abs_start = nak_start_deg + current_nak_progress
            sub_abs_end = sub_abs_start + sub_span_deg
            
            # CHECK FOR SIGN BOUNDARY CROSSING
            # A sub "exists" within a sign. If it crosses, it splits.
            # Sign boundaries: 0, 30, 60...
            
            # Start Sign
            s1 = int(sub_abs_start / 30)
            # End Sign (Check epsilon to avoid precision noise at exactly 30.0)
            s2 = int((sub_abs_end - 1e-9) / 30)
            
            if s1 == s2:
                # Normal Case: Sub is fully within one sign
                subs_list.append({
                    "seed": seed_counter,
                    "sign_idx": s1,
                    "star_lord": star_lord,
                    "sub_lord": sub_lord,
                    "start_deg": sub_abs_start,
                    "end_deg": sub_abs_end
                })
                seed_counter += 1
            else:
                # Split Case: Sub crosses boundary
                # Part A: Start to Boundary
                boundary_deg = (s1 + 1) * 30.0
                
                # Entry 1 (Sign 1)
                subs_list.append({
                    "seed": seed_counter,
                    "sign_idx": s1,
                    "star_lord": star_lord,
                    "sub_lord": sub_lord,
                    "start_deg": sub_abs_start,
                    "end_deg": boundary_deg
                })
                seed_counter += 1
                
                # Entry 2 (Sign 2)
                subs_list.append({
                    "seed": seed_counter,
                    "sign_idx": s2,
                    "star_lord": star_lord,
                    "sub_lord": sub_lord,
                    "start_deg": boundary_deg,
                    "end_deg": sub_abs_end
                })
                seed_counter += 1
                
            current_nak_progress += sub_span_deg
            
    return subs_list

# -----------------------------------------------------------------------------
# HORARY CHART CALCULATOR
# -----------------------------------------------------------------------------

def calculate_kp_horary_chart(seed_number, judgment_time, lat, lon):
    """
    Calculates the KP Horary Chart for a given Seed Number (1-249).
    
    Args:
        seed_number (int): 1 to 249.
        judgment_time (datetime): Time of judgment.
        lat (float): Latitude.
        lon (float): Longitude.
        
    Returns:
        dict: Full chart object (Ascendant, Planets, Houses).
    """
    # 1. Get Ascendant from Seed
    # Generate table (or cache it)
    table = generate_kp_horary_table()
    
    if not (1 <= seed_number <= 249):
        raise ValueError("Seed must be between 1 and 249")
        
    entry = next((item for item in table if item["seed"] == seed_number), None)
    if not entry:
        raise ValueError("Invalid seed data")
        
    # Standard practice: Ascendant is the START of the sub? 
    # Or middle?
    # K.P. Readers: "The number indicates a specific sub-lord... The Ascendant is taken as the beginning of that sub."
    # CONFIRM: Usually Ascendant is set to the exact starting degree of the sub indicated by the number.
    asc_deg_abs = entry["start_deg"]
    
    # 2. Calculate Relationship (Houses) based on this Fixed Ascendant
    # We need Placidus Tables calculated for this specific Ascendant and Lat.
    # SwissEph 'houses_ex' with 'ascmc' inputs? No, usually we compute houses FOR a time.
    # But here Time is irrelevant for Ascendant. Ascendant is FIXED.
    # Houses (Cusps) depend on Ascendant (RAMC) and Latitude.
    # We need to reverse-engineer the ARMC (Sidereal Time) that produces this Ascendant at this Lat.
    # Then compute other houses.
    
    # Sweph doesn't explicitly have "Houses from Ascendant" function without ARMC.
    # We must iterate/find ARMC for the given Ascendant.
    
    # Config
    swe.set_sid_mode(swe.SIDM_KRISHNAMURTI) # KP Ayanamsa Strict
    
    # Iterative Find ARMC
    # Goal: Find ARMC such that Ascendant(ARMC, Lat, Obl) = target_asc
    # Ascendant formula: tan(Asc) = cos(ARMC) / - (sin(ARMC)*cos(Eps) + tan(Lat)*sin(Eps)) ... complex.
    # Use binary search on ARMC (0 to 360).
    
    target_asc = asc_deg_abs
    jd = swe.julday(judgment_time.year, judgment_time.month, judgment_time.day, 12) # JD for approx Obliquity
    eps = swe.calc_ut(jd, swe.ECL_NUT)[0][1] # True obliquity
    
    def get_asc_for_armc(armc):
        # sweat_houses_armc
        # cusps, ascmc = swe.houses_armc(armc, lat, eps, 'P')
        # Wait, houses_armc takes Tropical or Sidereal? 
        # Usually internal calculation is tropical, then we subtract Ayanamsa.
        # Target Asc is Sidereal.
        # So Tropical Asc = Target Asc + Ayanamsa.
        ayan = swe.get_ayanamsa_ut(jd)
        trop_asc_target = (target_asc + ayan) % 360
        
        # Search for ARMC that gives this Tropical Asc
        res = swe.houses_armc(armc, lat, eps, b'P') 
        # res returns (cusps, ascmc). ascmc[0] is Asc.
        return res[1][0]
        
    # Binary Search for ARMC (0-360)
    # Note: Ascendant function is monotonic? No, circular.
    # We need a robust inverse.
    # Simpler: Use swisseph to find "Time" for that Ascendant on that day?
    # Then compute houses for that time.
    # This aligns the MC correctly too.
    # Yes, reliable method:
    # 1. Iterate through the day (24h) to find time T where Asc == target.
    # 2. Use T to compute houses.
    
    # Search window: Judgment Day 00:00 to 23:59. (Or wider if Asc doesn't rise? Asc always rises every day unless polar).
    
    start_search = judgment_time.replace(hour=0, minute=0, second=0)
    
    # Coarse scan
    best_t = None
    min_diff = 360
    
    for h in range(0, 24, 2): # 2 hour steps
         t = start_search + datetime.timedelta(hours=h)
         jd_scan = swe.julday(t.year, t.month, t.day, t.hour + t.minute/60.0)
         ayan = swe.get_ayanamsa_ut(jd_scan)
         
         # Calc Asc
         res = swe.houses(jd_scan, lat, lon, b'P')
         curr_asc = (res[1][0] - ayan) % 360
         
         diff = abs(curr_asc - target_asc)
         if diff > 180: diff = 360 - diff
         
         if diff < min_diff:
             min_diff = diff
             best_t = t
             
    # Fine tune search around best_t
    # Binary search +/- 2 hours
    low = best_t - datetime.timedelta(hours=2)
    high = best_t + datetime.timedelta(hours=2)
    
    final_time = best_t
    
    for _ in range(20):
        mid = low + (high - low) / 2
        jd_mid = swe.julday(mid.year, mid.month, mid.day, mid.hour + mid.minute/60.0 + mid.second/3600.0)
        ayan = swe.get_ayanamsa_ut(jd_mid)
        res = swe.houses(jd_mid, lat, lon, b'P')
        curr_asc = (res[1][0] - ayan) % 360
        
        # Vector difference
        # We need direction. Asc increases with time.
        # Normalize target relative to current to see sign
        d = (curr_asc - target_asc + 180) % 360 - 180
        
        if d < 0:
            low = mid # Need to increase time
        else:
            high = mid
            
    final_time = low
    
    # 3. Compute Houses for this "Virtual Time"
    # But Compute Planets for "Actual Judgment Time"
    
    # Houses (Structure)
    jd_houses = swe.julday(final_time.year, final_time.month, final_time.day, final_time.hour + final_time.minute/60.0 + final_time.second/3600.0)
    res_houses = swe.houses(jd_houses, lat, lon, b'P')
    
    ayan_judg = swe.get_ayanamsa_ut(swe.julday(judgment_time.year, judgment_time.month, judgment_time.day, 12))
    
    cusps = []
    for c in res_houses[0]:
        c_sid = (c - ayan_judg) % 360 # Use Judgment Ayanamsa for consistency? Or Houses Ayanamsa?
        # Ideally Houses are geometric. The difference in Ayanamsa over 1 day is negligible.
        cusps.append(c_sid)
        
    # Planets (At Judgment Time)
    # Using existing ephemeris engine, but we only need Planet positions.
    from astronomy.ephemeris import calculate_planets
    planets = calculate_planets(judgment_time, lat, lon)
    
    return {
        "seed": seed_number,
        "ascendant": asc_deg_abs,
        "cusps": cusps,
        "planets": planets,
        "virtual_asc_time": final_time
    }
