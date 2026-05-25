from config import BIRTH
from astronomy import jme_compat as swe
from astronomy.time_utils import to_jd_utc
from astronomy.ephemeris import to_dms

def debug():
    # 1. Julian Day
    # Config: 23:37:00
    # Ref: 23:37:08
    # Update config first? Assuming main script uses config.
    # We will simulate 23:37:08 roughly by adding seconds
    
    # Note: User's config says 0 seconds. Reference says 08. 
    # Let's adjust manually here for verification.
    jd_ut, _ = to_jd_utc(BIRTH) # This uses 23:37:00
    
    # Ayanamsa Check
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    lahiri = swe.get_ayanamsa_ut(jd_ut)
    
    swe.set_sid_mode(swe.SIDM_RAMAN)
    raman = swe.get_ayanamsa_ut(jd_ut)
    
    # Ascendant
    swe.set_sid_mode(swe.SIDM_LAHIRI) # Reset to Lahiri for now
    
    # Ascendant
    lat = BIRTH["latitude"]
    lon = BIRTH["longitude"]
    
    cups, ascmc = swe.houses(jd_ut, lat, lon)
    asc = ascmc[0]
    
    print(f"JD (UTC): {jd_ut}")
    print(f"Lahiri: {to_dms(lahiri)} (Ref: 22° 45' 35\")")
    print(f"Raman:  {to_dms(raman)}")
    print(f"Ascendant (Lahiri): {to_dms(asc)} (Ref: 25° 41' 40\")")
    
    # Check planets
    flags = swe.FLG_SIDEREAL | swe.FLG_SPEED
    sun = swe.calc_ut(jd_ut, swe.SUN, flags)[0]
    print(f"Sun: {to_dms(sun[0])}")

if __name__ == "__main__":
    debug()
