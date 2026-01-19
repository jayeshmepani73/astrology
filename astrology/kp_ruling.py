
from astrology.constants import SIGN_LORDS, NAKSHATRA_LORDS
from astrology.kp import kp_sub_and_sublord
from astrology.yogas.utils import get_sign, get_nakshatra_info
from astronomy.sun_times import get_sunrise_sunset_time

def get_day_lord(dt, lat, lon):
    """
    Returns the Day Lord (Vara Swami) based on Sunrise.
    If time < sunrise, it's previous day's lord.
    """
    sunrise, _ = get_sunrise_sunset_time(dt, lat, lon)
    
    # Python weekday: Mon=0, Tue=1 ... Sun=6
    # Vedic: Sun=0, Mon=1...
    # Mapping: {0: Moon, 1: Mars, 2: Mer, 3: Jup, 4: Ven, 5: Sat, 6: Sun}
    
    # Effective datetime check
    check_date = dt
    if dt < sunrise:
        # Before sunrise, belongs to previous day
        check_date = dt - datetime.timedelta(days=1)
        
    wd_idx = check_date.weekday() # Mon=0...
    
    # Map to Planet
    # Mon(0)->Moon, Tue(1)->Mars, Wed(2)->Mer, Thu(3)->Jup, Fri(4)->Ven, Sat(5)->Sat, Sun(6)->Sun
    mapping = {
        0: "Moon", 1: "Mars", 2: "Mercury", 3: "Jupiter", 
        4: "Venus", 5: "Saturn", 6: "Sun"
    }
    
    return mapping[wd_idx]

def get_kerala_ruling_planets(judgment_data):
    """
    Captures Ruling Planets (RP) at the moment of judgment.
    Hierarchy:
    1. Ascendant Star Lord
    2. Ascendant Sign Lord
    3. Moon Star Lord
    4. Moon Sign Lord
    5. Day Lord
    
    Args:
        judgment_data (dict): Chart data for the moment of judgment.
                              Includes 'ascendant' (lon), 'planets' (dict), 'date' (dt), 'lat', 'lon'.
                              
    Returns:
        dict: Ordered RPs and Nodes acting as agents.
    """
    # 1. Day Lord
    day_lord = get_day_lord(judgment_data["date"], judgment_data["latitude"], judgment_data["longitude"])
    
    # 2. Moon Lords
    moon_lon = judgment_data["planets"]["Moon"]
    moon_sign = int(moon_lon / 30)
    moon_sign_lord = SIGN_LORDS[moon_sign]
    
    # KP Sub/Star info
    m_info = kp_sub_and_sublord(moon_lon)
    moon_star_lord = m_info["nakshatra_lord"]
    moon_sub_lord = m_info["sub_lord"]
    
    # 3. Ascendant Lords
    asc_lon = judgment_data["ascendant"]
    asc_sign = int(asc_lon / 30)
    asc_sign_lord = SIGN_LORDS[asc_sign]
    
    a_info = kp_sub_and_sublord(asc_lon)
    asc_star_lord = a_info["nakshatra_lord"]
    asc_sub_lord = a_info["sub_lord"]
    
    # 4. Construct Output
    # Standard 5 RPs
    rps = {
        "Ascendant Star Lord": asc_star_lord,
        "Ascendant Sign Lord": asc_sign_lord,
        "Moon Star Lord": moon_star_lord,
        "Moon Sign Lord": moon_sign_lord,
        "Day Lord": day_lord
    }
    
    # Add Nodes (Agents) logic?
    # If a Ruling Planet is in the sign of a Node? Or conjoined?
    # Usually: "If a Node is in the sign of an RP, the Node is stronger than the RP and replaces/acts for it."
    # We will compute and return this info but not replace blindly.
    
    # Nodes occupancy
    nodes_in_signs = {}
    if "Rahu" in judgment_data["planets"]:
        r_sign = int(judgment_data["planets"]["Rahu"] / 30)
        r_lord = SIGN_LORDS[r_sign]
        # Rahu acts for r_lord
        if r_lord not in nodes_in_signs: nodes_in_signs[r_lord] = []
        nodes_in_signs[r_lord].append("Rahu")
        
    if "Ketu" in judgment_data["planets"]:
        k_sign = int(judgment_data["planets"]["Ketu"] / 30)
        k_lord = SIGN_LORDS[k_sign]
        if k_lord not in nodes_in_signs: nodes_in_signs[k_lord] = []
        nodes_in_signs[k_lord].append("Ketu")
        
    agents = {}
    for role, planet in rps.items():
        if planet in nodes_in_signs:
            agents[role] = nodes_in_signs[planet] # List of nodes
            
    return {
        "ruling_planets": rps,
        "node_agents": agents,
        "full_details": {
            "asc_sub": asc_sub_lord,
            "moon_sub": moon_sub_lord
        }
    }
