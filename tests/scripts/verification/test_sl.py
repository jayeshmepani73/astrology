
from astronomy.ephemeris import normalize
from astrology.constants import NAK_SPAN_DEG

def get_nakshatra_progress(moon_lon):
    # Nak span = 13.3333...
    span = 360.0 / 27.0
    nak_idx = int(moon_lon / span)
    nak_start = nak_idx * span
    traversed = moon_lon - nak_start
    proportion = traversed / span
    return proportion

def calculate_sree_lagna_prop(asc_lon, moon_lon):
    prop = get_nakshatra_progress(moon_lon)
    # Add (Proportion * 360) to Ascendant
    sl = normalize(asc_lon + (prop * 360.0))
    return sl, prop


# Concrete Values from DEBUG log
asc_val = 54.51897935852493
moon_val = 275.69729520048776

sl_prop, prop = calculate_sree_lagna_prop(asc_val, moon_val)
print(f"Prop: {prop}")
print(f"SL (Prop method): {sl_prop}")
