from astronomy import jme_compat as jme
from config import BIRTH, AYANAMSA_DEG
from astronomy.ephemeris import get_ascendant, normalize, get_planets
from astronomy.sun_times import get_sunrise_sunset, get_birth_datetime, get_interval_and_start
from astrology.special_lagnas import get_ishta_ghati
import datetime

def to_dms(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    s = round((deg - d - m/60) * 3600, 2)
    return f"{d:02d}° {m:02d}' {s:05.2f}\""

def debug():
    print("--- Pranapada Formula Sandbox ---")
    
    # 1. Setup exact context
    jd_birth = jme.julday(2002, 9, 16, 23 + 37/60.0) # Local? No, needs UTC conversion usually but let's trust existing utils
    # Actually, we need to be strict.
    birth_dt = get_birth_datetime(BIRTH) # TZ Aware
    print(f"Birth Time: {birth_dt}")
    
    # Ishta Ghati
    # 1 Ghati = 24 min.
    sunrise, _ = get_sunrise_sunset(BIRTH)
    print(f"Sunrise: {sunrise}")
    
    delta = (birth_dt - sunrise).total_seconds()
    ishta_ghati = delta / 1440.0 # 24 * 60
    ishta_vig = delta / 24.0 # 1 Vig = 24 sec
    
    print(f"Ishta Ghati: {ishta_ghati:.4f}")
    print(f"Ishta Vighati: {ishta_vig:.4f}")
    
    # Ascendant & Sun
    asc = get_ascendant(BIRTH)
    planets = get_planets(BIRTH)
    sun = planets["Sun"]
    
    print(f"Ascendant: {to_dms(asc)} ({asc:.4f})")
    print(f"Sun: {to_dms(sun)} ({sun:.4f})")
    print(f"Reference Pranapada: 6 Ge 30 (66.50°)\n")
    
    # --- FORMULA 1: CURRENT (Asc + Ishta*6 + BPHS Offset) ---
    # My previous logic: Ishta*6 implies 1 Sign per 5 Ghatis (2 hours).
    # That's 12 signs in 24 hours. Matches Earth rotation.
    pp_1 = normalize(asc + (ishta_ghati * 6.0))
    # Correction: Movable (1,4,7,10): 0, Fixed (2,5,8,11): +120, Dual (3,6,9,12): +240? Or different?
    # User text says: Fixed +240, Dual +120. (Checking text...)
    # User text: "Fixed... + 240", "Dual... + 120".
    # My code used: Fixed +120, Dual +240. (I might have flipped it).
    
    # Let's test checking Asc Sign (Taurus -> Fixed)
    asc_sign = int(asc / 30) + 1
    offset_1 = 0
    if asc_sign in [2, 5, 8, 11]: # Fixed
        offset_1 = 120 # My code
    pp_1_final = normalize(pp_1 + offset_1)
    
    print(f"Formula 1 (Current: Asc + Ishta*6 + Fixed(+120)): {to_dms(pp_1_final)} (Diff: {abs(pp_1_final - 66.50):.2f})")

    # --- FORMULA 2: USER TEXT (Sun + Ishta/15 signs + Offset) ---
    # Sun + (IshtaVig / 15) signs
    signs_add = ishta_vig / 15.0
    deg_add = signs_add * 30.0
    pp_2 = normalize(sun + deg_add)
    
    sun_sign = int(sun / 30) + 1 # Leo -> 5 -> Fixed
    offset_2 = 0
    if sun_sign in [2, 5, 8, 11]: # Fixed
        offset_2 = 240 # User text says 240 for Fixed
    
    pp_2_final = normalize(pp_2 + offset_2)
    print(f"Formula 2 (User: Sun + IshtaVig/15 + SunFixed(+240)): {to_dms(pp_2_final)} (Diff: {abs(pp_2_final - 66.50):.2f})")
    
    # --- FORMULA 3: VARIATION (Asc + IshtaVig/15 + AscFixed(+240)) ---
    # Maybe User meant Ascendant?
    pp_3 = normalize(asc + deg_add)
    # Asc is Fixed (Taurus) -> +240
    pp_3_final = normalize(pp_3 + 240)
    print(f"Formula 3 (Var: Asc + IshtaVig/15 + AscFixed(+240)): {to_dms(pp_3_final)} (Diff: {abs(pp_3_final - 66.50):.2f})")
    
    # --- FORMULA 4: VARIATION (Use my calc but User's Offsets) ---
    # My calc (Asc+Ishta*6) is equiv to (Asc + IshtaVig/10 * 30)? No.
    # Ishta*6 = IshtaGhati * 6 = (Vig/60)*6 = Vig/10.
    # User says Vig/15 -> Signs. So Vig/15 * 30 = Vig * 2.
    # My calc: Vig * 0.1.
    # Huge difference.
    
    # Let's check Rate.
    # User: "1 degree every 4 minutes".
    # 24 hours = 1440 min. 1440 / 4 = 360 degrees.
    # So it cycles ONCE per day.
    # Ishta Ghati * 6 = (TotalGhatis is 60). 60 * 6 = 360.
    # So "Ishta * 6" IS "1 degree every 4 minutes".
    # (6 deg per Ghati. 1 Ghati=24min. 6 deg in 24 min => 1 deg in 4 min).
    # SO MY BASE FORMULA IS CORRECT compared to the description "1 degree every 4 min".
    
    # User Formula "Divide Vighatikas by 15... result gives signs".
    # Vighatikas in day = 60 * 60 = 3600.
    # 3600 / 15 = 240 Signs.
    # 240 * 30 = 7200 degrees.
    # 7200 / 360 = 20 cycles per day.
    # That contradicts "1 degree every 4 minutes".
    # So "Divide by 15" logic seems incompatible with "1 deg per 4 min".
    
    # I will bet on Formula 1 being correct logic, just need strict offsets.
    # User Offsets:
    # Movable: +0
    # Fixed: +240 (8 signs)
    # Dual: +120 (4 signs)
    
    # Let's re-test Formula 1 with THESE offsets.
    
    pp_1_base = normalize(asc + (ishta_ghati * 6.0))
    # Asc is Taurus (Fixed). User says +240.
    pp_1_user_offset = normalize(pp_1_base + 240)
    print(f"Formula 1 with User Offsets (Asc+Ishta*6 + Fixed(+240)): {to_dms(pp_1_user_offset)} (Diff: {abs(pp_1_user_offset - 66.50):.2f})")
    
    # What if we use Sun + Ishta*6?
    pp_4 = normalize(sun + (ishta_ghati * 6.0))
    # Sun is Leo (Fixed) -> +240
    pp_4_offset = normalize(pp_4 + 240)
    print(f"Formula 4 (Sun+Ishta*6 + SunFixed(+240)): {to_dms(pp_4_offset)} (Diff: {abs(pp_4_offset - 66.50):.2f})")

if __name__ == "__main__":
    debug()
