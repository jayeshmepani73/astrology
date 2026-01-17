import sys
import os
sys.path.append(os.getcwd())

from astrology.knowledge.planets import PLANETS
from astrology.knowledge.signs import ZODIAC_SIGNS
from astrology.knowledge.houses import HOUSES

def verify_completeness():
    print("=== OMNIBUS COVERAGE VERIFICATION 2.0 ===")
    
    # 1. PLANETS.PY Checking
    print("\n--- Checking PLANETS.PY ---")
    all_ok = True
    for name, data in PLANETS.items():
        if name == "Upagrahas": continue
        
        # Check Signs Coverage (Should be 12)
        fav_s = len(data.get("favorable_placement", {}).get("signs", []))
        neu_s = len(data.get("neutral_placement", {}).get("signs", []))
        unf_s = len(data.get("unfavorable_placement", {}).get("signs", []))
        total_s = fav_s + neu_s + unf_s
        
        if total_s != 12:
            print(f"FAIL: {name} has {total_s} signs covered (Expected 12).")
            all_ok = False
        else:
            # print(f"PASS: {name} Signs OK (12).")
            pass
            
        # Check Houses Coverage (Should be 12)
        fav_h = len(data.get("favorable_placement", {}).get("houses", []))
        neu_h = len(data.get("neutral_placement", {}).get("houses", []))
        unf_h = len(data.get("unfavorable_placement", {}).get("houses", []))
        total_h = fav_h + neu_h + unf_h
        
        if total_h != 12:
            print(f"FAIL: {name} has {total_h} houses covered (Expected 12).")
            all_ok = False
        else: 
             pass 
    if all_ok: print("PASS: All Planets cover 12 Signs and 12 Houses.")
    
    # 2. SIGNS.PY Checking
    print("\n--- Checking SIGNS.PY ---")
    all_ok = True
    for i in range(12):
        sign = ZODIAC_SIGNS[i]
        nuances = sign.get("planetary_nuances", {})
        fav = len(nuances.get("favorable", []))
        neu = len(nuances.get("neutral", []))
        unf = len(nuances.get("unfavorable", []))
        total = fav + neu + unf
        
        if total != 9:
             print(f"FAIL: Sign {i} has {total} planets (Expected 9).")
             all_ok = False
    if all_ok: print("PASS: All 12 Signs cover 9 Planets.")

    # 3. HOUSES.PY Checking
    print("\n--- Checking HOUSES.PY ---")
    all_ok = True
    for i in range(1, 13):
        house = HOUSES[i]
        fav = len(house.get("favorable_planets", []))
        neu = len(house.get("neutral_planets", []))
        unf = len(house.get("unfavorable_planets", []))
        total = fav + neu + unf
        
        if total != 9:
            print(f"FAIL: House {i} has {total} planets (Expected 9).")
            all_ok = False
    if all_ok: print("PASS: All 12 Houses cover 9 Planets.")
    
    print("\n=== VERIFICATION FINISHED ===")

if __name__ == "__main__":
    verify_completeness()
