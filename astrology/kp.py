from astronomy.ephemeris import normalize
from astrology.nakshatra import NAKSHATRAS, NAKSHATRA_LORDS
import math

# Vimshottari Lords Order (Ketu to Mercury)
VIMSHOTTARI_ORDER = [
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'
]

# Map each Nakshatra to its Lord (0..26)
NAKSHATRA_OWNER = [
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury',
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury',
    'Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'
]

def kp_sub_and_sublord(lon):
    """
    Return dict: {star, sub (0..8), sublord, sub_frac}
    Uses 9 subdivisions of each nakshatra (KP standard).
    Sublord determined by stepping through VIMSHOTTARI_ORDER starting at star owner.
    """
    UNIT = 13.333333333333334
    ln = normalize(lon)
    
    # Nakshatra index (0..26)
    star = int(math.floor(ln / UNIT)) % 27
    
    # Fraction within Nakshatra
    frac = ln - (int(ln / UNIT) * UNIT)
    if frac < 0: frac += UNIT # basic check
    
    # KP Divides nakshatra into 9 unequal parts based on Vimshottari proportion?
    # User's code used EQUAL 9 parts?
    # "sub_unit = UNIT / 9.0" -> EQUAL parts.
    # Note: True KP uses unequal parts (proportional to dasa years).
    # User provided snippet: "sub_unit = UNIT / 9.0".
    # I will stick to USER'S provided logic for parity, but note that KP usually uses unequal.
    
    sub_unit = UNIT / 9.0
    sub = int(math.floor(frac / sub_unit))  # 0..8
    if sub > 8: sub = 8
    
    star_owner = NAKSHATRA_OWNER[star]
    
    # Find start index in Vimshottari cycle
    start_idx = VIMSHOTTARI_ORDER.index(star_owner)
    
    # Sub lord is the (start + sub)-th planet in cycle
    sublord = VIMSHOTTARI_ORDER[(start_idx + sub) % 9]
    
    # Sub-sub (81 divisions) for higher resolution
    sub_sub_unit = sub_unit / 9.0
    sub_sub_frac = frac - (sub * sub_unit)
    sub_sub = int(math.floor(sub_sub_frac / sub_sub_unit))
    if sub_sub > 8: sub_sub = 8
    
    sub_sub_lord = VIMSHOTTARI_ORDER[(start_idx + sub*9 + sub_sub) % 9]
    
    return {
        "nakshatra": NAKSHATRAS[star],
        "nakshatra_lord": star_owner,
        "sub": sub + 1,
        "sub_lord": sublord,
        "sub_sub_lord": sub_sub_lord
    }
