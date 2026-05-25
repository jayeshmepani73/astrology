from astronomy import jme_compat as swe
from astronomy.time_utils import to_jd_utc
from config import BIRTH

def debug():
    jd, _ = to_jd_utc(BIRTH) # Uses updated config time 23:37:00
    print(f"JD: {jd}")
    
    # 1. Standard Lahiri
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    lahiri = swe.get_ayanamsa_ut(jd)
    print(f"Standard Lahiri: {lahiri} ({int(lahiri)}° {int((lahiri%1)*60)}' {round(((lahiri*60)%1)*60, 2)}\")")
    
    # 2. True Chitrapaksha (Spica @ 180)
    swe.set_sid_mode(swe.SIDM_TRUE_CITRA)
    citra = swe.get_ayanamsa_ut(jd)
    print(f"True Citra: {citra} ({int(citra)}° {int((citra%1)*60)}' {round(((citra*60)%1)*60, 2)}\")")
    
    # 3. User Reference
    ref = 23 + 52/60 + 44.98/3600
    print(f"User Reference: {ref} (23° 52' 44.98\")")

if __name__ == "__main__":
    debug()
