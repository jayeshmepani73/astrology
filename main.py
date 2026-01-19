import sys
import os
import datetime

# Add debug config path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "tests/scripts/debug")))

from config import BIRTH, DIVISIONS
from astronomy.ephemeris import get_planets, get_ascendant, to_dms, get_julian_day, get_ayanamsa
from astrology.chara_karaka import chara_karakas
from astronomy.sun_times import get_birth_datetime, get_sunrise_sunset

from exporters.json_exporter import (
    export_chart, export_generic_data, export_bhava_chart, export_dasha_timeline
)

# -----------------------------------------------------------------------------
# IMPORT ALL ASTROLOGY MODULES
# -----------------------------------------------------------------------------

# 1. Existing
from astrology.arudha import all_arudhas, get_formatted_arudhas
from astrology.kp import kp_sub_and_sublord, calculate_all_kp_significators
from astrology.bhava_chalit import bhava_chalit_cusps, get_house_planet_mapping
from astrology.special_lagnas import get_all_special_lagnas
from astrology.sphutas import get_formatted_sphutas
import astrology.upagraha as upagraha_module
from astrology.pranapada import compute_pranapada
from astronomy.retro_combust import compute_retrograde_and_combust
from astrology.yogas.engine import YogaVerifier

# 2. New Systems
from astrology.dasha.vimsottari import generate_vimsottari_sequence
from astrology.dasha.chara import get_chara_dasha_sequence
from astrology.dasha.yogini import generate_yogini_sequence
from astrology.panchanga import get_panchanga
from astrology.ashtakavarga import calculate_sav, calculate_bav
from astrology.tajika.engine import calculate_panchavargiya_bala, calculate_muntha, calculate_saham
from astrology.lalkitab.engine import calculate_lk_chart, check_blind_horoscope, check_dharmi_teva, detect_artificial_planets
from astrology.bhrigu import calculate_bhrigu_bindu, get_bhrigu_bindu_info


def main():
    print("======================================================================")
    print("    VEDIC ASTROLOGY ENGINE - FULL INTEGRATION RUN")
    print("======================================================================\\n")
    
    # 0. Core Calculations
    print("[1/10] Core Ephemeris Calculations...")
    planets = get_planets(BIRTH)
    for p, lon in planets.items():
        print(f"  {p}: {lon:.4f}")
    asc = get_ascendant(BIRTH)
    jd = get_julian_day(BIRTH)
    birth_dt = get_birth_datetime(BIRTH)
    ayanamsa_val = get_ayanamsa(jd)

    # Planetary States (Retrograde/Combustion)
    planetary_states = compute_retrograde_and_combust(jd, use_nodes='mean')
    export_generic_data("Planetary_States", planetary_states)
    
    # Upagrahas & Pranapada
    sun_lon = planets["Sun"]
    upagrahas = upagraha_module.compute_all_upagrahas(sun_lon, BIRTH)
    pp_data = compute_pranapada(BIRTH, sun_reference='natal')
    pp_lon = pp_data['pranapada_deg']
    
    # Merge for D1 Chart
    all_bodies_d1 = {**planets, **upagrahas}
    all_bodies_d1["Pranapada"] = pp_lon
    
    # -------------------------------------------------------------------------
    # 1. Yogas
    # -------------------------------------------------------------------------
    print("[2/10] Yoga Verification (Parashari)...")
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
    d1_yogas = verifier.verify_chart(planets, asc, all_bodies=all_bodies_d1)

    # Add rule field to each yoga (RESTORED LOGIC)
    for yoga in d1_yogas:
        name = yoga.get('name', '')
        if name in yoga_rules:
            yoga['rule'] = yoga_rules[name]
        else:
            yoga['rule'] = 'Rule not found in database'

    if d1_yogas:
        print(f"  > Detected {len(d1_yogas)} Yogas.")
        
    # -------------------------------------------------------------------------
    # 2. Charts (Divisional & Recast)
    # -------------------------------------------------------------------------
    print(f"[3/10] Generating Divisional Charts ({len(DIVISIONS)})...")
    birth_dt = get_birth_datetime(BIRTH) # Moved up for use in new blocks
    for d in DIVISIONS:
        current_yogas = d1_yogas if d == 1 else None
        export_chart(d, all_bodies_d1, asc, planetary_states=planetary_states, yogas=current_yogas)
        
    # RESTORED: Chart Name and Planetary States
    export_chart(1, all_bodies_d1, planets["Sun"], planetary_states=planetary_states, filename="Sun_Chart", chart_name="Surya Lagna (Sun Chart)")
    export_chart(1, all_bodies_d1, planets["Moon"], planetary_states=planetary_states, filename="Moon_Chart", chart_name="Chandra Lagna (Moon Chart)")
    
    # -------------------------------------------------------------------------
    print("[4/10] Calculating Panchanga...")
    panchanga_data = get_panchanga(planets["Sun"], planets["Moon"], BIRTH)
    # export_generic_data("Panchanga", panchanga_data) # Merged into Horoscope_Details
    
    # -------------------------------------------------------------------------
    # 4. Dashas (Vimsottari, Chara, Yogini)
    # -------------------------------------------------------------------------
    print("[5/10] Calculating Dashas...")
    
    # Vimsottari
    v_seq = generate_vimsottari_sequence(
        {"planets": planets, "date": birth_dt}, 
        depth=5
    )
    export_dasha_timeline(v_seq, filename="Vimsottari_Dasha_Timeline")
    
    # Chara
    chara_seq = get_chara_dasha_sequence(
        {"planets": planets, "ascendant": asc, "date": birth_dt},
        depth=3
    )
    export_dasha_timeline(chara_seq, filename="Jaimini_Chara_Dasha")

    # Yogini Dasha
    yogini_seq = generate_yogini_sequence(
        {"planets": planets, "date": birth_dt},
        depth=3
    )
    export_dasha_timeline(yogini_seq, filename="Yogini_Dasha_Timeline")
    
    # -------------------------------------------------------------------------
    # 5. KP System (Full)
    # -------------------------------------------------------------------------
    print("[6/10] Calculating KP System (Significators)...")
    kp_sub_lords = {k: kp_sub_and_sublord(v) for k,v in planets.items()}
    kp_sub_lords["Ascendant"] = kp_sub_and_sublord(asc)
    
    # KP Significators (Require Bhavas)
    sandhis, midpoints = bhava_chalit_cusps(jd, BIRTH["latitude"], BIRTH["longitude"])
    mapping = get_house_planet_mapping(planets, (sandhis, midpoints))
    kp_significators = calculate_all_kp_significators(planets, sandhis, mapping)
    
    export_generic_data("KP_System", {
        "Sub_Lords": kp_sub_lords,
        "Significators": kp_significators
    })
    
    # Bhava Chalit Export
    export_bhava_chart(sandhis, mapping, planets, midpoints=midpoints)
    
    # -------------------------------------------------------------------------
    # 6. Ashtakavarga
    # -------------------------------------------------------------------------
    print("[7/10] Calculating Ashtakavarga...")
    sav, all_bavs = calculate_sav(planets, asc)
    export_generic_data("Ashtakavarga", {
        "Sarvashtakavarga": sav,
        "Bhinnashtakavarga": all_bavs
    })

    # -------------------------------------------------------------------------
    # 7. Tajika / Varshaphal (Basic Elements)
    # -------------------------------------------------------------------------
    print("[8/10] Calculating Tajika Elements...")
    pancha_bala = calculate_panchavargiya_bala(planets, asc)
    
    # Muntha (For age 0 reference? or current age?)
    # Let's calculate Muntha for age 25 as sample or just 0?
    # Usually Varshaphal is per year. We'll dump base elements.
    muntha_0 = calculate_muntha(int(asc/30), 0)
    
    # Important Sahams
    sahams_val = {}
    is_day = True # Simplifying assumption for MVP or calc from sun_times
    # Check day/night
    sunrise, sunset = get_sunrise_sunset(BIRTH)
    if sunrise <= birth_dt <= sunset:
        is_day = True
    else:
        is_day = False
        
    for s_name in ["Punya", "Vidya", "Yasha", "Vitta"]: # Sample
        val = calculate_saham(s_name, planets, asc, is_day)
        if val: sahams_val[s_name] = val
        
    export_generic_data("Tajika_Elements", {
    })
    
    # -------------------------------------------------------------------------
    # NEW: Shadbala & Friendships & Extended Tables
    # -------------------------------------------------------------------------
    print("[8a/10] Calculating Shadbala & Shodashvarga...")
    from astrology.shadbala import ShadbalaCalculator
    
    # Initialize Calculator
    shad_calc = ShadbalaCalculator(planets, asc, jd, BIRTH)
    
    # 1. Full Breakdown
    total_shadbala, breakdown = shad_calc.calculate_all()
    
    # 2. Shodashvarga Table (Sign positions)
    shodashvarga_table = shad_calc.get_shodashvarga_table()
    
    # 3. Shodashvarga Bhav Table (House positions)
    shodashvarga_bhav = shad_calc.get_shodashvarga_bhav_table()
    
    # 4. Friendship Tables
    friendship_compound = shad_calc.get_friendship_table()
    friendship_permanent = shad_calc.get_permanent_table()
    friendship_temporal = shad_calc.get_temporal_table()
    
    # 5. Prastharashtakavarga (Full dot tables)
    from astrology.ashtakavarga import calculate_prasthara_table
    prasthara_tables = {}
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        prasthara_tables[p] = calculate_prasthara_table(p, planets, asc)
    
    # 6. Bhava Bala Breakdown
    from astrology.bhava_chalit import calculate_bhava_bala_breakdown, calculate_bhava_midpoints
    # Force Sign-House (Whole Sign) for Bhava Bala verification
    verified_midpoints = calculate_bhava_midpoints(asc) 
    bhava_bala = calculate_bhava_bala_breakdown(verified_midpoints, planets, asc, total_shadbala)
    
    # 7. Shadbala Analysis (Rupas, Ratio, Rank)
    shadbala_analysis = shad_calc.get_shadbala_analysis()
    
    # Export
    from exporters.json_exporter import export_shadbala
    export_shadbala({
        "Breakdown": breakdown,
        "Totals": total_shadbala,
        "Analysis": shadbala_analysis,
        "Shodashvarga": shodashvarga_table,
        "Shodashvarga_Bhav": shodashvarga_bhav,
        "Friendship_Compound": friendship_compound,
        "Friendship_Permanent": friendship_permanent,
        "Friendship_Temporal": friendship_temporal,
        "Prastharashtakavarga": prasthara_tables,
        "Bhava_Bala": bhava_bala
    })
    
    # -------------------------------------------------------------------------
    # 8. Lal Kitab
    # -------------------------------------------------------------------------
    print("[9/10] Calculating Lal Kitab...")
    lk_chart = calculate_lk_chart(planets, int(asc/30))
    lk_blind = check_blind_horoscope(lk_chart)
    lk_dharmi = check_dharmi_teva(lk_chart)
    lk_masnui = detect_artificial_planets(lk_chart)
    
    export_generic_data("Lal_Kitab_Report", {
        "Chart_Houses": lk_chart,
        "Blind_Horoscope": lk_blind,
        "Dharmi_Teva": lk_dharmi,
        "Artificial_Planets": lk_masnui
    })
    
    # -------------------------------------------------------------------------
    # 9. Other (Bhrigu, Jaimini, Sphutas)
    # -------------------------------------------------------------------------
    print("[10/10] Calculating Miscellaneous...")
    # Bhrigu Bindu
    bb_val = calculate_bhrigu_bindu(planets["Moon"], planets["Rahu"])
    bb_info = get_bhrigu_bindu_info(bb_val, asc)
    bb_info["longitude_dms"] = to_dms(bb_val)
    export_generic_data("Bhrigu_Bindu", bb_info)
    
    # Chara Karakas, Arudhas, Special Lagnas, Sphutas
    # Chara Karakas, Arudhas, Special Lagnas, Sphutas
    export_generic_data("Chara_Karakas", chara_karakas(planets))
    export_generic_data("Arudha_Padas", get_formatted_arudhas(asc, planets))
    export_generic_data("Special_Lagnas", get_all_special_lagnas(BIRTH, planets["Sun"], planets["Moon"], asc, pp_lon))
    export_generic_data("Sphutas", get_formatted_sphutas(planets, asc, upagrahas.get("Gulika", 0.0)))
    
    # -------------------------------------------------------------------------
    # 10. Enhanced Horoscope Details (Avkahada, Ghatak, Favourable)
    # -------------------------------------------------------------------------
    print("[11/11] Calculating Horoscope Details...")
    from astrology.avkahada import calculate_avkahada_chakra, get_paya
    from astrology.ghatak import get_ghatak_details
    from astrology.favourable import get_favourable_points
    from astrology.nakshatra import get_nakshatra_info
    from astrology.calendar import get_ayana, get_ritu, get_samvat, get_samvatsara, get_hindu_month
    from astrology.mangal_dosha import check_mangal_dosha
    
    # Need Nakshatra Index/Pada
    moon_lon = planets["Moon"]
    nak_info = get_nakshatra_info(moon_lon) # (Name, Pada, Lord)
    # Convert name to index for Avkahada
    from astrology.constants import NAKSHATRA_NAMES, ZODIAC_SIGNS, SIGN_LORDS
    try:
        nak_idx = NAKSHATRA_NAMES.index(nak_info[0])
    except:
        nak_idx = 0
    nak_pada = nak_info[1]
    
    moon_sign_idx = int(moon_lon / 30)
    lagna_sign_idx = int(asc / 30)
    
    # 1. Avkahada
    avkahada = calculate_avkahada_chakra(moon_lon, moon_sign_idx, nak_idx, nak_pada)
    
    # 2. Paya
    # User screenshot explicitly says "Paya (Nakshatra Based)"
    paya_val = get_paya(nak_idx, method="nakshatra")
    avkahada["Paya"] = paya_val
    
    # 3. Ghatak
    ghatak = get_ghatak_details(moon_sign_idx)
    
    # 4. Favourable Points
    try:
        from tests.scripts.debug.config import NAME
    except ImportError:
        NAME = "User"
        
    b_date = (BIRTH["day"], BIRTH["month"], BIRTH["year"])
    favourable = get_favourable_points(lagna_sign_idx, moon_sign_idx, name_str=NAME, birth_date=b_date)
    
    # 5. Hindu Calendar
    sun_lon = planets["Sun"]
    ayana = get_ayana(sun_lon)
    ritu = get_ritu(sun_lon)
    samvats = get_samvat(BIRTH["year"], BIRTH["month"])
    
    paksha_val = panchanga_data["Tithi"]["paksha"] # "Shukla" or "Krishna"
    months = get_hindu_month(sun_lon, moon_lon, paksha=paksha_val)
    
    from astrology.calendar import get_gujarati_samvat, get_kali_samvat, get_samvatsara_north
    from astrology.pitra_dosha import check_pitra_dosha
    from astrology.kaalsarp import check_kaalsarp
    
    guj_samvat = get_gujarati_samvat(samvats["Vikram_Samvat"], months["Amanta_Index"])
    samvatsara = get_samvatsara(samvats["Vikram_Samvat"]) # South/Std
    samvatsara_north = get_samvatsara_north(samvats["Vikram_Samvat"])
    kali = get_kali_samvat(samvats["Vikram_Samvat"])
    
    hindu_calendar = {
        "Ayana": ayana,
        "Ritu": ritu,
        "Vikram_Samvat": samvats["Vikram_Samvat"],
        "Gujarati_Samvat": guj_samvat,
        "Saka_Samvat": samvats["Saka_Samvat"],
        "Kali_Samvat": kali,
        "Samvatsara": samvatsara,
        "Samvatsara_North": samvatsara_north,
        "Month_Amanta": months["Amanta"],
        "Month_Purnimanta": months["Purnimanta"],
        "Calendar_Type": "Purnimanta / Amavasyant (Calculated)"
    }
    
    # 6. Chart Aux & Dosha Analysis
    mangal = check_mangal_dosha(planets, asc)
    pitra = check_pitra_dosha(planets, asc)
    kaalsarp = check_kaalsarp(planets, asc)
    
    # Dasha Balance from Vimsottari Sequence
    # v_seq[0] is the starting dasha.
    # Format: "Lord Y Y M M D D"
    if v_seq:
        start_dasha = v_seq[0]
        # Calculate balance duration
        # We need the *remaining* duration of the first dasha.
        # v_seq already has exact start/end dates.
        # But we want the text "Sun 1 Y 11 M 6 D".
        # We can approximate from the fraction left.
        # We can extract it from the first entry of v_seq if accessible.
        # For now, let's use the fraction from nakshatra info if available or calc.
        pass # We will rely on Vimsottari module or formatted string in v_seq metadata if added
        
    # Standard Balance Calculation
    from astrology.dasha.vimsottari import get_dasha_balance, get_duration_ymd
    
    try:
        # get_dasha_balance returns dict with 'balance_years' float
        bal_data = get_dasha_balance(moon_lon, birth_dt)
        if bal_data:
            # Convert float years to YMD
            rem_y, rem_m, rem_d = get_duration_ymd(bal_data["balance_years"], 1.0)
            dasha_balance_str = f"{bal_data['lord']} {rem_y} Y {rem_m} M {int(rem_d)} D"
        else:
            dasha_balance_str = "Unknown"
    except Exception as e:
        print(f"DEBUG ERROR in get_dasha_balance: {e}")
        dasha_balance_str = "Error"
    
    chart_aux = {
        "Dasha_Balance": dasha_balance_str,
        "Sun_Sign": ZODIAC_SIGNS[int(sun_lon/30)],
        "Moon_Sign": ZODIAC_SIGNS[moon_sign_idx]
    }
    
    export_generic_data("Horoscope_Details", {
        "Basic_Details": {
            "Ascendant": ZODIAC_SIGNS[lagna_sign_idx],
            "Ascendant_Lord": SIGN_LORDS[lagna_sign_idx],
            "Rasi": ZODIAC_SIGNS[moon_sign_idx],
            "Rasi_Lord": SIGN_LORDS[moon_sign_idx],
            "Nakshatra": nak_info[0],
            "Nakshatra_Lord": nak_info[2],
            "Charan": nak_pada,
            "Julian_Day": f"{jd:.2f}"
        },
        "Hindu_Calendar": hindu_calendar,
        "Chart_Auxiliary": chart_aux,
        "Dosha_Analysis": {
            "Mangal_Dosha": mangal,
            "Pitra_Dosha": pitra,
            "Kaalsarp_Dosha": kaalsarp
        },
        "Panchanga": panchanga_data,
        "Avkahada_Chakra": avkahada,
        "Ghatak_Chakra": ghatak,
        "Favourable_Points": favourable,
        "Birth_Details": {
            "Date": f"{BIRTH['day']:02d}-{BIRTH['month']:02d}-{BIRTH['year']}",
            "Time": f"{BIRTH['hour']:02d}:{BIRTH['minute']:02d}",
            "Place": "Bhuj (Lat: 23.25, Lon: 69.67)", # Hardcoded/Derived from config
            "Latitude": BIRTH["latitude"],
            "Longitude": BIRTH["longitude"],
            "Timezone": BIRTH["timezone"]
        },
        "Configuration": {
            "Ayanamsa": "Lahiri (Chitrapaksha)",
            "Ayanamsa_Degree": f"{ayanamsa_val:.6f}",
            "Calculation_Engine": "Swiss Ephemeris (pyswisseph)"
        }
    })

    print("\n[SUCCESS] All astrological systems computed and exported to 'output/' directory.")

if __name__ == "__main__":
    main()
