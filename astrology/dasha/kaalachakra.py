from astrology.constants import ZODIAC_SIGNS
from astrology.constants import ZODIAC_SIGNS
import math

# -----------------------------------------------------------------------------
# CONSTANTS & CONFIGURATION
# -----------------------------------------------------------------------------

# Dasha Years for each Sign
# Ar(7), Ta(16), Ge(9), Ca(21), Le(5), Vi(9), Li(16), Sc(7), Sa(10), Cp(4), Aq(4), Pi(10)
SIGN_DASHA_YEARS = {
    0: 7,   # Aries (Mars)
    1: 16,  # Taurus (Ven)
    2: 9,   # Gemini (Mer)
    3: 21,  # Cancer (Mon)
    4: 5,   # Leo (Sun)
    5: 9,   # Virgo (Mer)
    6: 16,  # Libra (Ven)
    7: 7,   # Scorpio (Mars)
    8: 10,  # Sag (Jup)
    9: 4,   # Cap (Sat)
    10: 4,  # Aqu (Sat)
    11: 10  # Pis (Jup)
}

# Nakshatra Classification (0-indexed 0=Ashwini ... 26=Revati)
SAVYA_NAKSHATRAS = [
    0, 1, 2,       # Ashwini, Bharani, Krittika
    6, 7, 8,       # Punarvasu, Pushya, Ashlesha
    12, 13, 14,    # Hasta, Chitra, Swati
    18, 19, 20,    # Moola, P.Ashada, U.Ashada
    24, 25, 26     # P.Bhadra, U.Bhadra, Revati
]

APSAVYA_NAKSHATRAS = [
    3, 4, 5,       # Rohini, Mrigashira, Ardra
    9, 10, 11,     # Magha, P.Phalguni, U.Phalguni
    15, 16, 17,    # Vishakha, Anuradha, Jyeshtha
    21, 22, 23     # Shravana, Dhanishta, Shatabhisha
]

# -----------------------------------------------------------------------------
# SEQUENCES (PADAKRAMA)
# Signs are 0-indexed (0=Aries...11=Pisces)
# -----------------------------------------------------------------------------

# Savya Sequences (Padas 1, 2, 3, 4)
# Source: BPHS / Standard Charts
SAVYA_SEQUENCES = {
    1: [0, 1, 2, 3, 4, 5, 6, 7, 8],            # P1: Ari -> Sag (Deha:Ari, Jeeva:Sag)
    2: [9, 10, 11, 7, 6, 5, 3, 4, 2],          # P2: Cap -> Gem (Jumps: Pis->Sco(L), Vir->Can(L/R?))
    3: [1, 0, 11, 10, 9, 8, 0, 1, 2],          # P3: Tau -> Gem (Jumps: Sag->Ari(L))
    4: [3, 4, 5, 6, 7, 8, 9, 10, 11]           # P4: Can -> Pis
}

# Apsavya Sequences (Padas 1, 2, 3, 4) roughly reverse of Savya groups?
# Specific mapping for Apsavya Padas (which map to Sc, Li, Vi, Ca usually?)
# Standard Apsavya Cycle orders:
# Apsavya Pada 1 (Scorpio Navamsa equivalent?): Reverse of Savya P1? 
# Actually, Apsavya P1 follows the path: Sag, Sco, Lib, Vir, Leo, Can, Gem, Tau, Ari. (Reverse of Savya P1)
# Checking BPHS Apsavya definitons:
# "For Rohini... the order is reversed."
# So:
# Ap P1 (matches Savya P1 type Reverse?): Sag -> Ari
# Ap P2 (matches Savya P2 type Reverse?): Gem -> Cap
# Ap P3 (matches Savya P3 type Reverse?): Gem -> Tau
# Ap P4 (matches Savya P4 type Reverse?): Pis -> Can
APSAVYA_SEQUENCES = {
    1: [8, 7, 6, 5, 4, 3, 2, 1, 0],            # P1: Sag -> Ari (Reverse Savya 1)
    2: [2, 4, 3, 5, 6, 7, 11, 10, 9],          # P2: Gem -> Cap (Reverse Savya 2)
    3: [2, 1, 0, 8, 9, 10, 11, 0, 1],          # P3: Gem -> Tau (Reverse Savya 3)
    4: [11, 10, 9, 8, 7, 6, 5, 4, 3]           # P4: Pis -> Can (Reverse Savya 4)
}

# -----------------------------------------------------------------------------
# GATI DETECTION
# -----------------------------------------------------------------------------
def detect_gati(prev_sign, curr_sign):
    if prev_sign is None: return None
    
    diff = (curr_sign - prev_sign) % 12
    # Forward or Backward jumps
    
    # Mandooki (Frog): Jump of 1 sign (Skip 1). e.g. 0->2 (+2) or 2->0 (-2 -> +10)
    # Markati (Monkey): Backward 1? (Usually retrograde step). Or Jump back?
    # Simhavalokana (Lion): Trinal (5th or 9th). +/- 4 signs (Trine aspect).
    
    # Calculating distance
    # Standard Gati Definitions in KCD:
    # 1. Mandooki: 6->8 (Vir->Sco), 3->5 (Can->Vir is normal? No, Can->Leo->Vir).
    # Mandooki is "Leap over one sign".
    
    abs_diff = abs(curr_sign - prev_sign)
    is_adjacent_fwd = (curr_sign == (prev_sign + 1) % 12)
    is_adjacent_bwd = (curr_sign == (prev_sign - 1) % 12)
    
    if is_adjacent_fwd or is_adjacent_bwd:
        return "Normal"
        
    # Check Trinals (Lion)
    # Trikona: 1, 5, 9 relation. Distance = 4 signs (e.g. 0 to 4 is Leo, 0 to 8 is Sag).
    # Actually Lion's Look is usually Pis -> Sco (11->7, diff -4) or Sag -> Ari (8->0, diff +4)
    if diff == 4 or diff == 8:
        return "Simhavalokana (Lion)"
        
    # Check Mandooki (Frog)
    # Skipping one sign. e.g. Vir(5) -> Can(3). Diff -2.
    # Leo(4) -> Gem(2). Diff -2.
    if diff == 2 or diff == 10:
        return "Mandooki (Frog)"
        
    # Check Markati (Monkey)
    # Often very specific contexts, but usually "Backward adjacent" or such.
    # For coding simplicity, if it's not Lion or Frog, and not adjacent, label 'Irregular' or special.
    return "Markati/Irregular"

# -----------------------------------------------------------------------------
# CORE ENGINE
# -----------------------------------------------------------------------------

def calculate_kaala_chakra_dasha(moon_lon):
    """
    Calculates the Kaala Chakra Dasha for a given Moon longitude.
    """
    # Calculate Nakshatra Index and Pada locally
    # 0-360 degrees. Each Nakshatra = 13 deg 20 min = 800 minutes of arc.
    total_minutes = moon_lon * 60
    nak_idx = int(total_minutes // 800) % 27
    
    # Each Pada = 3 deg 20 min = 200 minutes of arc.
    # Remainder from Nakshatra start
    minutes_in_nak = total_minutes % 800
    pada = int(minutes_in_nak // 200) + 1

    # get_nakshatra_padms returns 1-based pada (1,2,3,4)
    # and 0-based nak_idx (0..26)
    
    is_savya = nak_idx in SAVYA_NAKSHATRAS
    
    sequence = []
    if is_savya:
        cycle_type = "Savya"
        sequence = SAVYA_SEQUENCES.get(pada, [])
        # Deha/Jeeva
        deha_sign = sequence[0]
        jeeva_sign = sequence[-1]
    else:
        cycle_type = "Apsavya"
        sequence = APSAVYA_SEQUENCES.get(pada, [])
        # In Apsavya, often Jeeva is First, Deha is Last?
        # "Jiva Rashi (Starting Sign): Dhanu... Deha Rashi (Ending): Karka" (Research)
        # So Start = Jeeva, End = Deha.
        jeeva_sign = sequence[0]
        deha_sign = sequence[-1]
        
    # -------------------------------------------------------------------------
    # BALANCE CALCULATION
    # -------------------------------------------------------------------------
    # BPHS: Balance is fraction of the FIRST Dasha period.
    # "The start of the dasha is determined by the expired/unexpired portion of the Nakshatra Pada."
    
    # 1. Total Span of Nakshatra Pada = 3 deg 20 min = 200 minutes.
    # 2. Find elapsed longitude in the Pada.
    #    Nak span = 13d 20m. Pada span = 3d 20m.
    #    Moon lon % (3.333...) ? 
    
    nak_start = nak_idx * (360/27.0)
    pada_start = nak_start + (pada - 1) * (360/27.0/4.0)
    
    elapsed_in_pada = moon_lon - pada_start
    pada_span = 360/27.0/4.0 # 3.3333 deg
    
    fraction_elapsed = elapsed_in_pada / pada_span
    fraction_remaining = 1.0 - fraction_elapsed
    
    # First sign in sequence
    first_sign = sequence[0]
    first_dasha_years = SIGN_DASHA_YEARS[first_sign]
    
    # Savya: Balance is proportional to Remaining part? (Normal forward)
    # Apsavya: Balance is proportional to Elapsed part? (Reverse reckoning?)
    # BPHS Rule: 
    # "In Savya, the portion remaining is the balance."
    # "In Apasavya, the portion elapsed is the balance?" (or vice versa due to reverse motion?)
    # Usually: "Balance of Dasha is calculated from the Unexpired portion" is the universal rule for Dashas.
    # BUT since Apsavya is "Reverse", the "Unexpired" in the sky (moving forward) might correspond to "Expired" in the reverse cycle.
    # Let's stick to Standard: Balance = Years * Fraction_Remaining (for Savya).
    # For Apsavya, if sequences are reversed, calculate Balance based on Fraction_Elapsed?
    # Let's use Fraction_Remaining for both as standard default unless specific contradiction found.
    # (Checking logic: If Moon is at end of Pada in Apsavya, it should be at end of Cycle? No, Apsavya reverses signs, but Moon still moves Fwd).
    # If cycle is Reverse, then End of Pada = Start of Cycle? 
    # Yes, typically Apsavya starts from end. So End of Pada = Start of Dasha 1.
    # So if Moon is at 0% of Pada, full balance? Or 0 balance?
    # If Moon is at 0% of Pada (Start), and cycle is Reverse (End->Start), then we are at the "End" of the cycle effectively?
    # Let's adhere to: Balance = Years * Fraction_Remaining (Savya).
    # Balance = Years * Fraction_Elapsed (Apsavya).
    
    if is_savya:
        balance_years = first_dasha_years * fraction_remaining
    else:
        balance_years = first_dasha_years * fraction_elapsed
        
    # -------------------------------------------------------------------------
    # GENERATE DASHA PERIODS
    # -------------------------------------------------------------------------
    dashas = []
    
    # We repeat the sequence to cover reasonable lifespan (e.g. 100+ years)
    # One cycle might be short (e.g. sum of P1 years). 
    # Cycle Years = Sum of signs in sequence.
    # Sequence 1 Sum: 7+16+9+21+5+9+16+7+10 = 100 Years. (Ari to Sag)
    # Sequence 2 Sum: 4+4+10+7+16+9+21+5+9 = 85 Years.
    # Repeat sequence if needed.
    
    running_sequence = sequence * 3 # 3 cycles is enough
    
    current_start_age = 0.0
    
    for i, sign_idx in enumerate(running_sequence):
        # Calculate Duration
        full_duration = SIGN_DASHA_YEARS[sign_idx]
        
        # Apply Balance to first item
        if i == 0:
            duration = balance_years
        else:
            duration = full_duration
            
        end_age = current_start_age + duration
        
        # Determine Gati
        gati = "Normal"
        if i > 0:
            prev = running_sequence[i-1]
            gati = detect_gati(prev, sign_idx)
            
        # Add to list
        dashas.append({
            "sign": ZODIAC_SIGNS[sign_idx],
            "sign_id": sign_idx,
            "duration": duration,
            "start_age": current_start_age,
            "end_age": end_age,
            "gati": gati
        })
        
        current_start_age = end_age
        
        if current_start_age > 120:
            break
            
    return {
        "type": cycle_type,
        "nakshatra_pada": pada,
        "deha_sign": ZODIAC_SIGNS[deha_sign],
        "jeeva_sign": ZODIAC_SIGNS[jeeva_sign],
        "dashas": dashas
    }
