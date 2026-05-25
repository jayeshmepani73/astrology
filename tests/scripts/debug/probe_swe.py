from astronomy import jme_compat as swe

def probe():
    swe.set_ephe_path('') # Force Moshier if files bad
    swe.set_sid_mode(0, 0, 0) # Tropical
    
    print("--- Spot Check Sept 16 2002 ---")
    jd = swe.julday(2002, 9, 16, 18.11) # 18:07 approx
    sun = swe.calc_ut(jd, swe.SUN, swe.FLG_SWIEPH)[0][0] # Tropical
    print(f"JD {jd:.4f} -> Tropical Sun: {sun:.4f}")
    
    # Check Sidereal Lahiri
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    sun_sid = swe.calc_ut(jd, swe.SUN, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)[0][0]
    print(f"Sidereal Sun (Lahiri): {sun_sid:.4f}")

if __name__ == "__main__":
    probe()
