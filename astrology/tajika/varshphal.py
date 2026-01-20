
import swisseph as swe
from datetime import datetime, timedelta
import pytz

# Constants
import swisseph as swe
from astrology.constants import PLANETS_LIST

# Ayanamsa Defaults (using swe constants directly)
SIDM_LAHIRI = swe.SIDM_LAHIRI
SIDM_TRUE_CITRA = swe.SIDM_TRUE_CITRA

def calculate_varshpravesh(birth_data, target_year):
    """
    Calculates the exact Varshpravesh (Solar Return) time for a given year.
    Principle: Find the exact moment when the Sun returns to the same SIDEREAL Longitude as natal Sun.
    
    Args:
        birth_data (dict): {date, latitude, longitude, planets, ayanamsa_mode...}
        target_year (int): The year for which the annual chart is required (e.g. 2024).
        
    Returns:
        dict: {
            "datetime": datetime object (UTC),
            "sun_longitude": float,
            "age_completed": int
        }
    """
    # 1. Get Natal Sun Sidereal Longitude
    # We must ensure we use the SAME Ayanamsa mode.
    # Assuming birth_data['planets']['Sun'] is the standard Sidereal Longitude used in the project.
    natal_sun_lon = birth_data["planets"]["Sun"]
    
    # 2. Approximate Return Date
    # Around the birthday in the target year.
    birth_date = birth_data["date"]
    approx_return = birth_date.replace(year=target_year)
    
    # We search in a window of +/- 2 days around approx date
    start_window = approx_return - timedelta(days=2)
    
    # 3. Iterative Search using SwissEph (Newton-Raphson-like or Binary Search)
    # Goal: Transiting_Sun_Sidereal - Natal_Sun_Sidereal = 0 (mod 360)
    
    # Configure Ayanamsa
    # Defaulting to Lahiri (Pro) if not specified, strictly matching project config.
    # Configure Ayanamsa (Project Standard: Lahiri)
    # Ensure consistent Sidereal Mode
    swe.set_sid_mode(SIDM_LAHIRI)
    
    def get_sun_lon(dt):
        jd = swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute/60.0 + dt.second/3600.0)
        # Verify Ayanamsa matches natal calculation context
        # swe.set_sid_mode(swe.SIDM_LAHIRI) 
        # Note: If 'natal_sun_lon' was Lahiri, we must use Lahiri here.
        
        res = swe.calc_ut(jd, swe.SUN, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)
        return res[0][0] # Longitude
        
    # Search Loop (Precision: 1 second)
    # We know Sun moves ~1 deg/day.
    t_curr = start_window
    
    # Step 1: Course Search finds the Day
    found_time = None
    
    # Logic: The variance (Transit - Natal) should cross 0 (or 360->0).
    # Easier: Minimize abs(diff).
    
    # Scipy optimize is heavy. Let's use simple binary search or linear interpolation.
    # Interpolation is standard for Solar Returns.
    
    # Get positions at T-1, T, T+1
    # Actually, we can just find the crossing.
    
    # Iterate with 6-hour steps to find crossing interval
    step_hours = 6
    intervals = []
    for i in range(20): # Scan 5 days
        t_next = t_curr + timedelta(hours=step_hours)
        intervals.append((t_curr, t_next))
        t_curr = t_next
        
    target_lon = natal_sun_lon
    
    crossing_interval = None
    for t1, t2 in intervals:
        l1 = get_sun_lon(t1)
        l2 = get_sun_lon(t2)
        
        # Handle 360 wrap calculation
        # If target is 0.5 deg and l1 is 359, l2 is 1.
        # Normalize diffs
        d1 = (l1 - target_lon + 180) % 360 - 180
        d2 = (l2 - target_lon + 180) % 360 - 180
        
        if (d1 < 0 and d2 >= 0) or (d1 >= 0 and d2 < 0):
            crossing_interval = (t1, t2)
            break
            
    if not crossing_interval:
        # Fallback: maybe just birthday?
        return {"datetime": approx_return, "note": "Approximate"}
        
    # Fine Search (Binary Search within 6 hours)
    low, high = crossing_interval
    for _ in range(20): # 20 steps brings 6 hours down to < 1 sec
        mid = low + (high - low) / 2
        l_mid = get_sun_lon(mid)
        diff = (l_mid - target_lon + 180) % 360 - 180
        
        if diff < 0:
             low = mid # Move forward
        else:
             high = mid # Move backward
             
    exact_time = low
    final_sun_lon = get_sun_lon(exact_time)
    
    return {
        "datetime": exact_time,
        "sun_longitude": final_sun_lon, 
        "age_completed": target_year - birth_date.year
    }

# -----------------------------------------------------------------------------
# YEAR LORD SELECTION
# -----------------------------------------------------------------------------

def determine_year_lord(varsha_data, natal_asc_lord, muntha_sign):
    """
    Determines the Varsheswara (Year Lord).
    Candidates (Pancha-Adhikaris):
    1. Munthesh (Lord of Muntha Sign)
    2. Janma Lagnesh (Lord of Natal Asc)
    3. Varsha Lagnesh (Lord of Annual Asc)
    4. Tri-Rashi Pati (Lord of Tri-Rashi)
    5. Dina-Ratri Pati (Lord of Sun(Day) or Moon(Night) Sign)
    
    Selection Rule:
    - Must aspect Varsha Lagna.
    - Strongest among those who aspect (Panchavargiya Bala).
    - If none aspect, Munthesh is Lord.
    """
    from astrology.constants import SIGN_LORDS, DAY_TRI_RASHI_LORDS, NIGHT_TRI_RASHI_LORDS
    from astrology.tajika.engine import calculate_panchavargiya_bala
    from astrology.yogas.utils import get_sign_lord
    from astronomy.sun_times import get_sunrise_sunset
    
    # 1. Identify Candidates
    candidates = {}
    
    v_asc_sign = int(varsha_data["ascendant"] / 30)
    v_sun_lon = varsha_data["planets"]["Sun"]
    v_sun_sign = int(v_sun_lon / 30)
    v_moon_lon = varsha_data["planets"]["Moon"]
    v_moon_sign = int(v_moon_lon / 30)
    
    # Munthesh
    munthesh = SIGN_LORDS[muntha_sign % 12]
    candidates["Munthesh"] = munthesh
    
    # Janma Lagnesh
    candidates["Janma Lagnesh"] = natal_asc_lord
    
    # Varsha Lagnesh
    varsha_lagnesh = SIGN_LORDS[v_asc_sign]
    candidates["Varsha Lagnesh"] = varsha_lagnesh
    
    # Dina-Ratri Pati & Tri-Rashi Pati
    # Need Day/Night for Varsha PRAVESH (not natal)
    # Check is_day_birth for the Varsha chart time
    
    # Needs full birth dict structure for sun_times utils (lat, lon, timezone, date fields)
    # varsha_data has 'date' (datetime), 'latitude', 'longitude'.
    # get_sunrise_sunset expects dict with year, month etc.
    # We construct a wrapper dict if needed or assume varsha_data is compatible.
    # Let's assume varsha_data has required fields (including timezone).
    
    # Construct wrapper if date is object
    v_dt = varsha_data["date"]
    v_dict = {
        "year": v_dt.year, "month": v_dt.month, "day": v_dt.day,
        "latitude": varsha_data["latitude"], "longitude": varsha_data["longitude"],
        "timezone": varsha_data.get("timezone", "UTC")
    }
    
    sr, ss = get_sunrise_sunset(v_dict)
    is_day = sr <= varsha_data["date"] <= ss
    
    if is_day:
        dn_pati = SIGN_LORDS[v_sun_sign] # Lord of Sun Sign
        candidates["Dina-Ratri Pati"] = dn_pati
        
        # Tri-Rashi (Day)
        tr_pati = DAY_TRI_RASHI_LORDS.get(v_asc_sign) # Dict required in constants?
        # If not in constants, hardcode logic or fetch.
        # BPHS Tri-Rashi Lords usually:
        # Aries: Sun, Tau: Ven... varies.
        # Let's assume passed-in or we implement Tri-Rashi Logic later.
        # Fallback for now if list missing: use Varsha Lagnesh.
        candidates["Tri-Rashi Pati"] = tr_pati if tr_pati else varsha_lagnesh
    else:
        dn_pati = SIGN_LORDS[v_moon_sign] # Lord of Moon Sign
        candidates["Dina-Ratri Pati"] = dn_pati
        
        # Tri-Rashi (Night)
        tr_pati = NIGHT_TRI_RASHI_LORDS.get(v_asc_sign)
        candidates["Tri-Rashi Pati"] = tr_pati if tr_pati else varsha_lagnesh

    # 2. Check Aspects to Varsha Lagna
    # Does candidate aspect Varsha Lagna?
    # Get planetary positions in Varsha chart
    v_planets = varsha_data["planets"]
    
    valid_candidates = []
    
    for role, planet in candidates.items():
        if planet not in v_planets: continue # e.g. nodes? usually not candidates.
        
        p_lon = v_planets[planet]
        p_sign = int(p_lon / 30)
        
        # Check aspect
        # Tajika Aspects: 1 (Conj), 4, 7, 10 (Square), 5, 9 (Trine), 3, 11 (Sextile)
        # Note: Tajika Aspects are specific.
        # 5/9 (Mitra), 3/11 (Mitra), 1/7/4/10 (Shatru/Open).
        # Simply: Does it cast an aspect? Yes, most relationships count as aspect.
        # Unlike Parashara (only 5,7,9 etc), Tajika connects almost all except 2/12 and 6/8.
        # 1, 3, 4, 5, 7, 9, 10, 11 aspect.
        # 2, 6, 8, 12 do not aspect.
        
        dist = (p_sign - v_asc_sign) % 12 + 1 # 1-based house
        
        aspects = False
        if dist in [1, 3, 4, 5, 7, 9, 10, 11]:
            aspects = True
            
            # Calculate Strength (Panchavargiya Bala)
            # We must compute it on the fly for these candidates in the Varsha Chart context.
            # calculate_panchavargiya_bala(asc_lon, planets, is_day_birth)
            
            # Prepare varsha planets dict for the engine
            v_planets_map = varsha_data["planets"]
            v_asc = varsha_data["ascendant"]
            
            # We need to compute PV Bala for ALL planets to compare, or just candidates.
            # PV Bala requires full chart context.
            # Note: engine.calculate_panchavargiya_bala signature is (planets, asc_lon)
            # We swap args to match engine definition based on imports
            # Engine: def calculate_panchavargiya_bala(planets, asc_lon):
            pv_balas = calculate_panchavargiya_bala(v_planets_map, v_asc)
            
            p_strength = pv_balas.get(planet, {}).get("total", 0)
            
            valid_candidates.append({
                "planet": planet,
                "strength": p_strength,
                "role": role
            })
            
    # 3. Selection
    # If no aspects -> Munthesh.
    if not valid_candidates:
        return {
            "year_lord": munthesh,
            "candidates": candidates,
            "note": "No candidate aspected Lagna. Munthesh selected."
        }
        
    # If tie -> Strongest.
    # Sort by strength descending
    valid_candidates.sort(key=lambda x: x["strength"], reverse=True)
    winner = valid_candidates[0]["planet"]
    
    return {
        "year_lord": winner,
        "candidates": candidates,
        "valid_candidates_details": valid_candidates,
        "note": f"Selected {winner} based on highest Panchavargiya Bala ({valid_candidates[0]['strength']:.2f})"
    }
