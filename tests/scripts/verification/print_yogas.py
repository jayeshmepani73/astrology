
import sys
import os
sys.path.append(os.path.abspath("."))
sys.path.append(os.path.abspath("tests/scripts/debug"))


# Remove these imports as we use JSON data now
# from config import BIRTH
# from astronomy.ephemeris import get_planets, get_ascendant
from astrology.yogas.engine import YogaVerifier

import json
import re

# Rashi Mapping
RASHI_MAP = {
    "Aries": 0, "Taurus": 1, "Gemini": 2, "Cancer": 3,
    "Leo": 4, "Virgo": 5, "Libra": 6, "Scorpio": 7,
    "Sagittarius": 8, "Capricorn": 9, "Aquarius": 10, "Pisces": 11
}

def parse_dms_degree(dms_str):
    """
    Parse DMS string like "10° 40' 14.93"" into float degrees.
    """
    if not isinstance(dms_str, str): return 0.0
    # Clean string
    dms_str = dms_str.replace('"', '').strip()
    
    # regex for D M S
    m = re.match(r"(\d+)°\s*(\d+)'\s*([\d\.]+)", dms_str)
    if m:
        d = int(m.group(1))
        m_min = int(m.group(2))
        s = float(m.group(3))
        return d + m_min/60.0 + s/3600.0
    return 0.0

def load_chart_json(chart_name):
    """
    Load specific chart JSON from output directory and convert to engine format.
    Returns dict: {planet_name: absolute_longitude}
    """
    try:
        path = os.path.abspath(f"output/{chart_name}.json")
        if not os.path.exists(path):
            return None
            
        with open(path, 'r') as f:
            data = json.load(f)
            
        chart_planets = {}
        # Iterate through houses to find planets
        if "houses" in data:
            for house in data["houses"]:
                if "planetary_positions" in house:
                    for p in house["planetary_positions"]:
                        p_name = p.get("planet")
                        rashi_name = house.get("rashi")
                        degree_str = p.get("degree") # usage of degree relative to sign
                        
                        if p_name and rashi_name and degree_str:
                            sign_idx = RASHI_MAP.get(rashi_name, 0)
                            deg_float = parse_dms_degree(degree_str)
                            abs_lon = (sign_idx * 30.0) + deg_float
                            chart_planets[p_name] = abs_lon
                            
        return chart_planets
    except Exception as e:
        print(f"Error loading {chart_name}: {e}")
        return None


def main():
    print("Loading D1 Chart for Base Planets...")
    d1_data = load_chart_json("D1")
    
    if not d1_data:
        print("Error: Could not load D1.json. Exiting.")
        return

    # Extract Ascendant
    asc = d1_data.get("Asc", 0.0)
    
    # Planets dict is just the D1 data (it includes Upagrahas which is fine, 
    # verify_chart filters what it needs)
    planets = d1_data
    
    print(f"Loaded D1. Ascendant: {asc}")
    
    special_lagnas = {}
    try:
        sl_path = os.path.abspath("output/Special_Lagnas.json")
        if os.path.exists(sl_path):
            with open(sl_path, 'r') as f:
                data = json.load(f)
                for k, v in data.items():
                    # Special Lagnas are usually absolute longitudes in DMS
                    special_lagnas[k] = parse_dms_degree(v)
            print(f"Loaded {len(special_lagnas)} Special Lagnas.")
    except Exception as e:
        print(f"Warning: Could not load special lagnas: {e}")

    # 3. Load Arudha Padas (AL, A2-A12, UL)
    arudhas = {}
    try:
        ar_path = os.path.abspath("output/Arudha.json")
        if os.path.exists(ar_path):
            with open(ar_path, 'r') as f:
                data = json.load(f)
                for k, v in data.items():
                    arudhas[k] = parse_dms_degree(v)
            print(f"Loaded {len(arudhas)} Arudha Padas.")
    except Exception as e:
        print(f"Warning: Could not load arudhas: {e}")

    # 4. Load Divisional Charts
    external_charts = {}
    charts_to_load = ["D1", "D2", "D9", "D10", "D12", "D60"]
    print("Loading External Charts...")
    for c_name in charts_to_load:
        c_data = load_chart_json(c_name)
        if c_data:
            external_charts[c_name] = c_data
            print(f"  - {c_name}: Loaded {len(c_data)} bodies")
    
    print("Initializing Yoga Verifier...")
    db_path = os.path.abspath("tests/data/yogas_merged_comprehensive.json")
    verifier = YogaVerifier(db_path)
    
    print("Verifying Chart...")
    results = verifier.verify_chart(planets, asc, special_lagnas=special_lagnas, external_charts=external_charts, arudhas=arudhas)
    
    print(f"\n[RESULT] Detected {len(results)} Yogas:")
    for y in results:
        print(f"- {y['name']}")

if __name__ == "__main__":
    main()
