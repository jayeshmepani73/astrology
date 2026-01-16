import sys
import os

# Add debug config path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "tests/scripts/debug")))

from config import BIRTH, DIVISIONS
from astronomy.ephemeris import get_planets, get_ascendant, to_dms, get_julian_day
from astrology.chara_karaka import chara_karakas
from exporters.json_exporter import export_chart, export_generic_data, export_bhava_chart

# Import new modules
from astrology.arudha import all_arudhas
from astrology.kp import kp_sub_and_sublord
from astrology.bhava_chalit import bhava_chalit_cusps, get_house_planet_mapping
from astrology.special_lagnas import hora_lagna, ghati_lagna, vighati_lagna, indu_lagna, sree_lagna
from astrology.sphutas import calculate_sphutas
import astrology.upagraha as upagraha_module
from astrology.pranapada import compute_pranapada
from astronomy.retro_combust import compute_retrograde_and_combust

from astrology.yogas.engine import YogaVerifier
import os

def main():
    print("Calculating Planetary Positions...")
    planets = get_planets(BIRTH)
    asc = get_ascendant(BIRTH)
    jd = get_julian_day(BIRTH)
    
    # -------------------------------------------------------------------------
    # 4. Upagrahas (11 Strict Parāśarī)
    # -------------------------------------------------------------------------
    print("Calculating Upagrahas (Strict Parāśarī)...")
    sun_lon = planets["Sun"]
    upagrahas = upagraha_module.compute_all_upagrahas(sun_lon, BIRTH)
    
    # Calculate Pranapada specially for D1 integration
    # Using 'natal' Sun as default per BPHS strict preference
    pp_data = compute_pranapada(BIRTH, sun_reference='natal')
    pp_lon = pp_data['pranapada_deg']
    
    # Planetary States (Retrograde & Combustion) - compute early for chart integration
    print("Calculating Planetary States (Retrograde/Combustion)...")
    planetary_states = compute_retrograde_and_combust(jd, use_nodes='mean')
    
    # Create a master body list for D1
    # This ensures Pranapada and all Upagrahas appear in D1.json
    all_bodies_d1 = {**planets, **upagrahas} # Merged upagrahas
    all_bodies_d1["Pranapada"] = pp_lon
    
    # -------------------------------------------------------------------------
    # Yoga Verification (D1)
    # -------------------------------------------------------------------------
    print("Running Yoga Verification Engine...")
    yoga_db_path = os.path.abspath("tests/data/yogas_merged_comprehensive.json")

    # Load yoga database to get rules
    import json
    yoga_rules = {}
    if os.path.exists(yoga_db_path):
        with open(yoga_db_path, 'r', encoding='utf-8') as f:
            yoga_data = json.load(f)
            if isinstance(yoga_data, dict) and "yogas" in yoga_data:
                yoga_list = yoga_data["yogas"]
            elif isinstance(yoga_data, list):
                yoga_list = yoga_data
            else:
                yoga_list = []

        # Create mapping from yoga name to rule
        for yoga in yoga_list:
            yoga_rules[yoga.get('name', '')] = yoga.get('rule', 'No specific rule defined')

    verifier = YogaVerifier(yoga_db_path)
    # Note: verifier uses standard planets dict (needs clean names), all_bodies_d1 has upagrahas too.
    # YogaVerifier.verify_chart expects standard planets. passing planets (original) is safer,
    # or ensure verify_chart ignores extras.
    # Passing 'planets' (Sun..Ketu) is verified to work.
    d1_yogas = verifier.verify_chart(planets, asc, all_bodies=all_bodies_d1)

    # Add rule field to each yoga
    for yoga in d1_yogas:
        name = yoga.get('name', '')
        if name in yoga_rules:
            yoga['rule'] = yoga_rules[name]
        else:
            yoga['rule'] = 'Rule not found in database'

    if d1_yogas:
        print(f"  > Detected {len(d1_yogas)} Yogas in D1.")

    # 1. Standard Divisional Charts
    print(f"Generating Divisional Charts ({len(DIVISIONS)})...")
    for d in DIVISIONS:
        # Pass the master list to export_chart for D1 with planetary states
        # Pass the master list to export_chart for all divisions (D1..D300)
        # This ensures Upagrahas and Pranapada appear in all divisional charts.
        
        # Attach yogas only to D1
        current_yogas = d1_yogas if d == 1 else None
        
        export_chart(d, all_bodies_d1, asc, planetary_states=planetary_states, yogas=current_yogas)

    # 1.1 Recast Charts (Sun Chart, Moon Chart)
    print("Generating Recast Charts (Sun, Moon)...")
    # Sun Chart: Ascendant = Sun Position
    export_chart(1, all_bodies_d1, planets["Sun"], planetary_states=planetary_states, filename="Sun_Chart", chart_name="Surya Lagna (Sun Chart)")
    
    # Moon Chart: Ascendant = Moon Position
    export_chart(1, all_bodies_d1, planets["Moon"], planetary_states=planetary_states, filename="Moon_Chart", chart_name="Chandra Lagna (Moon Chart)")
    
    # 2. Arudha Lagna & Padas
    print("Calculating Arudha Padas...")
    arudhas = all_arudhas(asc, planets)
    export_generic_data("Arudha", {k: to_dms(v) for k,v in arudhas.items()})
    
    # 3. KP System
    print("Calculating KP Sub-Lords...")
    kp_data = {k: kp_sub_and_sublord(v) for k,v in planets.items()}
    kp_data["Ascendant"] = kp_sub_and_sublord(asc)
    export_generic_data("KP_System", kp_data)
    
    # 4. Bhava Chalit
    # 4. Bhava Chalit
    print("Calculating Bhava Chalit (Sripati)...")
    sandhis, midpoints = bhava_chalit_cusps(jd, BIRTH["latitude"], BIRTH["longitude"])
    mapping = get_house_planet_mapping(planets, (sandhis, midpoints))
    
    # Export Chart Format (NEW style)
    # Pass sandhis as 'cusps' for compatibility, or update exporter signature?
    # Existing exporter takes 'cusps' list. Sandhis are the Starts.
    export_bhava_chart(sandhis, mapping, planets, midpoints=midpoints)

    # 5. Special Lagnas
    print("Calculating Special Lagnas...")
    sun_lon = planets["Sun"]
    moon_lon = planets["Moon"]
    
    special = {
        "Hora Lagna": to_dms(hora_lagna(BIRTH, sun_lon)),
        "Ghati Lagna": to_dms(ghati_lagna(BIRTH, sun_lon)),
        "Vighati Lagna": to_dms(vighati_lagna(BIRTH, sun_lon)),
        "Pranapada Lagna": to_dms(pp_lon), # Used calculated PP
        "Indu Lagna": to_dms(indu_lagna(asc, moon_lon)),
        "Sree Lagna": to_dms(sree_lagna(BIRTH, moon_lon))
    }
    export_generic_data("Special_Lagnas", special)
    
    # 6. Sphutas
    print("Calculating Sphutas...")
    gulika_lon = upagrahas.get("Gulika", 0.0)
    sphutas = calculate_sphutas(planets, asc, gulika_lon)
    export_generic_data("Sphutas", {k: to_dms(v) for k,v in sphutas.items()})

    # 7. Chara Karakas (Jaimini)
    print("Calculating Chara Karakas...")
    karakas = chara_karakas(planets)
    export_generic_data("Chara_Karakas", karakas)
    
    # 8. Export Planetary States JSON (separate reference file)
    export_generic_data("Planetary_States", planetary_states)

    print("[SUCCESS] All charts and datasets from non_divisional_charts.py have been integrated and exported.")

if __name__ == "__main__":
    main()
