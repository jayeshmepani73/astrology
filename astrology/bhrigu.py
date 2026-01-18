
from astrology.yogas.utils import normalize, get_sign, get_house_num_from_lagna

def calculate_bhrigu_bindu(moon_lon, rahu_lon):
    """
    Calculates Bhrigu Bindu (Destiny Point).
    Definition: Midpoint of Moon and Rahu.
    Formula: (Moon + Rahu) / 2
    Note: Handle cyclic wrap-around correctly to get the midpoint on the shorter arc?
    Actually, standard definition simply sums them.
    However, mathematically, (350 + 10) / 2 = 180. The midpoint of 350(-10) and 10 is 0.
    The simple average works for linear, but on circle we must be careful.
    
    Correct Algorithm:
    1. Diff = Rahu - Moon
    2. If Diff < 0, Diff += 360
    3. Midpoint = Moon + (Diff / 2)
    This ensures we go from Moon to Rahu (or vice versa).
    Most software defines it as: Point exactly between Rahu and Moon.
    Which side? Rahu and Moon are the axes of destiny.
    Usually the 'shorter' arc is not always the rule, but standard practice:
    If (Moon + Rahu) > 360, subtract 360?
    Let's check Nadi literature: "Add longitude of Moon and Rahu. Divide by 2."
    Example: Moon 26 deg (Aries), Rahu 140 deg (Leo). Sum = 166. Div 2 = 83 (Gemini).
    Example: Moon 350, Rahu 10. Sum 360. Div 2 = 180 (Libra). 
    Wait. 350 (-10) and 10 (+10). Midpoint is 0 (Aries).
    Why does Sum/2 give opposition?
    Because (A+B)/2 is the average.
    If A=350, B=10. Average = 180.
    This is the mathematical average on 0-360 line.
    But 350 and 10 are 20 degrees apart. The midpoint should be at 0 (360).
    The "Average" formula gives the midpoint of the LONG arc (340 deg) which is 170 deg away.
    
    Correction:
    We need the vector mean or handle the wrap.
    Standard Nadi method:
    "Add the longitude of Rahu and Moon. Divide by 2. If the sum > 360, subtract 360?"
    No, if sum > 360, divide result?
    Let's assume the Vector method is safest.
    But actually, classical texts often just say "Sum - Quotient".
    Let's use the shorter arc midpoint which makes physical sense.
    """
    
    # Vector arithmetic to be safe or simple distance logic
    diff = abs(rahu_lon - moon_lon)
    
    if diff > 180:
        # The midpoint is on the zero-crossing side
        # e.g. 350 and 10.
        # Average of (350) and (370) -> 360 -> 0.
        # So if diff > 180, unwrap one value.
        if rahu_lon < moon_lon:
            rahu_lon += 360
        else:
            moon_lon += 360
            
    bindu = (moon_lon + rahu_lon) / 2
    return normalize(bindu)

def get_bhrigu_bindu_info(bindu_lon, asc_lon):
    """
    Returns the sign and house of Bhrigu Bindu.
    """
    sign = get_sign(bindu_lon)
    house = get_house_num_from_lagna(sign, get_sign(asc_lon))
    return {
        "longitude": bindu_lon,
        "sign": sign,
        "house": house
    }
