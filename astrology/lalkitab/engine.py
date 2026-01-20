
from astrology.yogas.utils import get_house_num_from_lagna, get_sign
from astrology.constants import ARTIFICIAL_PLANETS, HOUSE_SIGNIFICATORS_LK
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

LK_DASHA_SEQ = [
    ("Jupiter", 6), ("Sun", 2), ("Moon", 1), ("Venus", 3), ("Mars", 6),
    ("Mercury", 2), ("Saturn", 6), ("Rahu", 6), ("Ketu", 3)
]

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
