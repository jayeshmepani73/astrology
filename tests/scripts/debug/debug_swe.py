from astronomy import jme_compat as swe
import datetime
import pytz

def debug():
    # Hardcoded check for Sep 16 2002, 18:07 UTC
    year, month, day = 2002, 9, 16
    hour = 18 + 7/60.0
    
    jd = swe.julday(year, month, day, hour)
    print(f"Manual JD: {jd}")
    
    # Tropical Sun
    # Default is Tropical if FLG_SIDEREAL not set
    # But we explicitly unset any previous mode just in case (though file is fresh run)
    swe.set_sid_mode(0, 0, 0) # Turn off sidereal mode
    flags = swe.FLG_SWIEPH | swe.FLG_SPEED
    sun_trop = swe.calc_ut(jd, swe.SUN, flags)[0][0]
    print(f"Tropical Sun (Expected ~173): {sun_trop}")
    
    # Lahiri Sun
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    flags_sid = swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
    sun_lahiri = swe.calc_ut(jd, swe.SUN, flags_sid)[0][0]
    print(f"Lahiri Sun (Expected ~150): {sun_lahiri}")
    
    # Custom Ayanamsa
    # Ref says 23-52-44 = 23.879
    # Custom Ayanamsa Fix Test
    # set_sid_mode(SIDM_USER, t0=current_jd, ayan_t0=desired_value)
    # This forces ayanamsa to be exact value at this time.
    custom_val = 23.879161
    swe.set_sid_mode(swe.SIDM_USER, jd, custom_val)
    sun_custom = swe.calc_ut(jd, swe.SUN, flags_sid)[0][0]
    print(f"Custom Fixed (mode(USER, jd, val)): {sun_custom:.4f} (Expected ~149.8)")
    
    # Reproduce Bug
    swe.set_sid_mode(swe.SIDM_USER, custom_val, 0)
    sun_bug = swe.calc_ut(jd, swe.SUN, flags_sid)[0][0]
    print(f"Bug Repro (mode(USER, val, 0)): {sun_bug:.4f} (Expected ~81)")
    
    # Config Check
    try:
        from config import BIRTH, AYANAMSA_DEG
        from astronomy.time_utils import to_jd_utc
        jd_conf, _ = to_jd_utc(BIRTH)
        print(f"Config JD: {jd_conf}")
        print(f"Config Year: {BIRTH['year']}, Month: {BIRTH['month']}")
        
        # Check what our ephemeris module does
        from astronomy import ephemeris
        planets = ephemeris.get_planets(BIRTH)
        print(f"Ephemeris Module Sun: {planets['Sun']}")
    except Exception as e:
        print(f"Config Error: {e}")

if __name__ == "__main__":
    debug()
