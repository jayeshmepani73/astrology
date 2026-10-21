from astrology.zodiac_division import rashi_index, sign_part


def division_harmonic(lon, n):
    """Generic harmonic division (used if no specific rule exists)."""
    # (Lon * n) % 360
    # D-Sign = int((lon * n) / 30) % 12
    # Not strictly correct for all Parashara charts, but a fallback.
    # Actually, simplistic harmonic is (N * Lon) % 360.
    # But usually we want:
    # Sign = int(Lon / (30/N)) ...
    # Let's assume standard Cyclical if not specified.
    sign = rashi_index(lon)
    deg = lon % 30
    part = sign_part(lon, n)

    # Generic continuous counting (like D12? 1,2,3...)
    d_sign = (sign + part) % 12
    d_deg = (deg % (30.0 / n)) * n
    return d_sign, d_deg


def d1_rasi(lon):
    return rashi_index(lon), lon % 30


def d2_hora(lon):
    # Parashara D2: Can/Leo based on Odd/Even
    # Odd Sign: 0-15 Sun (Leo), 15-30 Moon (Can) -> Wait.
    # BPHS: Odd: 1st Hora=Sun (Leo), 2nd=Moon (Can).
    # Even: 1st Hora=Moon (Can), 2nd=Sun (Leo).
    # Sun=Leo(4), Moon=Cancer(3).
    s = int(lon / 30)
    d = lon % 30
    is_odd = s % 2 == 0  # 0=Aries(Odd), 1=Tau(Even)
    is_first_hora = d < 15

    if is_odd:
        ds = 4 if is_first_hora else 3
    else:
        ds = 3 if is_first_hora else 4

    return ds, (d * 2) % 30  # Deg * 2


def d3_drekkana(lon):
    # 1, 5, 9 Rule.
    # 0-10: Same sign
    # 10-20: 5th from it
    # 20-30: 9th from it
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 10)  # 0, 1, 2

    if part == 0:
        ds = s
    elif part == 1:
        ds = (s + 4) % 12
    else:
        ds = (s + 8) % 12

    return ds, (d * 3) % 30


def d4_chaturthamsa(lon):
    # D4: Turyamsa (Destiny, Fortune)
    # Rule (BPHS Ch. 6, Shl. 6-7): 1-4-7-10 Mapping.
    # 1st Part -> Same Sign (1st)
    # 2nd Part -> 4th Sign
    # 3rd Part -> 7th Sign
    # 4th Part -> 10th Sign
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 7.5)  # 0,1,2,3

    # Implements the 1,4,7,10 sequence:
    # 0*3=0 (+0), 1*3=3 (+3), 2*3=6 (+6), 3*3=9 (+9)
    ds = (s + (part * 3)) % 12
    return ds, (d * 4) % 30


def d7_saptamsa(lon):
    # Odd: Count from Sign. Even: Count from 7th.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 7.0))  # 0..6

    is_odd = s % 2 == 0
    start = s if is_odd else (s + 6) % 12

    ds = (start + part) % 12
    return ds, (d * 7) % 30


def d9_navamsa(lon):
    # Std: Moveable=1, Fixed=9, Dual=5
    s = rashi_index(lon)
    d = lon % 30
    part = sign_part(lon, 9)  # 0..8

    # Sign types (0-based)
    # Movable: 0(Ar), 3(Cn), 6(Li), 9(Cp)
    # Fixed: 1(Ta), 4(Le), 7(Sc), 10(Aq)
    # Dual: 2(Ge), 5(Vi), 8(Sg), 11(Pi)

    s % 4
    # Rem 0 -> Movable (Start from Sign itself)
    # Rem 1 -> Fixed (Start from 9th aka Sign+8)
    # Rem 2 -> Moveable? No.
    # Ar(0)=Mov, Ta(1)=Fix, Ge(2)=Dual, Cn(3)=Mov...
    # Sequence: M, F, D, M, F, D... %3 not %4.

    rem3 = s % 3
    if rem3 == 0:  # Movable (Start = Sign)
        start = s
    elif rem3 == 1:  # Fixed (Start = 9th from Sign => Sign+8)
        start = (s + 8) % 12
    else:  # Dual (Start = 5th from Sign => Sign+4)
        start = (s + 4) % 12

    ds = (start + part) % 12
    return ds, (d * 9) % 30


def d10_dasamsa(lon):
    # Odd: Sign. Even: 9th from Sign.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 3.0)  # 0..9

    is_odd = s % 2 == 0
    start = s if is_odd else (s + 8) % 12

    ds = (start + part) % 12
    return ds, (d * 10) % 30


def d12_dwadasamsa(lon):
    # Count from Sign (Continuous)
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 2.5)  # 0..11

    ds = (s + part) % 12
    return ds, (d * 12) % 30


def d16_shodasamsa(lon):
    # D16: Kalamsa
    # Rule (BPHS Ch. 6):
    # Movable -> From Aries(0)
    # Fixed -> From Leo(4)
    # Dual -> From Sagittarius(8)
    # Note: This is consistent with the "Brahma" method.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 16.0))

    rem3 = s % 3
    if rem3 == 0:
        start = 0  # Aries
    elif rem3 == 1:
        start = 4  # Leo
    else:
        start = 8  # Sag

    ds = (start + part) % 12
    return ds, (d * 16) % 30


def d20_vimsamsa(lon):
    # D20: Vimsamsa (Spiritual Progress)
    # Rule (BPHS Ch. 6):
    # Movable -> From Aries(0)
    # Fixed -> From Sagittarius(8)
    # Dual -> From Leo(4)
    # Note: Swaps Fixed/Dual compared to D16.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 1.5)  # 0..19

    rem3 = s % 3
    if rem3 == 0:
        start = 0  # Mov->Ar
    elif rem3 == 1:
        start = 8  # Fix->Sag
    else:
        start = 4  # Dual->Leo

    ds = (start + part) % 12
    return ds, (d * 20) % 30


def d24_siddhamsa(lon):
    # D24: Chaturvimsamsa (Learning)
    # Rule (BPHS Ch. 6):
    # Odd Signs -> Start from Leo(4)
    # Even Signs -> Start from Cancer(3)
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 1.25)  # 0..23

    is_odd = s % 2 == 0
    start = 4 if is_odd else 3  # Leo(4) vs Cn(3)

    ds = (start + part) % 12
    return ds, (d * 24) % 30


def d27_nakshatramsa(lon):
    # D27: Saptavimsamsa (Strengths, Nakshatra-Correlated)
    # Rule (BPHS Ch. 6):
    # Starts based on Element (Nakshatra Lords' signs):
    # Fiery (Aries, Leo, Sag) -> Start Aries(0) (Ashvini/Dasra)
    # Earthy (Tau, Vir, Cap) -> Start Cancer(3)
    # Airy (Gem, Lib, Aqu) -> Start Libra(6)
    # Watery (Can, Sc, Pis) -> Start Capricorn(9)
    # This aligns 27 parts with the 27 Nakshatras cyclically.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 27.0))  # 0..26

    element = s % 4  # 0=Fi, 1=Ea, 2=Ai, 3=Wa
    if element == 0:
        start = 0
    elif element == 1:
        start = 3
    elif element == 2:
        start = 6
    else:
        start = 9

    ds = (start + part) % 12
    return ds, (deg_from_dec(d * 27))  # Helper needed?


def deg_from_dec(val):
    return val % 30


def d30_trimsamsa(lon):
    # D30: Trimsamsa (Misfortune, Elements)
    # Rule (BPHS Ch. 6): Specific degrees mapped to Lords (Planets).
    # Odd Signs: 0-5 Ar(Mar), 5-10 Aq(Sat), 10-18 Sg(Jup), 18-25 Ge(Mer), 25-30 Li(Ven)
    # Even Signs: 0-5 Ta(Ven), 5-12 Vi(Mer), 12-20 Pi(Jup), 20-25 Cp(Sat), 25-30 Sc(Mar)
    # Implements "Signitude" (Chart placement in the Lord's Odd/Even sign).
    s = int(lon / 30)
    d = lon % 30
    is_odd = s % 2 == 0

    if is_odd:
        if d < 5:
            ds = 0  # Ar
        elif d < 10:
            ds = 10  # Aq
        elif d < 18:
            ds = 8  # Sg
        elif d < 25:
            ds = 2  # Ge
        else:
            ds = 6  # Li (Venus? Odd signs usually Gem/Lib? Or Tau/Lib?)
        # BPHS Odd: 5=Ar, 5=Aq, 8=Sg, 7=Ge, 5=Li.
        # Mars(Ar), Saturn(Aq), Jupiter(Sg), Mercury(Ge), Venus(Li).
    else:
        # Even: 5=Ta, 7=Vi, 8=Pi, 5=Cp, 5=Sc.
        # Ven(Ta), Mer(Vi), Jup(Pi), Sat(Cp), Mar(Sc).
        if d < 5:
            ds = 1  # Ta
        elif d < 12:
            ds = 5  # Vi
        elif d < 20:
            ds = 11  # Pi
        elif d < 25:
            ds = 9  # Cp
        else:
            ds = 7  # Sc

    return ds, 0.0  # Degree usually not significant or just center


def d40_khavedamsa(lon):
    # Odd: Ar. Even: Li.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 40.0))
    is_odd = s % 2 == 0
    start = 0 if is_odd else 6
    ds = (start + part) % 12
    return ds, (d * 40) % 30


def d45_akshavedamsa(lon):
    # Movable: Ar. Fixed: Le. Dual: Sg.
    # Like D16/D20?
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 45.0))
    rem3 = s % 3
    if rem3 == 0:
        start = 0
    elif rem3 == 1:
        start = 4
    else:
        start = 8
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
    total_deg = (int(lon / 30) * 30) + (lon % 30)
    part = int((lon % 30) * 2)  # 0..59
    ds = (int(total_deg * 2) + part) % 12  # Maybe?
    # Let's use: "Current Sign + Part" (Continuous)?
    # Standard: (Sign * 30 + Deg) * 2 => Total half-degrees.
    # Map each half-degree to a sign in 1..12 cycle?
    # Yes.
    total_half_degs = int(lon * 2)
    ds = total_half_degs % 12
    return ds, (lon * 60) % 30
    # Note: D60 deities are more important, but user wants Chart.

    # Note: D60 deities are more important, but user wants Chart.


def d5_panchamsa(lon):
    # Authentic Vedic D5 (Panchamsa)
    # Segments of 6 deg.
    # Logic based on User Request/Classical Table:
    # Odd Signs: Mulitplex Mapping -> [Aries, Aquarius, Sagittarius, Libra, Gemini]
    # Even Signs: Mulitplex Mapping -> [Taurus, Virgo, Pisces, Capricorn, Scorpio]
    # Note: 0-based indices for signs:
    # Odd Target: Ari(0), Aqu(10), Sag(8), Lib(6), Gem(2)
    # Even Target: Tau(1), Vir(5), Pis(11), Cap(9), Sco(7)

    s = int(lon / 30)
    d = lon % 30
    part = int(d / 6.0)  # 0..4

    is_odd = s % 2 == 0  # 0=Ar(Odd), 1=Ta(Even)

    if is_odd:
        # 1st(0)=Ar, 2nd(1)=Aq, 3rd(2)=Sg, 4th(3)=Li, 5th(4)=Ge
        mapping = [0, 10, 8, 6, 2]
    else:
        # 1st(0)=Ta, 2nd(1)=Vi, 3rd(2)=Pi, 4th(3)=Cp, 5th(4)=Sc
        mapping = [1, 5, 11, 9, 7]

    ds = mapping[part]
    return ds, (d * 5) % 30


def d6_shasthamsa(lon):
    # Odd: Aries(0), Even: Libra(6)
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 5.0)  # 0..5

    is_odd = s % 2 == 0  # 0=Ar(Odd), 1=Ta(Even)
    start = 0 if is_odd else 6
    ds = (start + part) % 12
    return ds, (d * 6) % 30


def d8_ashtamsa(lon):
    # Movable: Aries(0), Fixed: Sag(8), Dual: Leo(4)
    s = int(lon / 30)
    d = lon % 30
    part = int(d / 3.75)  # 0..7

    rem3 = s % 3
    if rem3 == 0:
        start = 0  # Mov
    elif rem3 == 1:
        start = 8  # Fix
    else:
        start = 4  # Dual

    ds = (start + part) % 12
    return ds, (d * 8) % 30


def d11_rudramsa(lon):
    # Anti-Zodiacal Start, then Forward
    # Start = Count Anti-Zodiacal from Aries to Sign.
    # Ex: Gem(2). Aries(0) -> 0. Pisces(11) -> 1 ...
    # Logic from research:
    # Cnt = SignIndex (0-based) + 1.
    # Start (0-based) = (12 - Cnt) % 12 ??
    # Example Gemini(2): Cnt=3. Start = (12 - 2) % 12 = 10?
    # Let's re-verify example: Gem(3rd sign) -> Anti count 3 from Ari -> Ari, Pis, Aqu. Start=Aqu(10). Yes.
    # Logic: Start = (0 - (s)) % 12.
    # Wait: Ari(0). Anti count 1 -> Ari(0). (0-0)=0.
    # Tau(1). Anti count 2 -> Ari(0), Pis(11). Start=11. (0-1)%12 = 11.
    # Yes, Start = (-s) % 12.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 11.0))  # 0..10

    start = (-s) % 12
    ds = (start + part) % 12
    return ds, (d * 11) % 30


def d72_ashta_navamsa(lon):
    # Mov: Ar(0), Fix: Ta(1), Dual: Ge(2). Cycle 12.
    s = int(lon / 30)
    d = lon % 30
    part = int(d / (30 / 72.0))  # 0..71

    rem3 = s % 3
    if rem3 == 0:
        start = 0
    elif rem3 == 1:
        start = 1
    else:
        start = 2

    ds = (start + part) % 12
    return ds, (d * 72) % 30


def d81_nav_navamsa(lon):
    # D9 of D9
    # First get D9
    d9_s, d9_deg = d9_navamsa(lon)
    # Calculate D9 of that position
    # Eff lon = d9_s * 30 + d9_deg
    eff_lon = d9_s * 30 + d9_deg
    return d9_navamsa(eff_lon)


def d108_ashtottaramsa(lon):
    # D9 of D12
    d12_s, d12_deg = d12_dwadasamsa(lon)
    eff_lon = d12_s * 30 + d12_deg
    return d9_navamsa(eff_lon)


def d144_dwadasha_dwadashamsa(lon):
    # D12 of D12
    d12_s, d12_deg = d12_dwadasamsa(lon)
    eff_lon = d12_s * 30 + d12_deg
    return d12_dwadasamsa(eff_lon)


def d150_nadi_amsha(lon):
    # Mov: 1..150
    # Fix: 150..1
    # Dual: 76..150 then 1..75 (Start 76)
    s = int(round(lon, 9) / 30)
    d = lon % 30
    part = int(round(d / 0.2, 9))  # 0..149 (30/150 = 0.2)

    rem3 = s % 3
    if rem3 == 0:  # Movable
        # Direct from Aries(0) -> Part 0 = Ar
        ds = part % 12
    elif rem3 == 1:  # Fixed
        # Reverse from 150. Part 0 -> 150th amsha. Part 149 -> 1st amsha.
        # Amsha Num (1-based) = 150 - part
        # Map Amsha Num to sign? Usually continuous.
        # 150 % 12 = 6 (Libra, if 1=Ar).
        # Let's strictly follow logic: "from 150 down to 1".
        # 150 maps to... Pisces? (150/12 = 12.5). 12*12=144. 150 is 6th sign of next cycle?
        # Nadi Amshas typically map to specific definitions, but for Chart calculation we assume continuous zodiacal mapping.
        # Let's use standard: (150 - part - 1) % 12 ??
        # Or (149 - part) % 12?
        ds = (149 - part) % 12
    else:  # Dual
        # Start from 76.
        # Part 0 -> 76.
        val = 75 + part  # 0->75 (76th), 149->224.
        # Wrap if > 149? "76 to 150, then 1 to 75"
        # 150 amshas total.
        # If val >= 150: val -= 150.
        if val >= 150:
            val -= 150
        ds = val % 12

    return ds, (d * 150) % 30


def d300_ardha_nadi_amsha(lon):
    # Mov: 0..299
    # Fix: 299..0
    # Dual: Start 150 (0-based 150 = 151st)
    s = int(round(lon, 9) / 30)
    d = lon % 30
    part = int(round(d / 0.1, 9))  # 0..299 (30/300 = 0.1)

    rem3 = s % 3
    if rem3 == 0:  # Mov
        ds = part % 12
    elif rem3 == 1:  # Fix
        ds = (299 - part) % 12
    else:  # Dual
        val = 150 + part
        if val >= 300:
            val -= 300
        ds = val % 12

    return ds, (d * 300) % 30


# Map dispatch

DISPATCH = {
    1: d1_rasi,
    2: d2_hora,
    3: d3_drekkana,
    4: d4_chaturthamsa,
    5: d5_panchamsa,
    6: d6_shasthamsa,
    7: d7_saptamsa,
    8: d8_ashtamsa,
    9: d9_navamsa,
    10: d10_dasamsa,
    11: d11_rudramsa,
    12: d12_dwadasamsa,
    16: d16_shodasamsa,
    20: d20_vimsamsa,
    24: d24_siddhamsa,
    27: d27_nakshatramsa,
    30: d30_trimsamsa,
    40: d40_khavedamsa,
    45: d45_akshavedamsa,
    60: d60_shashtyamsa,
    72: d72_ashta_navamsa,
    81: d81_nav_navamsa,
    108: d108_ashtottaramsa,
    144: d144_dwadasha_dwadashamsa,
    150: d150_nadi_amsha,
    300: d300_ardha_nadi_amsha,
}


def divisional(longitude, n):
    if n in DISPATCH:
        return DISPATCH[n](longitude)
    else:
        # Fallback harmonic
        return division_harmonic(longitude, n)
