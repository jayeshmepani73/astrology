import sys
import os
sys.path.append(os.getcwd())

from astrology.shadbala import ShadbalaCalculator
from astrology.constants import SHADBALA_GRAHAS
from astronomy import jme_compat as jme

def run_check():
    # Sample Test Case: 2024-01-01 12:00 UTC, Delh
    # Using generic positions for testing logic
    
    # Mock data
    planets = {
        "Sun": 256.0, # Sag
        "Moon": 130.0, # Leo
        "Mars": 260.0, # Sag
        "Mercury": 245.0, # Sco
        "Jupiter": 15.0, # Ari
        "Venus": 230.0, # Sco
        "Saturn": 310.0, # Aqu
    }
    asc = 0.0 # Ari Rising
    jd = 2460311.0 # Approx Jan 1 2024
    birth = {"timezone": 5.5, "lon": 77.2, "lat": 28.6}
    
    print("--- Running Shadbala Check ---")
    calc = ShadbalaCalculator(planets, asc, jd, birth)
    totals, breakdown = calc.calculate_all()
    
    for p in SHADBALA_GRAHAS:
        print(f"\nPLANET: {p}")
        print(f"  Total: {totals[p]}")
        
        st = breakdown['Sthana_Bala']
        print(f"  Sthana: {st['total'][p]} (Uch:{st['uchcha'][p]}, Sap:{st['saptavargaja'][p]}, Oja:{st['ojayugma'][p]}, Ken:{st['kendradi'][p]}, Drek:{st['drekkana'][p]})")
        
        dg = breakdown['Dig_Bala'][p]
        print(f"  Dig: {dg}")
        
        # Kala breakdown
        k = breakdown['Kala_Bala']
        lor_sum = k['abda'][p] + k['masa'][p] + k['vara'][p] + k['hora'][p]
        print(f"  Kala: {k['total'][p]} (Nat:{k['nathonnata'][p]}, Pak:{k['paksha'][p]}, Tri:{k['tribhaga'][p]}, Lor:{lor_sum}, Aya:{k['ayana'][p]}, Yud:{k['yuddha_adj'][p]})")
        
        ch = breakdown['Cheshta_Bala'][p]
        print(f"  Cheshta: {ch}")
        
        na = breakdown['Naisargika_Bala'][p]
        print(f"  Naisargika: {na}")
        
        dr = breakdown['Drik_Bala'][p]
        print(f"  Drik: {dr}")

if __name__ == "__main__":
    run_check()
