"""
Comprehensive Test Script for Marriage Prediction Engine

This script tests the MarriagePredictionEngine using:
1. Config data from tests/scripts/debug/config.py
2. Existing exported data from output/ directory
3. Full synthesis from vivah_researches/master.md

Run this after running main.py to generate all required output data.
"""

import sys
import os
import json
import datetime

# Add paths
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEBUG_PATH = os.path.join(PROJECT_ROOT, "tests", "scripts", "debug")

sys.path.insert(0, PROJECT_ROOT)
sys.path.insert(0, DEBUG_PATH)

# Now import config
sys.path.insert(0, os.path.dirname(__file__))
from config import BIRTH, NAME, AYANAMSA_DEG, AYANAMSA
from astronomy.ephemeris import get_planets, get_ascendant, to_jd_utc, get_julian_day
from astronomy.sun_times import get_birth_datetime, get_sunrise_sunset
from astronomy.retro_combust import compute_retrograde_and_combust

from astrology.relationship import MarriagePredictionEngine


def load_json_file(filepath):
    """Load JSON file if exists."""
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def main():
    print("=" * 80)
    print("    MARRIAGE PREDICTION ENGINE - COMPREHENSIVE TEST")
    print("=" * 80)
    print(f"\nNative: {NAME}")
    print(f"Birth Data: {BIRTH}")
    print(f"Ayanamsa: {AYANAMSA} ({AYANAMSA_DEG:.6f}°)")
    print("\n" + "=" * 80)
    
    # 1. Core Calculations
    print("\n[1/8] Core Ephemeris Calculations...")
    planets = get_planets(BIRTH)
    asc = get_ascendant(BIRTH)
    jd = get_julian_day(BIRTH)
    birth_dt = get_birth_datetime(BIRTH)
    
    print(f"  Ascendant: {asc:.4f}°")
    print(f"  Planets:")
    for p, lon in planets.items():
        print(f"    {p}: {lon:.4f}°")
    
    # 2. Planetary States
    print("\n[2/8] Planetary States (Retrograde/Combustion)...")
    planetary_states = compute_retrograde_and_combust(jd, use_nodes="mean")
    retro_list = [p for p, d in planetary_states.items() if d.get("is_retrograde")]
    combust_list = [p for p, d in planetary_states.items() if d.get("is_combust")]
    print(f"  Retrograde: {retro_list}")
    print(f"  Combust: {combust_list}")
    
    # 3. Day/Night Birth
    print("\n[3/8] Day/Night Birth Calculation...")
    sunrise, sunset = get_sunrise_sunset(BIRTH)
    is_day_birth = sunrise <= birth_dt <= sunset
    print(f"  Sunrise: {sunrise}")
    print(f"  Sunset: {sunset}")
    print(f"  Birth Time: {birth_dt}")
    print(f"  Is Day Birth: {is_day_birth}")
    
    # 4. Load Existing Output Data
    print("\n[4/8] Loading Existing Output Data...")
    
    # Load Dasha data
    vimsottari_data = load_json_file("output/Dashas/Vimsottari_Dasha_Timeline.json")
    chara_dasha_data = load_json_file("output/Dashas/Jaimini_Chara_Dasha.json")
    
    # Load Jaimini data
    jaimini_data = load_json_file("output/Jaimini/Jaimini_Argala.json")
    
    # Load Tajika data
    tajika_data = load_json_file("output/Tajika_Varshphal/Tajika_Sahams.json")
    
    # Load KP data
    kp_data = load_json_file("output/KP/KP_System.json")
    
    # Load D9 data (from Divisional_Charts)
    d9_data = load_json_file("output/Divisional_Charts/D9.json")
    
    print(f"  Vimsottari Dasha: {'Loaded' if vimsottari_data else 'Not found'}")
    print(f"  Chara Dasha: {'Loaded' if chara_dasha_data else 'Not found'}")
    print(f"  Tajika Sahams: {'Loaded' if tajika_data else 'Not found'}")
    print(f"  KP System: {'Loaded' if kp_data else 'Not found'}")
    print(f"  D9 Chart: {'Loaded' if d9_data else 'Not found'}")
    
    # 5. Extract Required Data
    print("\n[5/8] Extracting Required Data for Marriage Engine...")
    
    # Moon longitude
    moon_lon = planets.get("Moon", 0.0)
    
    # Chara Karakas (from Jaimini data or calculate)
    chara_karakas = {}
    if jaimini_data and "Chara_Karakas" in jaimini_data:
        chara_karakas = jaimini_data["Chara_Karakas"]
    else:
        # Calculate simple chara karakas
        planet_degrees = {}
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if p in planets:
                planet_degrees[p] = planets[p] % 30
        
        sorted_planets = sorted(planet_degrees.items(), key=lambda x: x[1])
        if sorted_planets:
            chara_karakas = {
                "AK": sorted_planets[0][0],  # Atmakaraka
                "AmK": sorted_planets[1][0] if len(sorted_planets) > 1 else None,
                "BK": sorted_planets[2][0] if len(sorted_planets) > 2 else None,
                "MK": sorted_planets[3][0] if len(sorted_planets) > 3 else None,
                "PiK": sorted_planets[4][0] if len(sorted_planets) > 4 else None,
                "GK": sorted_planets[5][0] if len(sorted_planets) > 5 else None,
                "DK": sorted_planets[6][0] if len(sorted_planets) > 6 else None,  # Darakaraka
            }
    
    print(f"  Chara Karakas: {chara_karakas}")
    
    # Arudha Lagnas (calculate UL)
    arudha_lagnas = {}
    # UL = 12th from Lagna Arudha (A1)
    # A1 = 12th from 1st lord's position
    asc_sign = int(asc / 30)
    asc_lord_sign = asc_sign  # Simplified
    ul_sign = (asc_lord_sign + 11) % 12
    arudha_lagnas[12] = ul_sign * 30  # UL longitude
    
    # D9 Planets
    d9_planets = {}
    d9_asc_lon = 0.0
    if d9_data and "houses" in d9_data:
        for house in d9_data["houses"]:
            for planet_pos in house.get("planetary_positions", []):
                planet_name = planet_pos.get("planet")
                if planet_name and planet_name != "Asc":
                    # Parse longitude from DMS
                    lon_str = planet_pos.get("longitude", "0° 0' 0\"")
                    # Simple parsing
                    d9_planets[planet_name] = 0.0  # Placeholder
            
            if house.get("house") == 1:
                # Parse ascendant
                for planet_pos in house.get("planetary_positions", []):
                    if planet_pos.get("planet") == "Asc":
                        d9_asc_lon = 0.0  # Placeholder
    
    # Tajika Sahams
    tajika_sahams = {}
    if tajika_data:
        tajika_sahams = tajika_data
    
    # KP System
    kp_system = {}
    if kp_data:
        kp_system = kp_data
    
    # 6. Initialize Marriage Engine
    print("\n[6/8] Initializing Marriage Prediction Engine...")
    engine = MarriagePredictionEngine(
        d1_planets=planets,
        asc_lon=asc,
        moon_lon=moon_lon,
        gender="Male",  # Based on NAME
        vimsottari_dasha=vimsottari_data,
        chara_karakas=chara_karakas,
        arudha_lagnas=arudha_lagnas,
        d9_planets=d9_planets,
        d9_asc_lon=d9_asc_lon,
        birth_datetime=birth_dt,
        is_day_birth=is_day_birth,
        planetary_states=planetary_states,
        tajika_sahams=tajika_sahams,
        kp_system=kp_system,
        chara_dasha=chara_dasha_data,
    )
    print("  MarriagePredictionEngine initialized successfully!")
    
    # 7. Run Full Synthesis
    print("\n[7/8] Running Full Marriage Synthesis...")
    print("  This may take a moment...")
    
    synthesis = engine.generate_full_relationship_synthesis()
    
    # 8. Display Results
    print("\n[8/8] Marriage Prediction Results")
    print("=" * 80)
    
    # Part 1: Spouse Traits
    print("\n" + "=" * 80)
    print("PART 1: SPOUSE TRAITS & CHARACTERISTICS")
    print("=" * 80)
    
    spouse_traits = synthesis["Part_1_Spouse_Traits"]
    
    if "Seventh_Lord_Nakshatra" in spouse_traits:
        sl_nak = spouse_traits["Seventh_Lord_Nakshatra"]
        print(f"\n1. 7th Lord Nakshatra:")
        print(f"   Lord: {sl_nak.get('Lord')}")
        print(f"   Nakshatra: {sl_nak.get('Nakshatra')}")
        print(f"   Spouse Nature: {sl_nak.get('Spouse_Nature')}")
    
    if "Seventh_Lord_House_Placement" in spouse_traits:
        sl_house = spouse_traits["Seventh_Lord_House_Placement"]
        print(f"\n2. 7th Lord House Placement:")
        print(f"   House: {sl_house.get('House')}")
        print(f"   Sign: {sl_house.get('Sign')}")
        print(f"   Dignity: {sl_house.get('Dignity')}")
        print(f"   Interpretation: {sl_house.get('Interpretation')}")
    
    if "Seventh_House_Sign" in spouse_traits:
        sh_sign = spouse_traits["Seventh_House_Sign"]
        print(f"\n3. 7th House Sign:")
        print(f"   Sign: {sh_sign.get('Sign')}")
        print(f"   Modality: {sh_sign.get('Modality')}")
        print(f"   Element: {sh_sign.get('Element')}")
        print(f"   Characteristics: {sh_sign.get('Characteristics')}")
    
    if "Seventh_House_Occupants" in spouse_traits:
        sh_occ = spouse_traits["Seventh_House_Occupants"]
        print(f"\n4. Planets in 7th House:")
        print(f"   Planets: {sh_occ.get('Planets')}")
        for detail in sh_occ.get('Details', []):
            if 'Planet' in detail:
                print(f"   - {detail['Planet']}: {detail.get('Trait')}")
    
    if "Jaimini_Darakaraka" in spouse_traits:
        dk = spouse_traits["Jaimini_Darakaraka"]
        print(f"\n5. Jaimini Darakaraka:")
        print(f"   Planet: {dk.get('Planet')}")
        print(f"   Significance: {dk.get('Significance')}")
    
    # Part 2: Past Life Karma
    print("\n" + "=" * 80)
    print("PART 2: PAST LIFE KARMA & PREVIOUS RELATIONSHIPS")
    print("=" * 80)
    
    past_karma = synthesis["Part_2_Past_Life_Karma"]
    
    if "Bhrigu_Nandi_Nadi" in past_karma:
        bnn = past_karma["Bhrigu_Nandi_Nadi"]
        print(f"\n1. Bhrigu Nandi Nadi Analysis:")
        print(f"   Venus Position: {bnn['Venus_Position']}")
        print(f"   Planets Behind Venus (Past Karma): {bnn.get('Planets_Behind_Venus_Past_Karma')}")
        print(f"   Planets Ahead Venus (Future): {bnn.get('Planets_Ahead_Venus_Future_Manifestation')}")
        print(f"   Interpretations:")
        for interp in bnn.get('Interpretations', []):
            print(f"     - {interp}")
    
    if "Hidden_Trauma_8H" in past_karma:
        h8 = past_karma["Hidden_Trauma_8H"]
        print(f"\n2. 8th House Hidden Trauma:")
        print(f"   Planets: {h8.get('Planets')}")
        print(f"   Interpretation: {h8.get('Interpretation')}")
    
    if "Rahu_Ketu_Axis" in past_karma:
        rk = past_karma["Rahu_Ketu_Axis"]
        print(f"\n3. Rahu/Ketu Axis:")
        print(f"   Rahu in 7H: {rk.get('Rahu_in_7H')}")
        print(f"   Ketu in 7H: {rk.get('Ketu_in_7H')}")
        print(f"   Interpretation: {rk.get('Interpretation')}")
    
    # Part 3: Marriage Timing
    print("\n" + "=" * 80)
    print("PART 3: MARRIAGE TIMING & TYPE")
    print("=" * 80)
    
    timing = synthesis["Part_3_Marriage_Timing_and_Type"]
    
    if "Vimshottari_Activation_Lords" in timing:
        print(f"\n1. Vimshottari Activation Lords:")
        print(f"   Lords: {timing['Vimshottari_Activation_Lords']}")
    
    if "Tajika_Vivah_Saham" in timing:
        vs = timing["Tajika_Vivah_Saham"]
        print(f"\n2. Tajika Vivah Saham:")
        print(f"   Longitude: {vs.get('Longitude')}°")
        print(f"   Sign: {vs.get('Sign')}")
        print(f"   Interpretation: {vs.get('Interpretation')}")
    
    if "Marriage_Type_Tendency" in timing:
        print(f"\n3. Marriage Type Tendency:")
        for ind in timing["Marriage_Type_Tendency"]:
            print(f"   - {ind.get('Indicator')}: {ind.get('Type')} ({ind.get('Strength')})")
    
    # Part 4: Multiple Marriages
    print("\n" + "=" * 80)
    print("PART 4: MULTIPLE MARRIAGES & OBSTACLES")
    print("=" * 80)
    
    multi = synthesis["Part_4_Multiple_Marriages_and_Obstacles"]
    print(f"\nTotal Indicators: {multi.get('Total_Indicators', 0)}")
    for ind in multi.get('Plurality_and_Obstacle_Indicators', []):
        if 'Indicator' in ind:
            print(f"  - {ind['Indicator']}: {ind.get('Effect')}")
    
    # Part 5: Extra-Marital Affairs
    print("\n" + "=" * 80)
    print("PART 5: EXTRA-MARITAL AFFAIRS & ILLICIT RELATIONS")
    print("=" * 80)
    
    affairs = synthesis["Part_5_Extra_Marital_Affairs"]
    if isinstance(affairs, dict) and "Note" not in affairs:
        for key, value in affairs.items():
            if isinstance(value, dict) and "Indicator" in value:
                print(f"\n{key}:")
                print(f"  Indicator: {value.get('Indicator')}")
                print(f"  Effect: {value.get('Effect')}")
    else:
        print(f"\n{affairs.get('Note', 'No indicators found.')}")
    
    # Part 6: Marriage Obstacles
    print("\n" + "=" * 80)
    print("PART 6: MARRIAGE OBSTACLES (DELAYS, DENIALS, DIVORCE, WIDOWHOOD)")
    print("=" * 80)
    
    obstacles = synthesis["Part_6_Marriage_Obstacles"]
    if isinstance(obstacles, dict) and "Note" not in obstacles:
        for key, value in obstacles.items():
            if isinstance(value, dict) and "Indicators" in value:
                print(f"\n{key}:")
                for ind in value.get('Indicators', []):
                    print(f"  - {ind}")
    else:
        print(f"\n{obstacles.get('Note', 'No obstacles found.')}")
    
    # Part 7: Current Transits
    print("\n" + "=" * 80)
    print("PART 7: CURRENT TRANSITS (JUPITER/SATURN TO D1, MOON, D9)")
    print("=" * 80)
    
    transits = synthesis["Part_7_Current_Transits"]
    
    if "D1_Lagna" in transits:
        print(f"\n1. D1 Lagna Chart Transits:")
        d1 = transits["D1_Lagna"]
        if "Jupiter_Transit" in d1:
            print(f"   Jupiter in {d1['Jupiter_Transit'].get('Current_Sign')}")
            for eff in d1['Jupiter_Transit'].get('Effects', []):
                if isinstance(eff, dict):
                    print(f"     - {eff.get('Effect')}: {eff.get('Result')}")
        if "Saturn_Transit" in d1:
            print(f"   Saturn in {d1['Saturn_Transit'].get('Current_Sign')}")
            for eff in d1['Saturn_Transit'].get('Effects', []):
                if isinstance(eff, dict):
                    print(f"     - {eff.get('Effect')}: {eff.get('Result')}")
    
    if "Moon_Chart" in transits:
        print(f"\n2. Moon Chart Transits:")
        moon = transits["Moon_Chart"]
        if "Jupiter_Transit" in moon:
            print(f"   Jupiter in {moon['Jupiter_Transit'].get('Current_Sign')}")
        if "Saturn_Transit" in moon:
            print(f"   Saturn in {moon['Saturn_Transit'].get('Current_Sign')}")
    
    if "D9_Navamsa" in transits:
        print(f"\n3. D9 Navamsa Chart Transits:")
        d9 = transits["D9_Navamsa"]
        if "Jupiter_Transit" in d9:
            print(f"   Jupiter in {d9['Jupiter_Transit'].get('Current_Sign')}")
        if "Saturn_Transit" in d9:
            print(f"   Saturn in {d9['Saturn_Transit'].get('Current_Sign')}")
    
    if "Bhavat_Bhavam" in transits:
        print(f"\n4. Bhavat-Bhavam Analysis:")
        bb = transits["Bhavat_Bhavam"]
        for key, value in bb.items():
            if isinstance(value, dict) and "Significance" in value:
                print(f"   {key}: {value.get('Significance')}")
    
    if "Timing_Windows" in transits:
        print(f"\n5. Transit Timing Windows:")
        tw = transits["Timing_Windows"]
        if "Key_Periods" in tw:
            for period in tw["Key_Periods"]:
                print(f"   - {period.get('Period')}: {period.get('Event')}")
    
    # Part 8: Remedial Measures
    print("\n" + "=" * 80)
    print("PART 8: REMEDIAL MEASURES")
    print("=" * 80)
    
    remedies = synthesis["Part_8_Remedial_Measures"]
    
    if "Identified_Afflictions" in remedies:
        print(f"\n1. Identified Afflictions:")
        for aff in remedies["Identified_Afflictions"]:
            print(f"   - {aff}")
    
    if "Gemstone_Recommendations" in remedies:
        print(f"\n2. Gemstone Recommendations:")
        for gem in remedies["Gemstone_Recommendations"]:
            if "Planet" in gem:
                print(f"   - {gem['Planet']}: {gem.get('Gemstone')} ({gem.get('Wearing_Day')})")
            else:
                print(f"   - {gem.get('Note')}")
    
    if "Mantra_Recommendations" in remedies:
        print(f"\n3. Mantra Recommendations:")
        for mantra in remedies["Mantra_Recommendations"]:
            if "Planet" in mantra:
                print(f"   - {mantra['Planet']}: {mantra.get('Mantra')}")
                print(f"     Count: {mantra.get('Count')}, Duration: {mantra.get('Duration')}")
    
    if "Lal_Kitab_Remedies" in remedies:
        print(f"\n4. Lal Kitab Remedies:")
        for lk in remedies["Lal_Kitab_Remedies"]:
            print(f"   - {lk.get('Condition')}: {lk.get('Remedy')}")
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"\nMethodology: {synthesis['Methodological_Note']}")
    print("\n" + "=" * 80)
    print("TEST COMPLETED SUCCESSFULLY")
    print("=" * 80)
    
    # Export results
    output_path = "output/Relationship/Marriage_Prediction_Full.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(synthesis, f, indent=2, default=str)
    
    print(f"\nFull results exported to: {output_path}")
    
    return synthesis


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
