def division_harmonic(lon, n):
    """Generic harmonic division (used if no specific rule exists)."""
    # (Lon * n) % 360
    # D-Sign = int((lon * n) / 30) % 12
    # Not strictly correct for all Parashara charts, but a fallback.
    # Actually, simplistic harmonic is (N * Lon) % 360.
    # But usually we want:
    # Sign = int(Lon / (30/N)) ...
    # Let's assume standard Cyclical if not specified.
    sign = int(lon / 30)
    deg = lon % 30
    part = int(deg / (30.0/n))
    
    # Generic continuous counting (like D12? 1,2,3...)
    d_sign = (sign + part) % 12
    d_deg = (deg % (30.0/n)) * n
    return d_sign, d_deg

def d1_rasi(lon):
    return int(lon / 30), lon % 30

def d2_hora(lon):
    # Parashara D2: Can/Leo based on Odd/Even
    # Odd Sign: 0-15 Sun (Leo), 15-30 Moon (Can) -> Wait.
    # BPHS: Odd: 1st Hora=Sun (Leo), 2nd=Moon (Can).
    # Even: 1st Hora=Moon (Can), 2nd=Sun (Leo).
    # Sun=Leo(4), Moon=Cancer(3).
    s = int(lon / 30)
    d = lon % 30
    is_odd = (s % 2 == 0) # 0=Aries(Odd), 1=Tau(Even)
    is_first_hora = (d < 15)
    
    if is_odd:
        ds = 4 if is_first_hora else 3
    else:
        ds = 3 if is_first_hora else 4
        
    return ds, (d * 2) % 30 # Deg * 2

def d3_drekkana(lon):
    # 1, 5, 9 Rule.
    # 0-10: Same sign
    # 10-20: 5th from it
    # 20-30: 9th from it
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 10) # 0, 1, 2
    
    if part == 0: ds = s
    elif part == 1: ds = (s + 4) % 12
    else: ds = (s + 8) % 12
    
    return ds, (d * 3) % 30

def d4_chaturthamsa(lon):
    # 1, 4, 7, 10 Rule.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 7.5) # 0,1,2,3
    
    # Add (part * 3) signs?
    # 1st part: Sign + 0
    # 2nd part: Sign + 3
    # 3rd part: Sign + 6
    # 4th part: Sign + 9
    ds = (s + (part * 3)) % 12
    return ds, (d * 4) % 30

def d7_saptamsa(lon):
    # Odd: Count from Sign. Even: Count from 7th.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30/7.0)) # 0..6
    
    is_odd = (s % 2 == 0)
    start = s if is_odd else (s + 6) % 12
    
    ds = (start + part) % 12
    return ds, (d * 7) % 30

def d9_navamsa(lon):
    # Std: Moveable=1, Fixed=9, Dual=5
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30/9.0)) # 0..8
    
    # Sign types (0-based)
    # Movable: 0(Ar), 3(Cn), 6(Li), 9(Cp)
    # Fixed: 1(Ta), 4(Le), 7(Sc), 10(Aq)
    # Dual: 2(Ge), 5(Vi), 8(Sg), 11(Pi)
    
    rem = s % 4
    # Rem 0 -> Movable (Start from Sign itself)
    # Rem 1 -> Fixed (Start from 9th aka Sign+8)
    # Rem 2 -> Moveable? No. 
    # Ar(0)=Mov, Ta(1)=Fix, Ge(2)=Dual, Cn(3)=Mov...
    # Sequence: M, F, D, M, F, D... %3 not %4.
    
    rem3 = s % 3
    if rem3 == 0: # Movable (Start = Sign)
        start = s
    elif rem3 == 1: # Fixed (Start = 9th from Sign => Sign+8)
        start = (s + 8) % 12
    else: # Dual (Start = 5th from Sign => Sign+4)
        start = (s + 4) % 12
        
    ds = (start + part) % 12
    return ds, (d * 9) % 30

def d10_dasamsa(lon):
    # Odd: Sign. Even: 9th from Sign.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 3.0) # 0..9
    
    is_odd = (s % 2 == 0)
    start = s if is_odd else (s + 8) % 12
    
    ds = (start + part) % 12
    return ds, (d * 10) % 30

def d12_dwadasamsa(lon):
    # Count from Sign (Continuous)
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 2.5) # 0..11
    
    ds = (s + part) % 12
    return ds, (d * 12) % 30

def d16_shodasamsa(lon):
    # Movable: From Aries(0). Fixed: Leo(4). Dual: Sag(8).
    # This is "Brahma" method often used.
    # Check: "From Movable starts from Aries, Fixed from Leo, Dual from Sag."
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30/16.0))
    
    rem3 = s % 3
    if rem3 == 0: start = 0 # Aries
    elif rem3 == 1: start = 4 # Leo
    else: start = 8 # Sag
    
    # 16 parts cycling 12 signs? 
    # Usually: Start + Part.
    ds = (start + part) % 12
    return ds, (d * 16) % 30

def d20_vimsamsa(lon):
    # Movable: From Aries. Fixed: From Sag. Dual: From Leo. (Or similar).
    # BPHS: Movable->Aries. Fixed->Sagittarius. Dual->Leo.
    # Note: Fixed/Dual swap compared to D16 logic usually.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 1.5) # 0..19
    
    rem3 = s % 3
    if rem3 == 0: start = 0 # Mov->Ar
    elif rem3 == 1: start = 8 # Fix->Sag
    else: start = 4 # Dual->Leo
    
    ds = (start + part) % 12
    return ds, (d * 20) % 30

def d24_siddhamsa(lon):
    # Odd: Leo. Even: Cancer.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 1.25) # 0..23
    
    is_odd = (s % 2 == 0)
    start = 4 if is_odd else 3 # Leo(4) vs Cn(3)
    
    ds = (start + part) % 12
    return ds, (d * 24) % 30

def d27_nakshatramsa(lon):
    # 1, 4, 7, 10 logic like D4? Or specific like Nakshatra names?
    # BPHS: "Like Nakshatras".
    # Often calculated as: Determine Nakshatra. Each Nakshatra mapped to a sign?
    # Or: 1, 4, 7, 10 cycle applied to the 27 parts?
    # Common algo: Like Saptamsa but cycle 1,4,7,10? No.
    # BPHS: Fiery (Ar,Le,Sg) start Ar. Earthy (Ta,Vi,Cp) start Cn. Airy(Ge,Li,Aq) Li. Watery(Cn,Sc,Pi) Cp.
    # 1(Fi) -> Ar(0). 2(Ea) -> Cn(3). 3(Ai) -> Li(6). 4(Wa) -> Cp(9).
    # Then count continuous?
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30/27.0)) # 0..26
    
    element = s % 4 # 0=Fi, 1=Ea, 2=Ai, 3=Wa
    if element == 0: start = 0
    elif element == 1: start = 3
    elif element == 2: start = 6
    else: start = 9
    
    ds = (start + part) % 12
    return ds, (deg_from_dec(d * 27)) # Helper needed?
    
def deg_from_dec(val): return val % 30

def d30_trimsamsa(lon):
    # Degrees: 
    # Odd: 0-5 Mars(0), 5-10 Sat(10), 10-18 Jup(8), 18-25 Mer(2), 25-30 Ven(1)
    # Even: 0-5 Ven(1), 5-12 Mer(2), 12-20 Jup(8), 20-25 Sat(10), 25-30 Mars(0)
    # Note: Even order reversed/different spans.
    s = int(lon / 30)
    d = lon % 30
    is_odd = (s % 2 == 0)
    
    if is_odd:
        if d < 5: ds = 0 # Ar
        elif d < 10: ds = 10 # Aq
        elif d < 18: ds = 8 # Sg
        elif d < 25: ds = 2 # Ge
        else: ds = 6 # Li (Venus? Odd signs usually Gem/Lib? Or Tau/Lib?)
        # BPHS Odd: 5=Ar, 5=Aq, 8=Sg, 7=Ge, 5=Li.
        # Mars(Ar), Saturn(Aq), Jupiter(Sg), Mercury(Ge), Venus(Li).
    else:
        # Even: 5=Ta, 7=Vi, 8=Pi, 5=Cp, 5=Sc.
        # Ven(Ta), Mer(Vi), Jup(Pi), Sat(Cp), Mar(Sc).
        if d < 5: ds = 1 # Ta
        elif d < 12: ds = 5 # Vi
        elif d < 20: ds = 11 # Pi
        elif d < 25: ds = 9 # Cp
        else: ds = 7 # Sc
        
    return ds, 0.0 # Degree usually not significant or just center

def d40_khavedamsa(lon):
    # Odd: Ar. Even: Li.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30/40.0))
    is_odd = (s % 2 == 0)
    start = 0 if is_odd else 6
    ds = (start + part) % 12
    return ds, (d * 40) % 30

def d45_akshavedamsa(lon):
    # Movable: Ar. Fixed: Le. Dual: Sg.
    # Like D16/D20?
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30/45.0))
    rem3 = s % 3
    if rem3 == 0: start = 0
    elif rem3 == 1: start = 4
    else: start = 8
    ds = (start + part) % 12
    return ds, (d * 45) % 30

def d60_shashtyamsa(lon):
    # Ignore Rashi, count parts from 0?
    # BPHS: "Ignore Sign".
    # Just (Lon / 0.5) % 12 ?
    # Wait, usually D60 is calculated by (Sign * 60 + Part) % 12?
    # Parashara: "To calculate D60, take the longitude... multiply by 2 (degrees)..."
    # Actually most software just treats it as continuous zodiac from Aries?
    # Or: "In Odd signs count from Aries, Even from ..."
    # Common Method: Count from Sign itself (D12 style)? No.
    # BPHS: "Ignore the Rasi".
    # Meaning: Part 1 = Aries, Part 2 = Taurus...
    # D = (TotalDegrees / 0.5) % 12.
    total_deg = (int(lon/30)*30) + (lon%30)
    part = int((lon % 30) * 2) # 0..59
    ds = (int(total_deg * 2) + part) % 12 # Maybe?
    # Let's use: "Current Sign + Part" (Continuous)?
    # Standard: (Sign * 30 + Deg) * 2 => Total half-degrees.
    # Map each half-degree to a sign in 1..12 cycle?
    # Yes.
    total_half_degs = int(lon * 2)
    ds = total_half_degs % 12
    return ds, (lon * 60) % 30 
    # Note: D60 deities are more important, but user wants Chart.

# Map dispatch
DISPATCH = {
    1: d1_rasi, 2: d2_hora, 3: d3_drekkana, 4: d4_chaturthamsa, 7: d7_saptamsa,
    9: d9_navamsa, 10: d10_dasamsa, 12: d12_dwadasamsa, 16: d16_shodasamsa,
    20: d20_vimsamsa, 24: d24_siddhamsa, 27: d27_nakshatramsa, 30: d30_trimsamsa,
    40: d40_khavedamsa, 45: d45_akshavedamsa, 60: d60_shashtyamsa
}

def divisional(longitude, n):
    if n in DISPATCH:
        return DISPATCH[n](longitude)
    else:
        # Fallback harmonic
        return division_harmonic(longitude, n)
