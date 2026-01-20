
# Tri-Pataki Chakra (Tajika Annual Analysis)
# Used to check Vedha (Obstruction) on the Annual Lagna/Moon.

def calculate_tripataki_vedha(birth_year, current_year, natal_positions, annual_lagna_sign):
    """
    Calculates Tri-Pataki Chakra Vedha for a specific year.
    
    Args:
        birth_year (int): Year of birth.
        current_year (int): Current year of analysis.
        natal_positions (dict): Natal {Planet: SignIndex 0-11}.
        annual_lagna_sign (int): Sign index of Annual Lagna.
        
    Returns:
        dict: {
            "Points": {Planet: ProgressedSign},
            "Vedha_on_Lagna": [List of Planets causing Vedha],
            "Vedha_on_Moon": [List of Planets causing Vedha]
        }
    """
    # 1. Calculate Progression
    # Age (Completed Years + 1 = Current Year index? or just (Curr - Birth)?)
    # "Divide the current year by..." usually means Age in Years.
    # Ref says "Number of completed years plus one". so (Curr - Birth + 1).
    age = current_year - birth_year + 1
    
    progressed_signs = {}
    
    # Moon: Age % 9
    rem_moon = age % 9
    if rem_moon == 0: rem_moon = 9
    # Count from Natal Moon
    # "Remainder indicates position... counted from natal sign".
    # e.g. Rem 1 = Same Sign. Rem 2 = 2nd Sign.
    natal_moon_sign = natal_positions.get("Moon", 0)
    prog_moon = (natal_moon_sign + (rem_moon - 1)) % 12
    progressed_signs["Moon"] = prog_moon
    
    # Sun, Mer, Jup, Ven, Sat: Age % 4
    rem_4 = age % 4
    if rem_4 == 0: rem_4 = 4
    for p in ["Sun", "Mercury", "Jupiter", "Venus", "Saturn"]:
        natal_s = natal_positions.get(p, 0)
        prog_s = (natal_s + (rem_4 - 1)) % 12
        progressed_signs[p] = prog_s
        
    # Mar, Rah, Ket: Age % 6
    rem_6 = age % 6
    if rem_6 == 0: rem_6 = 6
    
    # Mars
    natal_mar = natal_positions.get("Mars", 0)
    progressed_signs["Mars"] = (natal_mar + (rem_6 - 1)) % 12
    
    # Rahu (Reverse)
    # "Rahu... reverse order"
    # Usually means count backwards?
    # Or just (Natal - (rem-1))?
    if "Rahu" in natal_positions:
        natal_rahu = natal_positions["Rahu"]
        # Reverse count: Sign - distance
        progressed_signs["Rahu"] = (natal_rahu - (rem_6 - 1) + 12) % 12
        
    # Ketu (Opposite Rahu)
    if "Rahu" in progressed_signs:
        progressed_signs["Ketu"] = (progressed_signs["Rahu"] + 6) % 12
        
    # 2. Check Vedha
    # Standard Tri-Pataki Vedha Points from Lagna/Point: 1, 4, 8, 9, 12.
    # Also 5? Ref says "1, 4, 8, 9, 12".
    # Sometimes 5, 7? 
    # Let's stick to the common 1, 4, 8, 9, 12 set.
    
    vedha_points = [0, 3, 7, 8, 11] # 0-based indices for 1, 4, 8, 9, 12
    
    vedha_on_lagna = []
    vedha_on_moon = []
    
    # Check Vedha on Annual Lagna
    for p, p_sign in progressed_signs.items():
        # Distance from Lagna
        dist = (p_sign - annual_lagna_sign + 12) % 12
        if dist in vedha_points:
            vedha_on_lagna.append(p)
            
    # Check Vedha on Progressed Moon? Or Natal Moon?
    # "Vedha is primarily observed for the Moon and Lagna".
    # Usually Progressed Moon in the Chart.
    # Let's check on Progressed Moon.
    cutoff_moon = progressed_signs["Moon"]
    for p, p_sign in progressed_signs.items():
        if p == "Moon": continue
        dist = (p_sign - cutoff_moon + 12) % 12
        if dist in vedha_points:
            vedha_on_moon.append(p)
            
    return {
        "Points": progressed_signs,
        "Vedha_on_Lagna": vedha_on_lagna,
        "Vedha_on_Moon": vedha_on_moon
    }
