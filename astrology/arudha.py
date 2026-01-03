from astronomy.ephemeris import normalize

# Sign Rulers (Classical)
# 0:Ar(Ma), 1:Ta(Ve), 2:Ge(Me), 3:Cn(Mo), 4:Le(Su), 5:Vi(Me)
# 6:Li(Ve), 7:Sc(Ma), 8:Sg(Ju), 9:Cp(Sa), 10:Aq(Sa), 11:Pi(Ju)
# Note: Aqu/Sc are sometimes assigned to Ra/Ke in Jaimini, but Parashara main uses Sa/Ma.
# We stick to main lords for standard Arudha.
SIGN_RULERS = {
    0: "Mars", 1: "Venus", 2: "Mercury", 3: "Moon", 4: "Sun", 5: "Mercury",
    6: "Venus", 7: "Mars", 8: "Jupiter", 9: "Saturn", 10: "Saturn", 11: "Jupiter"
}

def sign_distance(start_sign_idx, end_sign_idx):
    """Calculate distance from start to end sign (1..12)."""
    # 0 based dist?
    # e.g. Ar(0) to Ar(0) = 0?
    # Usually we count inclusive in vedic (1), but standard math uses 0-11 distance relative.
    # Here we need distance: e.g. Ar to Ta is 1 sign away.
    dist = (end_sign_idx - start_sign_idx) % 12
    return dist

def calculate_arudha(house_num, asc_lon, planets):
    """
    Calculate Arudha for a specific house index (1-based).
    """
    asc_sign = int(asc_lon / 30)
    
    # Sign of the house in question
    # House 1 is asc_sign. House 2 is asc_sign + 1...
    house_sign_idx = (asc_sign + (house_num - 1)) % 12
    
    # Lord of that sign
    lord_name = SIGN_RULERS[house_sign_idx]
    
    # Position of lord
    if lord_name not in planets:
        return 0.0 # Should not happen with main 7 planets
        
    lord_lon = planets[lord_name]
    lord_sign_idx = int(lord_lon / 30)
    
    # Distance from House to Lord
    # Count: If Lord is in House, dist = 1?
    # Algorithm: Arudha is as far from Lord as Lord is from House.
    # Dist = (Lord - House)
    # Arudha = Lord + Dist
    dist = sign_distance(house_sign_idx, lord_sign_idx)
    
    arudha_sign_idx = (lord_sign_idx + dist) % 12
    
    # Exceptions (Jaimini/BPHS) -- simplified pragmatic version usually applied
    # If Arudha falls in same sign or 7th from it?
    # Rule 1: If Lord is in the House itself (Dist=0), Arudha falls in 10th from House.
    # Rule 2: If Lord is in 7th from House (Dist=6), Arudha falls in 4th from House.
    # Let's apply standard calculation first.
    
    # Dist 0 -> Arudha is in same sign. -> Move to 10th (Dist + 9??)
    # Dist 6 -> Arudha is in 7th sign. -> Move to 4th (Dist = 3 relative to house?)
    
    # BPHS 30.6-8 exceptions:
    # "If AR falls in the Lagna itself, it is in 10th. If in 7th, it is in 4th."
    # Wait, "If AR falls in Lagna".
    # Normal calc:
    # If Lord in House -> Dist=0 -> AR in House. -> Shift to 10th from House? Yes.
    # If Lord in 7th -> AR in 7th. -> Shift to 4th from House? Yes.
    
    # Check "current" arudha relative to house
    dist_ar_from_house = sign_distance(house_sign_idx, arudha_sign_idx)
    
    if dist_ar_from_house == 0:
        arudha_sign_idx = (arudha_sign_idx + 9) % 12 # 10th house (index +9)
    elif dist_ar_from_house == 6:
        # 7th house (index +6). Shift to 4th from house (index +3).
        # We need to reach index+3.
        # Current is index+6. So subtract 3 or add 9?
        # Actually standard says "4th from it".
        # 4th from House = House + 3.
        arudha_sign_idx = (house_sign_idx + 3) % 12
        
    # Degree: usually same as Lagna degree (or Lord degree?)
    # Most software uses Lagna Degree for all Arudhas (Uniformity).
    asc_deg = asc_lon % 30
    
    return normalize((arudha_sign_idx * 30) + asc_deg)

def calculate_upapada(asc_lon, planets):
    """
    Upapada (UL) is the Arudha of the 12th House.
    Special rule: Use Moon degree? Or Lagna degree?
    Reference JH uses Moon Degree? Or maybe UL calculation is identical to A12.
    Let's stick to A12 first.
    """
    return calculate_arudha(12, asc_lon, planets)

def all_arudhas(asc_lon, planets):
    res = {}
    for i in range(1, 13):
        label = "AL" if i == 1 else f"A{i}"
        res[label] = calculate_arudha(i, asc_lon, planets)
    
    res["UL"] = calculate_upapada(asc_lon, planets)
    return res
