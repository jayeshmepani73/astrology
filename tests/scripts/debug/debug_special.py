import datetime
from config import BIRTH, AYANAMSA
from astronomy.ephemeris import get_ascendant, normalize
from astronomy.sun_times import get_sunrise_sunset, get_birth_datetime, get_interval_and_start
from astrology.upagraha import time_based_upagrahas, GULIKA_DAY_PART_IDX, GULIKA_NIGHT_PART_IDX
from astrology.special_lagnas import pranapada_lagna, get_ishta_ghati
from astronomy import jme_compat as jme

def to_dms(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    s = round((deg - d - m/60) * 3600, 2)
    return f"{d}° {m}' {s}\""

def debug():
    print(f"--- Debug Special Bodies (Ayanamsa: {AYANAMSA}) ---")
    jme.set_sid_mode(jme.SIDM_LAHIRI)
    
    birth_dt = get_birth_datetime(BIRTH)
    print(f"Birth Time: {birth_dt}")
    
    # Sun Times
    sunrise, sunset = get_sunrise_sunset(BIRTH)
    print(f"Sunrise: {sunrise.time()}")
    print(f"Sunset: {sunset.time()}")
    
    # Interval
    interval, start, is_day = get_interval_and_start(BIRTH)
    print(f"Is Day: {is_day}")
    print(f"Start (Sun/Rise/Set): {start.time()}")
    print(f"Duration (Interval): {interval} sec ({interval/3600:.2f} hrs)")
    
    # Weekday
    wd_py = birth_dt.weekday()
    wd_vedic = (wd_py + 1) % 7
    print(f"Weekday: {wd_vedic} (0=Sun, 1=Mon...)")
    
    # Gulika/Mandi Calcs
    print("\n--- Gulika/Mandi ---")
    upas = time_based_upagrahas(BIRTH)
    for k, v in upas.items():
        print(f"{k}: {to_dms(v)} ({v:.4f})")
        
    # Pranapada
    print("\n--- Pranapada ---")
    ishta = get_ishta_ghati(BIRTH)
    print(f"Ishta Ghati: {ishta:.4f}")
    
    asc = get_ascendant(BIRTH)
    print(f"Ascendant: {to_dms(asc)}")
    
    pp = pranapada_lagna(BIRTH, asc)
    print(f"Pranapada Calculated: {to_dms(pp)} ({pp:.4f})")
    
    # Reference comparison
    # Gulika Ref: 29 Pi 10 (359.16)
    # Mandi Ref: 13 Ar 07 (13.12)
    # Pranapada Ref: 6 Ge 30 (66.50)

if __name__ == "__main__":
    debug()
