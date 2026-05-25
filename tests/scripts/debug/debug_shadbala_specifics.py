from astronomy import jme_compat as swe
from astrology.shadbala import ShadbalaCalculator
from astronomy.ephemeris import get_planets, get_ascendant
from astronomy.time_utils import to_jd_utc
from tests.scripts.debug.config import BIRTH

def debug_specifics():
    # 1. Setup Context
    swe.set_ephe_path('/usr/share/libswe/ephe') # Standard path
    jd, _ = to_jd_utc(BIRTH)
    lat = BIRTH['latitude']
    lon = BIRTH['longitude']
    
    planets = get_planets(BIRTH)
    asc = get_ascendant(BIRTH)
    
    calc = ShadbalaCalculator(planets, asc, jd, BIRTH)
    
    print("\n--- Debugging Abda Bala (Year Lord) ---")
    
    # Check Ingress for 0 Aries (Mesha)
    # Search backwards from birth (Sept 2002) -> April 2002.
    target_lon = 0.0 # Aries 0
    
    # Call internal helper manually
    try:
        ingress_jd = calc.get_sun_ingress(target_lon, jd)
        import datetime
        # Convert to UTC string
        y, m, d, h_decimal = swe.revjul(ingress_jd, swe.GREG_CAL)
        h = int(h_decimal)
        mi = int((h_decimal - h) * 60)
        s = int(((h_decimal - h) * 60 - mi) * 60)
        print(f"Sun Ingress Aires JD: {ingress_jd:.5f}")
        print(f"Date: {y}-{m}-{d} {h}:{mi}:{s}")
        
        # Weekday
        wd_idx = int((ingress_jd + 1.5) % 7)
        day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        print(f"Weekday Index: {wd_idx} ({day_lords[wd_idx]})")
        
    except Exception as e:
        print(f"Ingress Error: {e}")
        import traceback
        traceback.print_exc()

    print("\n--- Debugging Drekkana Bala ---")
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        # Call calculate_sthana_bala and extract Drekkana
        sthana = calc.calculate_sthana_bala(p)
        # sthana returns (total, breakdown_dict) or just total?
        # Check Shadbala.py signature.
        # Based on previous output: sthana_total, sthana_break = self.calculate_sthana_bala(p)
        # Wait, verify_shadbala calls calculate_all which sets self.strength_breakdown
        # Let's call calculate_sthana_bala directly.
        total, breakdown = calc.calculate_sthana_bala(p)
        val = breakdown.get("Drekkana", 0.0)
        
        deg = planets[p] % 30
        sign = int(planets[p] / 30) + 1
        print(f"{p:<7} Sign:{sign} Deg:{deg:.2f} -> Drek Bala: {val}")

if __name__ == "__main__":
    debug_specifics()
