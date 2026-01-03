from astronomy.ephemeris import normalize, get_ascendant
from astronomy.sun_times import get_interval_and_start, get_birth_datetime
import datetime

# ==============================================================================
# APRAKASHA UPAGRAHAS (Sun-based offsets)
# ==============================================================================

def aprakasha_upagrahas(sun_lon):
    dhuma = normalize(sun_lon + 133.333333)
    vyatipata = normalize(360.0 - dhuma)
    parivesha = normalize(180.0 + vyatipata)
    indrachapa = normalize(360.0 - parivesha)
    upaketu = normalize(indrachapa + 16.666667)
    
    return {
        "Dhuma": dhuma,
        "Vyatipata": vyatipata,
        "Parivesha": parivesha,
        "Indrachapa": indrachapa,
        "Upaketu": upaketu
    }

# ==============================================================================
# TIME-BASED UPAGRAHAS (Gulika, Mandi, etc.)
# ==============================================================================
# Gulika: 8-part division. Lord of Saturn's part.
# Mandi: Rising at specific Ghati. 
# Tables for Day/Night.

# Generic Upagraha Calculation
# Planets mapping: Sun=0, Moon=1, Mars=2, Merc=3, Jup=4, Ven=5, Sat=6
# Matches Python weekday + 1 (Sunday=0 for Vedic) if 0=Sun. 
# Python: Mon=0 -> +1 = 1(Mon). Sun=6 -> +1=7%7=0(Sun). Correct.

PLANET_ORDER = [0, 1, 2, 3, 4, 5, 6] # Sun to Sat

def _upagraha_longitude(time_dt, birth):
    """Calculate ascendant at a specific time for upagraha longitude."""
    import swisseph as swe
    from config import AYANAMSA
    from astronomy.ephemeris import SIDM_MAP
    
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)
    
    # Convert Local Time to UTC for Swisseph
    if time_dt.tzinfo is not None:
        time_u = time_dt.astimezone(datetime.timezone.utc)
    else:
        time_u = time_dt 

    jd = swe.julday(time_u.year, time_u.month, time_u.day,
                    time_u.hour + time_u.minute/60 + time_u.second/3600)
                    
    ayanamsa = swe.get_ayanamsa_ut(jd)
    _, ascmc = swe.houses(jd, birth["latitude"], birth["longitude"])
    return normalize(ascmc[0] - ayanamsa)

# MANDI: Rise time in Ghatis (out of 30).
MANDI_GHATI_DAY = {0: 26, 1: 22, 2: 18, 3: 14, 4: 10, 5: 6, 6: 2}
MANDI_GHATI_NIGHT = {0: 10, 1: 6, 2: 2, 3: 26, 4: 22, 5: 18, 6: 14}

def get_mandi(birth, weekday, is_day, start, interval):
    """Calculate Mandi longitude."""
    ghati_val = MANDI_GHATI_DAY[weekday] if is_day else MANDI_GHATI_NIGHT[weekday]
    
    # Proportion of day/night (assuming 30 ghatis total standard)
    seconds_offset = interval * (ghati_val / 30.0)
    mandi_time = start + datetime.timedelta(seconds=seconds_offset)
    
    return _upagraha_longitude(mandi_time, birth)

def get_upagraha_part_index(target_planet_id, weekday_vedic, is_day):
    """
    Find which 1-based part index (1..8) belongs to target_planet_id.
    Day: Start = weekday_vedic.
    Night: Start = (weekday_vedic + 4) % 7 (5th from day lord).
    Sequence: Sun, Moon, Mars, Mer, Jup, Ven, Sat (Cyclic).
    8th part is lordless -> returns None? Or handled?
    Text says "seven ruled by planets, the eighth lordless".
    So we iterate 7 parts. If target found, return index.
    """
    start_lord = weekday_vedic if is_day else (weekday_vedic + 4) % 7
    
    current_lord = start_lord
    for part_num in range(1, 8):
        if current_lord == target_planet_id:
            return part_num
        current_lord = (current_lord + 1) % 7
        
    return None # Target not found in 7 parts? Should always be found as all 7 planets rule 1 part each.

def get_time_upagraha(birth, target_planet_id, weekday, is_day, start, interval):
    part_idx = get_upagraha_part_index(target_planet_id, weekday, is_day)
    
    if part_idx is None:
        # Should not happen for valid planets
        return 0.0
        
    # Time = Start + (Duration / 8) * (PartIdx - 1)
    seconds_offset = (interval / 8.0) * (part_idx - 1)
    calc_time = start + datetime.timedelta(seconds=seconds_offset)
    
    return _upagraha_longitude(calc_time, birth)

def time_based_upagrahas(birth):
    interval, start, is_day = get_interval_and_start(birth)
    print(f"DEBUG: Upagraha Calc - IsDay={is_day}, Start={start}, Interval={interval}")
    birth_dt = get_birth_datetime(birth)
    
    # Vedic Weekday: Sun=0, Mon=1 ... Sat=6
    # Python: Mon=0 ... Sun=6
    wd_py = birth_dt.weekday()
    wd_vedic = (wd_py + 1) % 7
    
    # IDs: Sun=0, Mon=1, Mar=2, Mer=3, Jup=4, Ven=5, Sat=6
    
    return {
        "Gulika": get_time_upagraha(birth, 6, wd_vedic, is_day, start, interval), # Saturn
        "Mandi": get_mandi(birth, wd_vedic, is_day, start, interval), # Special logic
        "Kaala": get_time_upagraha(birth, 0, wd_vedic, is_day, start, interval), # Sun
        "Mrityu": get_time_upagraha(birth, 2, wd_vedic, is_day, start, interval), # Mars
        "Artha Prahara": get_time_upagraha(birth, 3, wd_vedic, is_day, start, interval), # Mercury
        "Yama Ghantaka": get_time_upagraha(birth, 4, wd_vedic, is_day, start, interval) # Jupiter
    }
