from config import BIRTH
from astronomy import jme_compat as jme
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
    jme.set_sid_mode(jme.SIDM_LAHIRI)
    lahiri = jme.get_ayanamsa_ut(jd_ut)
    
    jme.set_sid_mode(jme.SIDM_RAMAN)
    raman = jme.get_ayanamsa_ut(jd_ut)
    
    # Ascendant
    jme.set_sid_mode(jme.SIDM_LAHIRI) # Reset to Lahiri for now
    
    # Ascendant
    lat = BIRTH["latitude"]
    lon = BIRTH["longitude"]
    
    cups, ascmc = jme.houses(jd_ut, lat, lon)
    asc = ascmc[0]
    
    print(f"JD (UTC): {jd_ut}")
    print(f"Lahiri: {to_dms(lahiri)} (Ref: 22° 45' 35\")")
    print(f"Raman:  {to_dms(raman)}")
    print(f"Ascendant (Lahiri): {to_dms(asc)} (Ref: 25° 41' 40\")")
    
    # Check planets
    flags = jme.FLG_SIDEREAL | jme.FLG_SPEED
    sun = jme.calc_ut(jd_ut, jme.SUN, flags)[0]
    print(f"Sun: {to_dms(sun[0])}")

if __name__ == "__main__":
    debug()
