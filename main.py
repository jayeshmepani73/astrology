from config import BIRTH, DIVISIONS
from astronomy.ephemeris import get_planets, get_ascendant, to_dms, get_julian_day
from astrology.chara_karaka import chara_karakas
from exporters.json_exporter import export_chart, export_generic_data

# Import new modules
from astrology.arudha import all_arudhas
from astrology.kp import kp_sub_and_sublord
from astrology.bhava_chalit import bhava_chalit_cusps, get_house_planet_mapping
from astrology.special_lagnas import hora_lagna, ghati_lagna, pranapada_lagna, vighati_lagna, indu_lagna, sree_lagna
from astrology.sphutas import calculate_sphutas
from astrology.upagraha import time_based_upagrahas

def main():
    print("Calculating Planetary Positions...")
    planets = get_planets(BIRTH)
    asc = get_ascendant(BIRTH)
    jd = get_julian_day(BIRTH) # You might need to ensure this function exists or import logic
    
    # 1. Standard Divisional Charts
    print(f"Generating Divisional Charts ({len(DIVISIONS)})...")
    for d in DIVISIONS:
        export_chart(d, planets, asc)
        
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
    print("Calculating Bhava Chalit...")
    cusps = bhava_chalit_cusps(jd, BIRTH["latitude"], BIRTH["longitude"])
    # Convert tuple to list for processing if needed
    mapping = get_house_planet_mapping(planets, cusps)
    bhava_data = {
        "cusps": {i+1: to_dms(c) for i, c in enumerate(cusps)},
        "planet_mapping": mapping
    }
    export_generic_data("Bhava_Chalit", bhava_data)
    
    # 5. Special Lagnas
    print("Calculating Special Lagnas...")
    sun_lon = planets["Sun"]
    moon_lon = planets["Moon"]
    
    special = {
        "Hora Lagna": to_dms(hora_lagna(BIRTH, sun_lon)),
        "Ghati Lagna": to_dms(ghati_lagna(BIRTH, sun_lon)),
        "Vighati Lagna": to_dms(vighati_lagna(BIRTH, sun_lon)),
        "Pranapada Lagna": to_dms(pranapada_lagna(BIRTH, asc)),
        "Indu Lagna": to_dms(indu_lagna(asc, moon_lon)),
        "Sree Lagna": to_dms(sree_lagna(BIRTH, moon_lon))
    }
    export_generic_data("Special_Lagnas", special)
    
    # 6. Sphutas (Sensitive Points)
    print("Calculating Sphutas...")
    # Need Gulika from time_based_upagrahas
    upagrahas = time_based_upagrahas(BIRTH)
    gulika_lon = upagrahas.get("Gulika", 0.0)
    
    sphutas = calculate_sphutas(planets, asc, gulika_lon)
    export_generic_data("Sphutas", {k: to_dms(v) for k,v in sphutas.items()})

    print("✅ All charts and datasets from non_divisional_charts.py have been integrated and exported.")

if __name__ == "__main__":
    main()
