from astrology.constants import NAKSHATRA_NAMES

NAKSHATRAS = NAKSHATRA_NAMES

from astrology.constants import VIMSHOTTARI_ORDER

NAKSHATRA_LORDS = VIMSHOTTARI_ORDER

def get_nakshatra_info(longitude):
    # longitude is 0-360
    total_minutes = longitude * 60
    # Each nakshatra is 13°20' = 800 minutes
    nak_idx = int(total_minutes // 800)
    nak_name = NAKSHATRAS[nak_idx % 27]
    nak_lord = NAKSHATRA_LORDS[nak_idx % 9]
    
    # Each pada is 3°20' = 200 minutes
    pada = int((total_minutes % 800) // 200) + 1
    
    return nak_name, pada, nak_lord
