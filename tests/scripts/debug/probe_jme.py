from astronomy import jme_compat as jme

def probe():
    jme.set_ephe_path('') # Force Moshier if files bad
    jme.set_sid_mode(0, 0, 0) # Tropical
    
    print("--- Spot Check Sept 16 2002 ---")
    jd = jme.julday(2002, 9, 16, 18.11) # 18:07 approx
    sun = jme.calc_ut(jd, jme.SUN, jme.FLG_JME)[0][0] # Tropical
    print(f"JD {jd:.4f} -> Tropical Sun: {sun:.4f}")
    
    # Check Sidereal Lahiri
    jme.set_sid_mode(jme.SIDM_LAHIRI)
    sun_sid = jme.calc_ut(jd, jme.SUN, jme.FLG_JME | jme.FLG_SIDEREAL)[0][0]
    print(f"Sidereal Sun (Lahiri): {sun_sid:.4f}")

if __name__ == "__main__":
    probe()
