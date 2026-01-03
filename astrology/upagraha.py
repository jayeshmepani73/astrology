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

# GULIKA: 8 Parts.
# Day: Sun-Sat order. Mon(1) start.
# Night: Sun-Sat order. 5th from DayLord start.
# Value is 1-based index of the part (1..8).
# Gulika is ALWAYS Saturn's part.
# My previous analysis derived:
# Day: Sun(7), Mon(6), Tue(5), Wed(4), Thu(3), Fri(2), Sat(1)
# Night: Sun(3), Mon(2), Tue(1), Wed(7), Thu(6), Fri(5), Sat(4)
GULIKA_DAY_PART_IDX = {0: 7, 1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1}
GULIKA_NIGHT_PART_IDX = {0: 3, 1: 2, 2: 1, 3: 7, 4: 6, 5: 5, 6: 4}

# MANDI: Rise time in Ghatis (out of 30).
# Day: Sun(26), Mon(22), Tue(18), Wed(14), Thu(10), Fri(6), Sat(2)
# Night: Sun(10), Mon(6), Tue(2), Wed(26), Thu(22), Fri(18), Sat(14)
# (Shifted by 4 steps or specific logic).
MANDI_GHATI_DAY = {0: 26, 1: 22, 2: 18, 3: 14, 4: 10, 5: 6, 6: 2}
MANDI_GHATI_NIGHT = {0: 10, 1: 6, 2: 2, 3: 26, 4: 22, 5: 18, 6: 14}

def _upagraha_longitude(time_dt, birth):
    """Calculate ascendant at a specific time for upagraha longitude."""
    import swisseph as swe
    from config import AYANAMSA
    from astronomy.ephemeris import SIDM_MAP
    
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)
    
    jd = swe.julday(time_dt.year, time_dt.month, time_dt.day,
                    time_dt.hour + time_dt.minute/60 + time_dt.second/3600)
                    
    ayanamsa = swe.get_ayanamsa_ut(jd)
    _, ascmc = swe.houses(jd, birth["latitude"], birth["longitude"])
    return normalize(ascmc[0] - ayanamsa)

def get_gulika(birth, weekday, is_day, start, interval):
    """Calculate Gulika longitude."""
    # Lookup part index
    part_idx = GULIKA_DAY_PART_IDX[weekday] if is_day else GULIKA_NIGHT_PART_IDX[weekday]
    
    # Time = Start + (Duration / 8) * (PartIdx - 1)
    # Why -1? Beacuse Part 1 starts at time 0.
    seconds_offset = (interval / 8.0) * (part_idx - 1)
    gulika_time = start + datetime.timedelta(seconds=seconds_offset)
    
    return _upagraha_longitude(gulika_time, birth)

def get_mandi(birth, weekday, is_day, start, interval):
    """Calculate Mandi longitude."""
    ghati_val = MANDI_GHATI_DAY[weekday] if is_day else MANDI_GHATI_NIGHT[weekday]
    
    # Proportion of day/night (assuming 30 ghatis total standard)
    # Time = Start + (Duration * (Ghati / 30))
    seconds_offset = interval * (ghati_val / 30.0)
    mandi_time = start + datetime.timedelta(seconds=seconds_offset)
    
    return _upagraha_longitude(mandi_time, birth)

def time_based_upagrahas(birth):
    interval, start, is_day = get_interval_and_start(birth)
    birth_dt = get_birth_datetime(birth)
    
    # Python weekday: Mon=0 -> Sun=0 mapping for Vedic
    # Vedic: Sun=0, Mon=1...
    # Python: Mon=0, Tue=1... Sun=6
    # Map: (Python + 1) % 7
    weekday = (birth_dt.weekday() + 1) % 7
    
    # We only implement Gulika and Mandi robustly for now.
    # Others (Kala/Mrityu) usually follow Mandi-like Ghati tables or Gulika-like Part tables.
    # For now, sticking to High Confidence items.
    
    return {
        "Gulika": get_gulika(birth, weekday, is_day, start, interval),
        "Mandi": get_mandi(birth, weekday, is_day, start, interval)
    }
