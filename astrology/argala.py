
# Jaimini Argala & Virodhargala Calculation
from astrology.constants import PLANETS_LIST

def calculate_argala(house_planet_map, sign_idx, ketu_sign_idx=None):
    """
    Calculates Argala and Virodhargala for a specific sign.
    
    Args:
        house_planet_map (dict): {SignIndex: [Planets]}
        sign_idx (int): The sign/house being examined.
        ketu_sign_idx (int, optional): Sign where Ketu is placed. 
                                       Used to trigger Reverse counting exception.
                                       
    Returns:
        dict: {
            "Argala": {House: [Planets]}, # e.g. {2: ['Sun'], 4: ['Jup']}
            "Virodhargala": {House: [Planets]}, # e.g. {12: ['Sat'], 10: []}
            "Net_Argala": [List of Planets providing unobstructed Argala]
        }
    """
    
    # Determine Counting Direction
    # "If the sign is occupied by Ketu... reckoning is reverse."
    # Wait, Argala ON a sign occupied by Ketu?
    # Or Argala OF Ketu?
    # "Argala from a sign occupied by Ketu... reckoning is reverse".
    # Usually means if we are checking Argala FOR a sign that has Ketu, we check reverse positions.
    is_reverse = False
    occupants = house_planet_map.get(sign_idx, [])
    if "Ketu" in occupants:
        is_reverse = True
        
    # Pairs (Argala source vs Virodha source)
    # Standard: 2 vs 12, 4 vs 10, 11 vs 3. (Secondary 5 vs 9).
    pairs = [
        (2, 12),
        (4, 10),
        (11, 3),
        (5, 9)
    ]
    
    results = {
        "Argala": {},
        "Virodhargala": {},
        "Net_Argala": []
    }
    
    for arg_h, vir_h in pairs:
        # Determine actual absolute sign indices
        if is_reverse:
            # Swap roles? "Houses that usually cause Argala will cause Virodha".
            # So 2 becomes Virodha pos? And 12 becomes Argala pos?
            # Or do we just count backwards to find 2?
            # Reverse Reckoning:
            # 2nd house backwards is 12th house forward.
            # 12th house backwards is 2nd house forward.
            # So effectively, Argala sources are 12, 10, 3, 9.
            # Virodha sources are 2, 4, 11, 5.
            
            # Let's compute indices based on Reverse direction
            # "2nd House" in reverse is index - 1. (Index + 11) % 12.
            # "12th House" in reverse is index + 1. (Index + 1) % 12.
            
            # Argala Source Position
            # A2 reversed is P12 (Sign + 11) % 12 ? No, A2 Backwards is Sign-1 (P12).
            # A4 reversed is Sign-3 (P10).
            # A11 reversed is Sign-10 (P3).
            # A5 reversed is Sign-4 (P9).
            
            # So we check P12, P10, P3, P9 for Argala.
            # And P2, P4, P11, P5 for Virodha.
            
            eff_arg_src = (sign_idx - (arg_h - 1) + 12) % 12
            eff_vir_src = (sign_idx - (vir_h - 1) + 12) % 12
            
        else:
            # Normal Forward
            eff_arg_src = (sign_idx + (arg_h - 1)) % 12
            eff_vir_src = (sign_idx + (vir_h - 1)) % 12
            
        # Get Planets
        arg_planets = house_planet_map.get(eff_arg_src, [])
        vir_planets = house_planet_map.get(eff_vir_src, [])
        
        if arg_planets:
            results["Argala"][arg_h] = arg_planets # Key is relative house (e.g. 2)
            
        if vir_planets:
            results["Virodhargala"][vir_h] = vir_planets
            
        # Net Check
        # If Num(Arg) > Num(Vir), Argala stands (maybe reduced).
        # If Num(Vir) >= Num(Arg), Argala is blocked (Virodha prevails).
        if len(arg_planets) > len(vir_planets):
            # Pass all argala planets? Or just surplus?
            # Usually the planets themselves give effects.
            results["Net_Argala"].extend(arg_planets)
            
    return results
