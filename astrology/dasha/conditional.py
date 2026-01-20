from astrology.constants import ZODIAC_SIGNS
from astrology.utils import get_angular_distance

# -----------------------------------------------------------------------------
# SPECIFIC DASHA APPLICABILITY RULES (BPHS)
# -----------------------------------------------------------------------------

def check_shodashottari(birth_data, asc_sign, moon_lon):
    """
    Shodashottari Dasha (116 Years).
    Applicable if:
    1. Birth in Krishna Paksha AND Lagna in Sun's Hora.
    2. OR Birth in Shukla Paksha AND Lagna in Moon's Hora.
    (Some variations exist, using BPHS standard).
    """
    # 1. Determine Paksha
    # Tithi index 0-14 is Shukla, 15-29 is Krishna.
    # We need Tithi. Or calculate from Sun-Moon angle.
    from astrology.panchanga import get_tithi
    # Assuming we have sun_lon available or can re-calc. 
    # For now, let's pass tithi or calculate angle.
    # We will accept arguments in main checker.
    pass

def check_condition_dashas(birth_data, planets, asc_sign, sun_lon, moon_lon):
    """
    Checks applicability of various conditional dashas.
    Returns a dictionary of results.
    """
    results = {}
    
    # --- Helpers ---
    def get_sign(lon): return int(lon / 30)
    
    # calc tithi/paksha
    angle = (moon_lon - sun_lon) % 360
    tithi_idx = int(angle / 12)
    is_shukla = (tithi_idx < 15)
    paksha = "Shukla" if is_shukla else "Krishna"
    
    # calc hora (approx based on odd/even sign)
    # Odd Sign: 0-15 Sun, 15-30 Moon
    # Even Sign: 0-15 Moon, 15-30 Sun
    asc_deg = birth_data.get("ascendant_degree", 0.0) # Need exact degree
    asc_deg_in_sign = asc_deg % 30
    
    is_odd_sign = (asc_sign % 2 == 0) # 0=Aries(Odd), 1=Taurus(Even) -- Wait.
    # ZODIAC_SIGNS index: 0=Aries (Odd), 1=Taurus (Even)...
    # Odd indices are Even Signs (0, 2, 4...) -> Aries (1), Gemini (3)...
    # Actually: 0=Aries (Odd), 1=Taurus (Even).
    # Odd Signs: 0, 2, 4, 6, 8, 10
    # Even Signs: 1, 3, 5, 7, 9, 11
    
    in_odd_sign = (asc_sign % 2 == 0)
    
    if in_odd_sign:
        hora = "Sun" if asc_deg_in_sign < 15 else "Moon"
    else:
        hora = "Moon" if asc_deg_in_sign < 15 else "Sun"
        
    # -------------------------------------------------------------------------
    # 1. Shodashottari (116y)
    # BPHS: Krishna + Sun Hora OR Shukla + Moon Hora
    # -------------------------------------------------------------------------
    sho_app = False
    sho_reason = f"Birth is {paksha} Paksha, Lagna in {hora} Hora."
    
    if (not is_shukla and hora == "Sun") or (is_shukla and hora == "Moon"):
        sho_app = True
        sho_reason += " (Matches Condition)"
    else:
        sho_reason += " (Mismatch)"
        
    results["Shodashottari"] = {"applicable": sho_app, "reason": sho_reason}
    
    # -------------------------------------------------------------------------
    # 2. Dwisaptati Sama (72y)
    # BPHS: Lagna Lord in 7th OR 7th Lord in Lagna.
    # -------------------------------------------------------------------------
    from astrology.constants import SIGN_LORDS
    
    lagna_lord = SIGN_LORDS[asc_sign]
    sign_7 = (asc_sign + 6) % 12
    lord_7 = SIGN_LORDS[sign_7]
    
    ll_pos = get_sign(planets[lagna_lord])
    l7_pos = get_sign(planets[lord_7])
    
    dwi_app = False
    dwi_reason = ""
    
    cond1 = (ll_pos == sign_7) # Lagna Lord in 7th
    cond2 = (l7_pos == asc_sign) # 7th Lord in Lagna
    
    if cond1 and cond2:
        dwi_app = True
        dwi_reason = "Lagna Lord in 7th AND 7th Lord in Lagna."
    elif cond1:
        dwi_app = True
        dwi_reason = "Lagna Lord in 7th House."
    elif cond2:
        dwi_app = True
        dwi_reason = "7th Lord in Lagna."
    else:
        dwi_reason = "Lagna Lord/7th Lord not in mutual exchange or 1/7 axis."
        
    results["Dwisaptati_Sama"] = {"applicable": dwi_app, "reason": dwi_reason}
    
    # -------------------------------------------------------------------------
    # 3. Dwadashottari (112y)
    # BPHS: Lagna in navamsa of Venus?
    # Common rule: Lagna Amsha is Venus (Lib/Tau)
    # -------------------------------------------------------------------------
    # Calculate Navamsa Sign of Ascendant
    # Each Navamsa = 3 deg 20 min = 3.333 deg
    abs_degree = (asc_sign * 30) + asc_deg_in_sign
    navamsa_idx = int(abs_degree / 3.333333333) % 12 # Simple mapping 0-108?
    # No, complex calculation.
    # Logic:
    # Fiery (Moveable-like?): start Aries.
    # Earthy: start Cap.
    # Airy: start Lib.
    # Watery: start Can.
     # Or standard:
    # Moveable (1,4,7,10): Start Self
    # Fixed (2,5,8,11): Start 9th from Self
    # Dual (3,6,9,12): Start 5th from Self
    
    # 1-based signs:
    sign_num = asc_sign + 1
    # 0 based sign
    sign_idx = asc_sign
    
    # Navamsa chunk in sign (0-8)
    nav_chunk = int(asc_deg_in_sign / 3.333333333)
    
    # Triplicity
    # Standard Parashara Navamsa:
    # Movable (1,4,7,10): Count from Sign itself.
    # Fixed (2,5,8,11): Count from 9th from Sign.
    # Dual (3,6,9,12): Count from 5th from Sign.
    
    if sign_num in [1, 4, 7, 10]: # Movable
        # Movable: Starts from Sign itself
        start = sign_idx
    elif sign_num in [2, 5, 8, 11]: # Fixed
        # Fixed: Starts from 9th from Sign
        start = (sign_idx + 8) % 12
    else: # Dual (3, 6, 9, 12)
        # Dual: Starts from 5th from Sign
        start = (sign_idx + 4) % 12
        
    nav_sign = (start + nav_chunk) % 12
            
    # Check if Venus owned (Tau=1, Lib=6 0-indexed)
    is_venus_nav = (nav_sign in [1, 6])
    
    dwa_app = is_venus_nav
    dwa_reason = f"Lagna Navamsa is {ZODIAC_SIGNS[nav_sign]}."
    if is_venus_nav: dwa_reason += " (Venus Owned - Applicable)"
    else: dwa_reason += " (Not Venus Owned)"
    
    results["Dwadashottari"] = {"applicable": dwa_app, "reason": dwa_reason}
    
    # -------------------------------------------------------------------------
    # 4. Shat Trimshat Sama (36y)
    # BPHS: Day + Sun Lagna Hora OR Night + Moon Lagna Hora
    # (Checking logic for Day/Night)
    # -------------------------------------------------------------------------
    # We need is_daytime.
    # Approx: Sun in 7th to 12th house (above horizon) logic?
    # Or strict sunrise/sunset check.
    # We'll use the passed Sun position relative to Ascendant as proxy if time not available, 
    # BUT we know main passes specific time. 
    # Is Sun above horizon?
    # 1st House is Horizon (Rising). 7th is Setting.
    # If Sun is in H12, H11, H10, H9, H8, H7 -> Day?
    # Let's use simple logic: Is Sun's distance from Ascendant between 180 and 360? (Below horizon)
    # 0 to 180 (Above? No).
    # Asc is East. Desc is West.
    # Day is when Sun is between Asc and Dsc (above earth)? No.
    # Ascendant is rising. Sun below ascendant is night (pre-dawn).
    # Sun above ascendant (H12) is Day.
    # Actually:
    # Houses 1 to 6 are below horizon (Night).
    # Houses 7 to 12 are above horizon (Day).
    # Let's verify.
    # H1 is just rising. H12 is just risen.
    # So Sun in H12, 11, 10, 9, 8, 7 is Day.
    # Sun in H1, 2, 3, 4, 5, 6 is Night. (Approximately).
    
    sun_house_idx = (int(sun_lon/30) - asc_sign) % 12 #(0 to 11)
    # Houses 0-5 (1 to 6): Below? 
    # Midheaven is H10.
    # So 7,8,9,10,11,12 are Day.
    # Indices 6, 7, 8, 9, 10, 11.
    is_day = (sun_house_idx >= 6)
    
    shat_app = False
    shat_reason = f"Birth is {'Day' if is_day else 'Night'}, Lagna in {hora} Hora."
    
    if (is_day and hora == "Sun") or (not is_day and hora == "Moon"):
        shat_app = True
        shat_reason += " (Matches Condition)"
    else:
        shat_reason += " (Mismatch)"
        
    results["Shat_Trimshat_Sama"] = {"applicable": shat_app, "reason": shat_reason}
    
    return results
