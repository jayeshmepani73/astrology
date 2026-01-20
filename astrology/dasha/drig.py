
# Drig Dasha (Aspect Dasha) Implementation
# Based on Trikuta Padakrama / Rangacharya Method.
# Sequence:
# Group 1: 9th House and signs aspected by it.
# Group 2: 10th House and signs aspected by it.
# Group 3: 11th House and signs aspected by it.
# Aspects: Jaimini Rashi Drishti.

from astrology.dasha.narayana import get_dasha_period
from astrology.constants import MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS

def get_rashi_aspects(sign_idx):
    """
    Returns list of signs aspected by the given sign (Jaimini Rashi Drishti).
    Rules:
    - Movable aspects Fixed (except adjacent).
    - Fixed aspects Movable (except adjacent).
    - Dual aspects Dual (except adjacent? No, Dual aspects other 3 Duals).
    """
    aspects = []
    
    if sign_idx in MOVABLE_SIGNS:
        # Aspects Fixed signs (Indices 1, 4, 7, 10)
        # Except adjacent (Sign+1 or Sign-1? Fixed is usually adjacent 2nd).
        # Movable (0, 3, 6, 9). Fixed (1, 4, 7, 10).
        # Ar(0) adjacent to Ta(1) which is Fixed.
        # So Ar aspects Le(4), Sc(7), Aq(10).
        # Generalized: Fixed List minus (Sign + 1).
        for f in FIXED_SIGNS:
            if f == (sign_idx + 1) % 12: continue
            if f == (sign_idx - 1 + 12) % 12: continue # Just in case
            aspects.append(f)
            
    elif sign_idx in FIXED_SIGNS:
        # Aspects Movable signs
        # Except adjacent (Sign-1).
        # Ta(1) adjacent to Ar(0).
        # So Ta aspects Cn(3), Li(6), Cp(9).
        for m in MOVABLE_SIGNS:
            if m == (sign_idx - 1 + 12) % 12: continue # Previous sign is movable
            if m == (sign_idx + 1) % 12: continue
            aspects.append(m)
            
    elif sign_idx in DUAL_SIGNS:
        # Aspects other Dual signs.
        # Ge(2), Vi(5), Sg(8), Pi(11).
        # Ge aspects Vi, Sg, Pi.
        # Vi aspects Ge, Sg, Pi.
        # Sg aspects Ge, Vi, Pi.
        # Pi aspects Ge, Vi, Sg.
        # But are any excluded?
        # Usually Ge aspects Vi, Sg, Pi. (Frontal/Face-to-Face?)
        # Standard: All other 3 Duals.
        for d in DUAL_SIGNS:
            if d == sign_idx: continue
            aspects.append(d)
            
    # Sort aspects? Jaimini count direction often applies.
    # But usually just "Sign, then Aspects".
    # Sequence of aspects: Zodiacal or Reverse?
    # Usual practice: Zodiacal order.
    aspects.sort()
    return aspects

def calculate_drig_dasha(asc_sign, planet_positions):
    """
    Calculates Drig Dasha sequence and timing.
    """
    # 1. Identify Houses 9, 10, 11 from Lagna
    seeds = [
        (asc_sign + 8) % 12, # 9th
        (asc_sign + 9) % 12, # 10th
        (asc_sign + 10) % 12 # 11th
    ]
    
    dashas = []
    total_age = 0
    
    for root in seeds:
        # Group Sequence: Root, then Aspects
        group = [root] + get_rashi_aspects(root)
        
        # Calculate for each
        for sign in group:
            # Duration: Same as Narayana/Chara (Count to Lord - 1)
            # Some say Drig Dasha uses different counting, but usually Chara method is fallback.
            # We use imported calculate_dasha_period logic (Count to Lord +/- Exalt/Debil).
            years = get_dasha_period(sign, planet_positions)
            
            entry = {
                "sign": sign,
                "duration": years,
                "start_age": total_age,
                "end_age": total_age + years
            }
            dashas.append(entry)
            total_age += years
            
    return dashas
