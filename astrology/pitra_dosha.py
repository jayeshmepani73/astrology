
"""
Pitra Dosha Calculator.
Checks for ancestral debt indications.
Common Rules:
1. Sun or Moon conjoined with Rahu or Ketu.
2. 9th Lord in 6, 8, 12.
3. Rahu/Ketu in 1, 5, 9 houses.
"""

def check_pitra_dosha(planets, asc_deg):
    """
    Checks for Pitra Dosha.
    Returns Dictionary with Status, Type, and Remedies.
    """
    sun_lon = planets["Sun"]
    moon_lon = planets["Moon"]
    rahu_lon = planets["Rahu"]
    ketu_lon = planets["Ketu"]
    saturn_lon = planets["Saturn"]
    
    asc_sign = int(asc_deg / 30)
    
    # House positions (0-based) from Lagna
    def get_house(lon, asc_deg):
        return (int(lon / 30) - int(asc_deg / 30)) % 12
        
    rahu_house = get_house(rahu_lon, asc_deg)
    ketu_house = get_house(ketu_lon, asc_deg)
    
    reasons = []
    
    # Rule 1: Sun/Moon Conjunction with Rahu/Ketu (within 10 deg approx or same sign)
    # Using Sign Conjunction for simplicity
    sun_sign = int(sun_lon / 30)
    moon_sign = int(moon_lon / 30)
    rahu_sign = int(rahu_lon / 30)
    ketu_sign = int(ketu_lon / 30)
    saturn_sign = int(saturn_lon / 30)
    
    if sun_sign in [rahu_sign, ketu_sign]:
        reasons.append("Sun conjunct Rahu/Ketu")
    if moon_sign in [rahu_sign, ketu_sign]:
        reasons.append("Moon conjunct Rahu/Ketu")
        
    # Rule 2: Rahu/Ketu in 1, 5, 9 (Dharma Trikona)
    if rahu_house in [0, 4, 8]:
        reasons.append(f"Rahu in House {rahu_house + 1}")
    if ketu_house in [0, 4, 8]:
        reasons.append(f"Ketu in House {ketu_house + 1}")
        
    has_dosha = bool(reasons)
    
    desc_text = "Pitra Dosha is a Karmic Debt of the ancestors..." # From screenshot
    
    return {
        "Has_Dosha": has_dosha,
        "Type": "Pitru-Shrap" if has_dosha else "None",
        "Description": desc_text,
        "Effects": reasons if has_dosha else ["No major Pitra Dosha detected."]
    }
