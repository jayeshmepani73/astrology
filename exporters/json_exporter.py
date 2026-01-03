import json, os
from astronomy.ephemeris import to_dms
from astrology.divisional import divisional
from astrology.upagraha import aprakasha_upagrahas, time_based_upagrahas
from astrology.nakshatra import get_nakshatra_info
from config import AYANAMSA, BIRTH

SIGNS = [
    "Aries","Taurus","Gemini","Cancer","Leo","Virgo",
    "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"
]

def export_chart(division, planets, asc, out_dir="output", filename=None, chart_name=None):
    houses_data = {i: [] for i in range(12)}
    
    # Aprakasha Upagrahas (Sun-based)
    sun_lon = planets["Sun"]
    # Check if 'Dhuma' is already in planets (optimization)
    if "Dhuma" not in planets:
        aprakasha = aprakasha_upagrahas(sun_lon)
        # Time-based in export removed? Ideally passed in 'planets' if pre-calculated
        # But to be safe, calculation logic here might be redundant if passed in.
        # Let's assume 'planets' contains EVERYTHING user wants to plot.
        # If not, we merge.
        all_bodies = {**planets, **aprakasha}
        # time_based needs birth? Avoid recalc if not needed, but safe to keep for now if not passed
        try:
            time_based = time_based_upagrahas(BIRTH) 
            all_bodies.update(time_based)
        except:
            pass
    else:
        all_bodies = planets

    for p, lon in all_bodies.items():
        s, d = divisional(lon, division)
        nak_name, pada, nak_lord = get_nakshatra_info(lon)
        
        houses_data[s].append({
            "planet": p,
            "longitude": to_dms(lon),
            "degree": to_dms(d),
            "nakshatra": nak_name,
            "pada": pada,
            "nakshalord": nak_lord
        })

    # Determine Ascendant Sign for the chosen division
    asc_sign, d = divisional(asc, division)
    nak_name, pada, nak_lord = get_nakshatra_info(asc)
    houses_data[asc_sign].append({
        "planet": "Asc",
        "longitude": to_dms(asc),
        "degree": to_dms(d),
        "nakshatra": nak_name,
        "pada": pada,
        "nakshalord": nak_lord
    })

    # Order houses starting from the sign containing the Ascendant (House 1)
    chart_houses = []
    for h in range(1, 13):
        rashi_idx = (asc_sign + h - 1) % 12
        # Sort planets in house for better readability (Asc first, then others)
        sorted_planets = sorted(houses_data[rashi_idx], key=lambda x: x["planet"] != "Asc")
        
        chart_houses.append({
            "house": h,
            "rashi": SIGNS[rashi_idx],
            "planetary_positions": sorted_planets
        })

    final_filename = filename if filename else f"D{division}"
    final_chartname = chart_name if chart_name else f"D{division}"

    chart = {
        "chart": final_chartname,
        "system": "Parashari",
        "ayanamsa": AYANAMSA,
        "source": "Derived from D1" if division > 1 else "Direct Calculation",
        "houses": chart_houses
    }

    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/{final_filename}.json", "w") as f:
        json.dump(chart, f, indent=2)

from astrology.bhava_chalit import calculate_bhava_bala

def export_bhava_chart(cusps, planet_mapping, planets, midpoints=None, out_dir="output"):
    """Export Bhava Chalit in a chart-like format relative to Houses."""
    # cusps is list of 12 degrees (Sandhis - House Starts)
    
    houses_data = [] # 1-12
    
    # Organize planets by house
    p_by_h = {i: [] for i in range(1, 13)}
    for p, h_num in planet_mapping.items():
        if h_num != -1:
            p_by_h[h_num].append(p)
            
    # Lookup Sign Names for Cusp Start
    for i in range(12):
        h_num = i + 1
        cusp_deg = cusps[i]
        mid_deg = midpoints[i] if midpoints else None
        
        # Sign of the cusp
        sign_idx = int(cusp_deg / 30)
        sign_name = SIGNS[sign_idx]
        
        # Planets in this house
        p_list = []
        for p_name in p_by_h[h_num]:
            lon = planets[p_name]
            nak, pad, lord = get_nakshatra_info(lon)
            
            # Calculate Strength if midpoints available
            bala_val = None
            if midpoints:
                bala_val = calculate_bhava_bala(lon, h_num, cusps, midpoints)
                
            p_obj = {
                "planet": p_name,
                "longitude": to_dms(lon),
                "nakshatra": nak,
                "pada": pad,
                "nakshalord": lord
            }
            if bala_val is not None:
                p_obj["bhava_bala"] = round(bala_val, 2)
                p_obj["strength_desc"] = f"{bala_val:.1f}%"
                
            p_list.append(p_obj)
            
        h_obj = {
            "house": h_num,
            "cusp_longitude": to_dms(cusp_deg),
            "cusp_sign": sign_name,
            "planetary_positions": p_list
        }
        if mid_deg is not None:
            h_obj["midpoint_longitude"] = to_dms(mid_deg)
            
        houses_data.append(h_obj)
        
    chart = {
        "chart": "Bhava Chalit (Sripati)",
        "system": "Sripati Paddhati (Manual)",
        "ayanamsa": AYANAMSA,
        "houses": houses_data
    }
    
    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/Bhava_Chalit_Chart.json", "w") as f:
        json.dump(chart, f, indent=2)

def export_generic_data(filename, data, out_dir="output"):
    """Export arbitrary dictionary data to JSON."""
    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/{filename}.json", "w") as f:
        json.dump(data, f, indent=2, default=str)
