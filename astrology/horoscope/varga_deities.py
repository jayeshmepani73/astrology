
"""
Calculation of Deities for Shodashavarga (BPHS Ch. 6)
"""

from astrology.constants import VARGA_DEITIES, ODD_SIGNS
from astrology.horoscope.divisional import divisional

def get_varga_deity(varga_num, lon):
    """
    Returns the presiding deity for a given longitude in a specific Varga.
    """
    # 1. Get Varga Part/Index
    # Logic depends on Varga.
    # D2: Part 1 or 2.
    # D3: 1, 2, 3.
    # ...
    # We can infer part index from longitude.
    
    deg = lon % 30
    sign_idx = int(lon / 30)
    is_odd = sign_idx in ODD_SIGNS
    
    deities = VARGA_DEITIES.get(f"D{varga_num}")
    if not deities:
        return "Unknown"
        
    num_deities = len(deities)
    
    # Generic Part Calculation (0 to N-1)
    # Most vargas cycle through the deity list.
    
    # Specific Rules (BPHS Ch 6)
    
    if varga_num == 2: # Hora
        # Odd: Deva(0), Pitri(1). Even: Pitri(0), Deva(1). 
        # (Assuming list is [Deva, Pitri])
        part = 0 if deg < 15 else 1
        if not is_odd: # Even
            part = 1 - part # Swap
        return deities[part]
        
    elif varga_num == 3: # Drekkana
        # 1, 2, 3 (Narada, Agastya, Durvasa)
        # Always same order? Yes.
        part = int(deg / 10)
        return deities[part]

    elif varga_num == 4: # Chaturthamsa
        # 12 Deities cycling through parts.
        # Part index in the Zodiac (0..47)
        # Each sign has 4 parts.
        # Abs Part = (sign_idx * 4) + int(deg / 7.5)
        # Deity = Abs Part % 12
        part_in_sign = int(deg / 7.5)
        abs_part = (sign_idx * 4) + part_in_sign
        return deities[abs_part % 12]
        
    elif varga_num == 7: # Saptamsa
        # Odd: Direct. Even: Reverse.
        # BPHS Ch 6 V 16-17: In even rasis, count starts from Suddha Jala backwards.
        part = int(deg / (30/7))
        if not is_odd:
            part = 6 - part # Reverse of 7 deities (idx 0..6)
        return deities[part]
        
    elif varga_num == 9: # Navamsa
        # Deva, Manushya, Rakshasa.
        # Pattern: D, M, R, D, M, R...
        # 9 parts.
        part = int(deg / (30/9))
        idx = part % 3
        return deities[idx]
        
    elif varga_num == 10: # Dasamsa
        # Odd: Indra... Even: Indra...?
        # BPHS: "In Odd signs... Indra, Agni...". "In Even signs... ???"
        # Often: Odd (Direct), Even (Reverse from last? or Displacement?)
        # For Dasamsa, deities are Digpalas.
        # Odd: Indra(0)..Ananta(9).
        # Even: Ananta(0)..Indra(9) (Reverse).
        part = int(deg / 3)
        if not is_odd:
            part = 9 - part
        return deities[part]
        
    elif varga_num == 12: # Dwadashamsa
        # Ganesha, Ashvini, Yama, Sarpa. (Cycle of 4).
        # 12 parts.
        part = int(deg / 2.5)
        idx = part % 4
        return deities[idx]
        
    elif varga_num == 16: # Shodasamsa
        # Brahma, Vishnu, Shiva, Surya. (Cycle of 4).
        # Odd: Direct. Even: Reverse.
        part = int(deg / (30/16))
        idx = part % 4
        if not is_odd:
            # Reverse logic for cycle of 4?
            # Or Reverse the whole 16?
            # BPHS: "In even rasis, the lords are ... in reverse order."
            # So part 0 -> Surya(3), part 1 -> Shiva(2)...
            idx = 3 - idx
        return deities[idx]
        
    elif varga_num == 20: # Vimsamsa
        # Kali, Gauri... (Cycle of ?)
        # BPHS Lists 40 deities or 20? 
        # "The presiding deities... are Kali, Gauri, Jaya, Lakshmi..."
        # If list has 4, it cycles.
        part = int(deg / 1.5)
        idx = part % len(deities)
        return deities[idx]
        
    elif varga_num == 24: # Chaturvimsamsa
        # 12 Deities list? Skanda... Bhima.
        # 24 parts.
        # Odd: Direct (1..12, 1..12?) No, usually 12 unique, repeating?
        # "The lords are Skanda... Bhima (12). These are for Odd signs."
        # "For Even signs, they are reverse?" Or "From Bhima to Skanda?"
        # BPHS says "The lords are... (12 names). In an odd rasi these repeat twice?"
        # Actually usually it is 12x2 = 24 unique names OR 12 names cycle.
        # Our constant has 12.
        # Let's Cycle.
        part = int(deg / 1.25)
        idx = part % 12
        if not is_odd:
            # Even: Reverse?
            # Standard rule for high vargas: Even signs often reverse.
            idx = 11 - idx
        return deities[idx]
        
    elif varga_num == 27: # Bhamsa
        # 27 Deities.
        part = int(deg / (30/27))
        if not is_odd:
            part = 26 - part
        return deities[part]
        
    elif varga_num == 30: # Trimsamsa
        # 5 Elements/Deities.
        # Ranges are unequal!
        # Odd: 0-5 Mars(Agni), 5-10 Sat(Vayu), 10-18 Jup(Indra), 18-25 Mer(Kubera), 25-30 Ven(Isana).
        # Even: 0-5 Ven, 5-12 Mer, 12-20 Jup, 20-25 Sat, 25-30 Mars.
        # Note: Values in CONSTANTS are [Agni, Vayu, Indra, Kubera, Isana].
        # Odd Map: Agni, Vayu, Indra, Kubera, Isana.
        # Even Map: Isana, Kubera, Indra, Vayu, Agni. (Reverse?)
        # Let's map explicitly.
        
        if is_odd:
            if deg < 5: return deities[0] # Agni
            elif deg < 10: return deities[1] # Vayu
            elif deg < 18: return deities[2] # Indra
            elif deg < 25: return deities[3] # Kubera
            else: return deities[4] # Isana
        else:
            # Even: Ven(Isana), Mer(Kubera), Jup(Indra), Sat(Vayu), Mar(Agni)?
            # Wait, Venus is Isana? usually Water?
            # BPHS: "Venus rules the last 5 deg of Odd". Last is Isana.
            # "Venus rules first 5 deg of Even". So Isana?
            # Yes, standard reversal.
            if deg < 5: return deities[4] # Isana
            elif deg < 12: return deities[3] # Kubera
            elif deg < 20: return deities[2] # Indra
            elif deg < 25: return deities[1] # Vayu
            else: return deities[0] # Agni
            
    elif varga_num == 40: # Khavedamsa
        # Vishnu, Chandra.
        # Odd: Vishnu(0), Chandra(1)...
        # Even: Chandra(0), Vishnu(1)...
        part = int(deg / (30/40))
        idx = part % 2
        if not is_odd:
            idx = 1 - idx
        return deities[idx]
        
    elif varga_num == 45: # Akshavedamsa
        # Brahma, Shiva, Vishnu.
        # Movable: B, S, V. Fixed: S, V, B. Dual: V, B, S.
        # This depends on Sign Type (Movable/Fixed/Dual), NOT Odd/Even.
        from astrology.constants import MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS
        part = int(deg / (30/45))
        
        if sign_idx in MOVABLE_SIGNS:
            offset = 0
        elif sign_idx in FIXED_SIGNS:
            offset = 1
        else:
            offset = 2
            
        idx = (part + offset) % 3
        return deities[idx]
        
    elif varga_num == 60: # Shashtyamsa
        # 60 Deities.
        # Odd: Direct. Even: Reverse.
        part = int(deg * 2) # 0..59
        if not is_odd:
            part = 59 - part
        return deities[part]
        
    return "Unknown"

def calculate_all_varga_deities(planets, asc_lon):
    """
    Returns a report of deities for all planets in all 16 vargas.
    """
    vargas = [1, 2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 40, 45, 60]
    # Note: D1 deity? Not standard. Start from D2.
    vargas = [v for v in vargas if v != 1]
    
    report = {}
    
    # Planets + Ascendant
    bodies = list(planets.items()) + [("Ascendant", asc_lon)]
    
    for p, lon in bodies:
        p_deities = {}
        for v in vargas:
            d = get_varga_deity(v, lon)
            p_deities[f"D{v}"] = d
        report[p] = p_deities
        
    return report
