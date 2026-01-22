
from astrology.yogas.utils import get_house_num_from_lagna, get_sign
from astrology.constants import ARTIFICIAL_PLANETS, HOUSE_SIGNIFICATORS_LK, LK_DASHA_SEQ
from astronomy.ephemeris import calculate_planets, calculate_houses
from astrology.tajika.engine import calculate_varshpravesh

# ==============================================================================
# CORE ENGINE
# ==============================================================================

def calculate_lk_chart(planets, asc_sign):
    """
    Lal Kitab Chart: Houses aligned with Signs (Aries=1).
    """
    return {p: get_house_num_from_lagna(get_sign(lon), asc_sign) for p, lon in planets.items()}

def detect_artificial_planets(lk_positions):
    """
    Detects Masnui Grah (Artificial Planets) formed by conjunction in same house.
    """
    house_occupants = {}
    for p, h in lk_positions.items():
        house_occupants.setdefault(h, []).append(p)
    artificial = []
    for h, occupants in house_occupants.items():
        occ_set = set(occupants)
        for (p1, p2), result in ARTIFICIAL_PLANETS.items():
            if p1 in occ_set and p2 in occ_set:
                artificial.append({
                    "components": (p1, p2), "result_planet": result, "house": h,
                    "description": f"Creation of Artificial {result} due to {p1}-{p2} conjunction in House {h}."
                })
    return artificial

def check_blind_horoscope(lk_positions):
    p10 = [p for p, h in lk_positions.items() if h == 10]
    p4 = [p for p, h in lk_positions.items() if h == 4]
    p7 = [p for p, h in lk_positions.items() if h == 7]
    res = {"is_blind": False, "is_half_blind": False, "description": []}
    if p10 and not p4:
        res["is_blind"] = True
        res["description"].append("Blind Horoscope: 10th House occupied while 4th House is empty.")
    if "Sun" in p4 and "Saturn" in p7:
        res["is_half_blind"] = True
        res["description"].append("Half-Blind (Ratandha): Sun in 4th and Saturn in 7th.")
    return res

def check_dharmi_teva(lk_positions):
    is_dharmi = False
    reasons = []
    house_occupants = {}
    for p, h in lk_positions.items():
        house_occupants.setdefault(h, []).append(p)
    for h, occ in house_occupants.items():
        if "Saturn" in occ and "Jupiter" in occ:
            is_dharmi = True
            reasons.append(f"Saturn-Jupiter Conjunction in House {h}")
    for p in ["Rahu", "Ketu"]:
        if lk_positions.get(p) == 4:
            is_dharmi = True
            reasons.append(f"{p} in 4th House")
    return {"is_dharmi": is_dharmi, "reasons": reasons}

def check_sleeping_planets_and_houses(lk_positions):
    """
    Checks for Sleeping Planets (Soya Grah) and Sleeping Houses (Soya Bhav).
    Based on Lal Kitab Vacancy Rules and Basic Aspects.
    """
    # 1. Sleeping Planets (Half-Chart Vacancy)
    # Rule: If 1-6 Empty -> 7-12 Sleeping. If 7-12 Empty -> 1-6 Sleeping.
    occupied_houses = set(lk_positions.values())
    
    first_half = {1, 2, 3, 4, 5, 6}
    second_half = {7, 8, 9, 10, 11, 12}
    
    has_1_6 = bool(occupied_houses & first_half)
    has_7_12 = bool(occupied_houses & second_half)
    
    sleeping_planets = []
    soya_type = "None"
    
    if not has_1_6 and has_7_12:
        soya_type = "Planets in 7-12 Sleeping (1-6 Empty)"
        sleeping_planets = [p for p, h in lk_positions.items() if h in second_half]
        
    elif not has_7_12 and has_1_6:
        soya_type = "Planets in 1-6 Sleeping (7-12 Empty)"
        sleeping_planets = [p for p, h in lk_positions.items() if h in first_half]
        
    # Additional specific rules for individual planets
    # If no planet in House 10 -> planets in House 2 sleep.
    if 10 not in occupied_houses:
        for p, h in lk_positions.items():
            if h == 2 and p not in sleeping_planets:
                sleeping_planets.append(p)
                
    # If no planet in House 2 -> planets in House 10 and House 9 sleep.
    if 2 not in occupied_houses:
        for p, h in lk_positions.items():
            if h in [9, 10] and p not in sleeping_planets:
                sleeping_planets.append(p)

    # 2. Sleeping Houses (Soya Bhav)
    # Rule: House is Empty AND Unaspected.
    # LK Aspects used here:
    # - Direct (7th): Planet in X aspects X+6.
    # - Special: 8th aspects 2nd (Retrograde aspect).
    # - Special: 3rd aspects 9th and 11th? (Keep simple 1/7 + 8/2 for now).
    
    sleeping_houses = []
    
    for h in range(1, 13):
        if h in occupied_houses: continue
        
        is_aspected = False
        
        # Check 7th aspect (Opposition)
        # Planet in (h + 6 - 1) % 12 + 1 would aspect h
        aspecting_house = (h + 6 - 1) % 12 + 1
        if aspecting_house in occupied_houses:
            is_aspected = True
            
        # Check 8th -> 2nd
        if h == 2:
            if 8 in occupied_houses: is_aspected = True
            
        if not is_aspected:
            sleeping_houses.append(h)
            
    return {
        "Soya_Type": soya_type,
        "Sleeping_Planets": sleeping_planets,
        "Sleeping_Houses": sleeping_houses,
        "Description": "Sleeping Planets give no results until awakened. Sleeping Houses contain no destiny until activated."
    }

# ==============================================================================
# VARSHPHAL
# ==============================================================================

def calculate_lk_varshphal(birth_data, target_year):
    vp_data = calculate_varshpravesh(birth_data, target_year)
    vp_dt, lat, lon = vp_data["datetime"], birth_data["latitude"], birth_data["longitude"]
    planets = calculate_planets(vp_dt, lat, lon)
    cusps, _ = calculate_houses(vp_dt, lat, lon)
    planet_houses = {}
    for p, p_lon in planets.items():
        p_lon_norm = p_lon % 360
        found = False
        for i in range(12):
            h_start, h_end = cusps[i], cusps[(i+1)%12]
            if (h_start < h_end and h_start <= p_lon_norm < h_end) or \
               (h_start > h_end and (p_lon_norm >= h_start or p_lon_norm < h_end)):
                planet_houses[p] = i + 1
                found = True
                break
        if not found: planet_houses[p] = 1
    return {
        "year": target_year, "pravesh_time": vp_dt, "planets_in_houses": planet_houses,
        "masnui_grahas": detect_artificial_planets(planet_houses),
        "meta": "Lal Kitab Varshphal (Fixed Aries Lagna equivalent)"
    }

# ==============================================================================
# DASHA (35-YEAR CYCLE)
# ==============================================================================


def calculate_lk_35_year_cycle(current_age_years):
    cycle_num = int(current_age_years // 35) + 1
    age_in_cycle = current_age_years % 35
    accum = 0.0
    for planet, dur in LK_DASHA_SEQ:
        if accum <= age_in_cycle < (accum + dur):
            return {
                "system": "Lal Kitab 35-Year Cycle", "cycle_number": cycle_num,
                "maha_dasha": planet, "duration": dur,
                "start_age": (cycle_num - 1) * 35 + accum,
                "end_age": (cycle_num - 1) * 35 + accum + dur,
                "balance_remaining": (accum + dur) - age_in_cycle
            }
        accum += dur
    return None

# ==============================================================================
# REMEDIES
# ==============================================================================

class LalKitabRemedy:
    def __init__(self, description, type, planet=None, house=None, duration_days=43):
        self.description, self.type, self.planet, self.house, self.duration_days = description, type, planet, house, duration_days
    def to_dict(self):
        return {"description": self.description, "type": self.type, "planet": self.planet, "house": self.house, "duration": self.duration_days}

COMMON_REMEDIES = {
    "Sun": [LalKitabRemedy("Throw wheat/copper coin in running water.", "General", "Sun"), LalKitabRemedy("Do not accept wheat/jaggery as charity.", "General", "Sun")],
    "Moon": [LalKitabRemedy("Keep a vessel of water at bedside at night, pour in roots of Kikar tree in morning.", "General", "Moon")],
    "Mars": [LalKitabRemedy("Float Batasha (sugar drops) in running water.", "General", "Mars")]
}

def get_remedies_for_planet(planet_name):
    return [r.to_dict() for r in COMMON_REMEDIES.get(planet_name, [])]
