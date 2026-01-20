from astrology.constants import ZODIAC_SIGNS
from astrology.yogas.utils import get_sign_lord

# Shoola Dasha (Longevity/Death)
# Fixed Period: 9 Years per sign.
# Sequence:
# 1. Determine Stronger of Lagna vs 7th House.
# 2. Start from that strong sign.
# 3. Direction: Always Regular (Zodaical) ?? 
# check BPHS: "Shoola Dasha flows forward for finding death".
# Some sources says Odd/Even logic like Chara.
# BPHS Ch 33 Sloka 35: "The dashas commence from the stronger of 1/7... The dashas are of 9 years... Motion is always zodiacal."
# (Some variants use Odd/Even, but standard BPHS Shoola is often linear 9y).
# Let's implement BPHS Standard: Linear 9 years.

def calculate_shoola_dasha(asc_sign, planets):
    """
    Calculates Jaimini Shoola Dasha.
    Duration: Fixed 9 years per sign.
    Sequence: Starts from stronger of Lagna/7th.
    Order: Zodiacal (1, 2, 3...) (Some traditions vary, using strict BPHS zodiacal).
    """
    # 1. Strength of Lagna vs 7th
    sign_1 = asc_sign
    sign_7 = (asc_sign + 6) % 12
    
    # Simple strength: Number of planets in sign + Aspect strength (Jaimini).
    # Or just use occupancy count as proxy.
    def get_occupancy(s):
        c = 0
        for p, lon in planets.items():
            if int(lon/30) == s: c += 1
        return c
        
    str_1 = get_occupancy(sign_1)
    str_7 = get_occupancy(sign_7)
    
    start_sign = sign_1 if str_1 >= str_7 else sign_7
    
    dashas = []
    current_age = 0.0
    
    for i in range(12):
        sign_idx = (start_sign + i) % 12
        duration = 9.0
        
        dashas.append({
            "sign": ZODIAC_SIGNS[sign_idx],
            "sign_id": sign_idx + 1,
            "duration": duration,
            "start_age": current_age,
            "end_age": current_age + duration
        })
        current_age += duration
        
    return dashas
