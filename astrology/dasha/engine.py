
import datetime
import calendar
from astrology.constants import (
    VIMSHOTTARI_ORDER, DASHA_YEARS, ZODIAC_SIGNS, PLANETS_LIST,
    SIGN_LORDS, MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS,
    EXALTATION_SIGNS, DEBILITATION_SIGNS, ODD_SIGNS, EVEN_SIGNS,
    YOGINI_ORDER, YOGINI_YEARS, ODD_FOOTED,
    KCD_YEARS, SAVYA_NAKS, SAVYA_SEQS, AP_SEQS,
    NAK_SPAN_DEG as NAK_SPAN, TOTAL_DASHA_YEARS as TOTAL_DASHA_YEARS
)
from astrology.yogas.utils import get_sign, get_planet_dignity, get_functional_nature, get_house_num_from_lagna
from astrology.divisional import divisional

# ==============================================================================
# COMMON HELPERS
# ==============================================================================

def get_duration_ymd(total_years, fraction_of_120=1.0):
    """
    Converts a fractional period into Years, Months, Days.
    """
    val = total_years * fraction_of_120
    
    years = int(val)
    rem_y = val - years
    
    start_months = rem_y * 12
    months = int(start_months)
    rem_m = start_months - months
    
    days = rem_m * 30
    
    return years, months, days

def add_period(start_dt, y, m, d_float):
    """
    Adds Y, M, D to a date.
    D is float, so we add seconds too.
    """
    # 1. Add Years
    try:
        dt = start_dt.replace(year=start_dt.year + y)
    except ValueError:
        dt = start_dt.replace(year=start_dt.year + y, day=28)
        
    # 2. Add Months
    year_diff = (dt.month + m - 1) // 12
    new_month = (dt.month + m - 1) % 12 + 1
    new_year = dt.year + year_diff
    
    # Clamp day
    import calendar
    _, days_in_month = calendar.monthrange(new_year, new_month)
    new_day = min(dt.day, days_in_month)
    
    dt = dt.replace(year=new_year, month=new_month, day=new_day)
    
    # 3. Add Days
    dt = dt + datetime.timedelta(days=d_float)
    
    return dt

def subtract_period(birth_date, y, m, d):
    """
    Subtracts Y, M, D from a date.
    """
    # Subtract Days
    dt = birth_date - datetime.timedelta(days=d)
    
    # Subtract Months
    target_m = dt.month - m
    target_y = dt.year
    while target_m < 1:
        target_m += 12
        target_y -= 1
        
    import calendar
    _, days_in_month = calendar.monthrange(target_y, target_m)
    new_day = min(dt.day, days_in_month)
    dt = dt.replace(year=target_y, month=target_m, day=new_day)
    
    # Subtract Years
    try:
        result = dt.replace(year=dt.year - y)
    except ValueError:
        result = dt.replace(year=dt.year - y, day=28)
        
    return result

# ==============================================================================
# 1. VIMSOTTARI DASHA
# ==============================================================================

def get_dasha_balance(moon_lon, birth_date):
    """
    Calculates Balance.
    Finds the logical start date of the birth dasha by subtracting elapsed time.
    """
    nak_idx = int(moon_lon / NAK_SPAN)
    if nak_idx > 26: nak_idx = 26
    
    degrees_in_nak = moon_lon % NAK_SPAN
    fraction_traversed = degrees_in_nak / NAK_SPAN
    
    # Lord
    lord_idx = nak_idx % 9
    lord_name = VIMSHOTTARI_ORDER[lord_idx]
    dasha_years = DASHA_YEARS[lord_name]
    
    # Elapsed Years
    elapsed_years_float = dasha_years * fraction_traversed
    
    # Convert Elapsed Float to YMD
    e_y, e_m, e_d = get_duration_ymd(elapsed_years_float, 1.0)
    
    # Subtract YMD from birth date to find start
    dt = birth_date - datetime.timedelta(days=e_d)
    
    # Subtract Months
    target_m = dt.month - e_m
    target_y = dt.year
    while target_m < 1:
        target_m += 12
        target_y -= 1
        
    import calendar
    _, days_in_month = calendar.monthrange(target_y, target_m)
    new_day = min(dt.day, days_in_month)
    dt = dt.replace(year=target_y, month=target_m, day=new_day)
    
    # Subtract Years
    try:
        start_date = dt.replace(year=dt.year - e_y)
    except ValueError:
        start_date = dt.replace(year=dt.year - e_y, day=28)
        
    # Calculate End Date (Start + Total Dasha Years)
    end_date = start_date.replace(year=start_date.year + dasha_years)
    
    # Balance (for display)
    balance_years = dasha_years * (1.0 - fraction_traversed)
    
    return {
        "lord": lord_name,
        "start": start_date,
        "end": end_date,
        "balance_years": balance_years,
        "total_years": dasha_years,
        "lord_idx": lord_idx
    }

def generate_vimsottari_sub_periods(start_date, lord_name, parent_duration_years, current_depth, max_depth):
    if current_depth > max_depth:
        return []
        
    sub_periods = []
    current_start = start_date
    
    # Starting Lord Index
    try:
        start_idx = VIMSHOTTARI_ORDER.index(lord_name)
    except ValueError:
        return []
        
    for i in range(9):
        idx = (start_idx + i) % 9
        sub_lord = VIMSHOTTARI_ORDER[idx]
        sub_years_base = DASHA_YEARS[sub_lord]
        
        # Proportional Duration:
        # (Sub_Base / 120) * Parent_Duration
        val_y = (sub_years_base / 120.0) * parent_duration_years
        
        # Calculate End Date
        y, m, d = get_duration_ymd(val_y, 1.0)
        end_date = add_period(current_start, y, m, d)
        
        node = {
            "lord": sub_lord,
            "level": current_depth,
            "start": current_start,
            "end": end_date
        }
        
        # Recursion
        if current_depth < max_depth:
            node["sub_periods"] = generate_vimsottari_sub_periods(
                current_start,
                sub_lord,
                val_y,
                current_depth + 1,
                max_depth
            )
            
        sub_periods.append(node)
        current_start = end_date
        
    return sub_periods

def generate_vimsottari_sequence(birth_data, depth=5):
    moon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    # 1. Get Balance & Logical Start
    balance = get_dasha_balance(moon, dob)
    
    timeline = []
    
    start_lord_idx = balance["lord_idx"]
    current_start = balance["start"]
    
    # Generate 120 years from the Logical Start
    life_end = dob.replace(year=dob.year + 100)
    
    for i in range(15):  # 15 dashas is enough
        idx = (start_lord_idx + i) % 9
        lord = VIMSHOTTARI_ORDER[idx]
        y_dur = DASHA_YEARS[lord]
        
        try:
            md_end = current_start.replace(year=current_start.year + y_dur)
        except ValueError:
            md_end = current_start.replace(year=current_start.year + y_dur, day=28)
        
        if md_end > dob:
            # MD Entry
            md_entry = {
                "lord": lord,
                "level": 1,
                "start": current_start,
                "end": md_end
            }
            
            if depth > 1:
                md_entry["sub_periods"] = generate_vimsottari_sub_periods(
                    current_start,
                    lord,
                    float(y_dur),
                    2,
                    depth
                )
                    
            timeline.append(md_entry)
        
        current_start = md_end
        if current_start > life_end:
            break
            
    return timeline


# ==============================================================================
# 2. YOGINI DASHA
# ==============================================================================


def get_yogini_balance(moon_lon, dob):
    span = 13.333333333333334
    idx = int(moon_lon / span) + 1
    rem = (idx + 3) % 8 or 8
    lord = YOGINI_ORDER[rem - 1]
    years = YOGINI_YEARS[lord]
    frac = (moon_lon % span) / span
    y, m, d = get_duration_ymd(years * frac)
    start = subtract_period(dob, y, m, d)
    return {"lord": lord, "start": start, "idx": rem - 1}

def generate_yogini_sub_periods(start, lord, parent_dur, depth, max_depth):
    if depth > max_depth: return []
    res, cur, s_idx = [], start, YOGINI_ORDER.index(lord)
    for i in range(8):
        sl = YOGINI_ORDER[(s_idx + i) % 8]
        val_y = (YOGINI_YEARS[sl] / 36.0) * parent_dur
        y, m, d = get_duration_ymd(val_y)
        end = add_period(cur, y, m, d)
        node = {"lord": sl, "level": depth, "start": cur, "end": end}
        if depth < max_depth: node["sub_periods"] = generate_yogini_sub_periods(cur, sl, val_y, depth + 1, max_depth)
        res.append(node); cur = end
    return res

def generate_yogini_sequence(birth_data, depth=1):
    bal = get_yogini_balance(birth_data["planets"]["Moon"], birth_data["date"])
    cur, s_idx, dob, life_end = bal["start"], bal["idx"], birth_data["date"], birth_data["date"].replace(year=birth_data["date"].year + 100)
    res, i = [], 0
    while cur < life_end:
        lord = YOGINI_ORDER[(s_idx + i) % 8]
        dur = YOGINI_YEARS[lord]
        end = cur.replace(year=cur.year + dur)
        if end > dob:
            entry = {"lord": lord, "start": cur, "end": end, "duration": dur, "level": 1}
            if depth > 1: entry["sub_periods"] = generate_yogini_sub_periods(cur, lord, dur, 2, depth)
            res.append(entry)
        cur, i = end, i + 1
    return res

# ==============================================================================
# 3. CHARA DASHA (Jaimini)
# ==============================================================================

# Jaimini specific mapping for Dual Lordship
# Scorpio: Mars, Ketu
# Aquarius: Saturn, Rahu
DUAL_LORDS = {
    7: ["Mars", "Ketu"],     # Scorpio
    10: ["Saturn", "Rahu"]   # Aquarius
}

def get_degree_in_sign(lon):
    return lon % 30

def get_planet_strength_score(planet_name, planets, signs_occupants):
    """
    Score for dual lordship resolution.
    1. Count of planets conjoined (in same sign).
    2. Degrees (Higher is stronger).
    """
    if planet_name not in planets: return 0
    lon = planets[planet_name]
    sign = int(lon / 30)
    
    # 1. Conjunction count
    count = len(signs_occupants.get(sign, []))
    
    # 2. Degree score (fractional 0.0-30.0)
    deg = get_degree_in_sign(lon)
    
    # Simple composite score: (Count * 100) + Degree
    return (count * 100) + deg

def get_stronger_lord_sign(sign_idx, planets, signs_occupants):
    """
    Returns the longitude/position of the stronger lord for Sc/Aq.
    For others, returns standard lord pos.
    """
    if sign_idx not in DUAL_LORDS:
        lord = SIGN_LORDS[sign_idx]
        return planets.get(lord), lord
        
    # Dual Case
    l1, l2 = DUAL_LORDS[sign_idx]
    
    s1 = get_planet_strength_score(l1, planets, signs_occupants)
    s2 = get_planet_strength_score(l2, planets, signs_occupants)
    
    stronger = l1 if s1 >= s2 else l2
    
    return planets.get(stronger), stronger

def calculate_chara_years(sign_idx, planets, signs_occupants):
    """
    Calculates Dasha Year duration for a sign.
    Rule: Count from Sign to Lord.
    Odd Sign: Count Forward.
    Even Sign: Count Backward.
    Exceptions: Taurus (Forward), Scorpio (Forward), Aquarius (Backward).
    Length = Count. If 0, Length = 12.
    """
    # 1. Determine Lord Position
    lord_lon, lord_name = get_stronger_lord_sign(sign_idx, planets, signs_occupants)
    if lord_lon is None: return 1  # Error fallback
    
    lord_sign = int(lord_lon / 30)
    
    # 2. Determine Direction for Year Counting
    is_odd = ((sign_idx + 1) % 2) != 0
    is_taurus = (sign_idx == 1)
    is_scorpio = (sign_idx == 7)
    is_aquarius = (sign_idx == 10)
    
    if is_taurus:
        is_forward = True  # Exception
    elif is_scorpio:
        is_forward = True  # Exception
    elif is_aquarius:
        is_forward = False  # Exception
    else:
        is_forward = is_odd
    
    count = 0
    if is_forward:
        if lord_sign >= sign_idx:
            count = (lord_sign - sign_idx) + 1
        else:
            count = (12 - sign_idx + lord_sign) + 1
    else:
        if lord_sign <= sign_idx:
            count = (sign_idx - lord_sign) + 1
        else:
            count = (sign_idx + 12 - lord_sign) + 1
            
    # Years = Count - 1
    years = count - 1
    if years == 0: years = 12
    
    return years

def generate_chara_sub_periods(start_date, sign_idx, parent_years, current_depth, max_depth, planets, occupants):
    if current_depth > max_depth:
        return []
        
    sub_periods = []
    sub_duration_years = parent_years / 12.0
    
    # Sequence based on Odd/Even nature of the PARENT Sign
    is_odd = ((sign_idx + 1) % 2) != 0
    is_direct = is_odd 
    
    current_start = start_date
    
    for k in range(12):
        if is_direct:
            current_sign_idx = (sign_idx + 1 + k) % 12
        else:
            val = (sign_idx - 1 - k)
            current_sign_idx = val % 12
            
        days_total = sub_duration_years * 365.2425
        end_date = current_start + datetime.timedelta(days=days_total)
        
        node = {
            "sign": ZODIAC_SIGNS[current_sign_idx],
            "idx": current_sign_idx,
            "start": current_start,
            "end": end_date,
            "level": current_depth
        }
        
        if current_depth < max_depth:
            node["sub_periods"] = generate_chara_sub_periods(
                current_start,
                current_sign_idx,
                sub_duration_years,
                current_depth + 1,
                max_depth,
                planets,
                occupants
            )
            
        sub_periods.append(node)
        current_start = end_date
        
    return sub_periods

def get_chara_dasha_sequence(birth_data, depth=1):
    """
    Generates Chara Dasha report.
    Returns list of {Sign, StartDate, EndDate, Years}.
    """
    planets = birth_data["planets"]
    asc_lon = birth_data["ascendant"]
    asc_sign = int(asc_lon / 30)
    
    # Precompute occupants
    occupants = {}
    for p, lon in planets.items():
        s = int(lon / 30)
        if s not in occupants: occupants[s] = []
        occupants[s].append(p)
        
    # 1. Determine Sequence Direction based on LAGNA
    is_lagna_odd = ((asc_sign + 1) % 2) != 0
    
    sequence = []
    if is_lagna_odd:
        for i in range(12):
            sequence.append((asc_sign + i) % 12)
    else:
        for i in range(12):
            val = asc_sign - i
            if val < 0: val += 12
            sequence.append(val)
            
    # 2. Generate Timeline
    timeline = []
    current_date = birth_data["date"]
             
    for sign_idx in sequence:
        years = calculate_chara_years(sign_idx, planets, occupants)
        
        end_date = current_date + datetime.timedelta(days=years * 365.2425)
        
        entry = {
            "sign": ZODIAC_SIGNS[sign_idx],
            "idx": sign_idx,
            "years": years,
            "start": current_date,
            "end": end_date,
            "level": 1
        }
        
        if depth > 1:
            entry["sub_periods"] = generate_chara_sub_periods(
                current_date,
                sign_idx,
                float(years),
                2,
                depth,
                planets,
                occupants
            )
        
        timeline.append(entry)
        
        current_date = end_date
        
    return timeline


# ==============================================================================
# 4. NARAYANA DASHA
# ==============================================================================


def get_narayana_period(sign_idx, planets):
    lord = SIGN_LORDS[sign_idx]
    llon = planets.get(lord, 0)
    ls = int(llon / 30)
    dist = (ls - sign_idx + 12) % 12 if sign_idx in ODD_FOOTED else (sign_idx - ls + 12) % 12
    y = dist if dist != 0 else 12
    if EXALTATION_SIGNS.get(lord) == ls: y = min(12, y + 1)
    if DEBILITATION_SIGNS.get(lord) == ls: y = max(0, y - 1)
    return y

def calculate_narayana_dasha(asc_sign, planets):
    s7 = (asc_sign + 6) % 12
    start = asc_sign if len([p for p in planets if int(planets[p]/30)==asc_sign]) >= len([p for p in planets if int(planets[p]/30)==s7]) else s7
    fwd = ((start + 8) % 12) in ODD_FOOTED
    res, cur_s, age = [], start, 0
    for _ in range(12):
        y = get_narayana_period(cur_s, planets)
        res.append({"sign": cur_s, "duration": y, "start_age": age, "end_age": age + y})
        age += y; cur_s = (cur_s + 1) % 12 if fwd else (cur_s - 1) % 12
    return res

# ==============================================================================
# 5. DRIG DASHA
# ==============================================================================

def get_rashi_aspects(s):
    if s in MOVABLE_SIGNS: return [x for x in FIXED_SIGNS if x not in [(s+1)%12, (s-1)%12]]
    if s in FIXED_SIGNS: return [x for x in MOVABLE_SIGNS if x not in [(s+1)%12, (s-1)%12]]
    return [x for x in DUAL_SIGNS if x != s]

def calculate_drig_dasha(asc_sign, planets):
    seeds = [(asc_sign + 8)%12, (asc_sign + 9)%12, (asc_sign + 10)%12]
    res, age = [], 0
    for root in seeds:
        for s in [root] + sorted(get_rashi_aspects(root)):
            y = get_narayana_period(s, planets)
            res.append({"sign": s, "duration": y, "start_age": age, "end_age": age + y})
            age += y
    return res

# ==============================================================================
# 6. SHOOLA DASHA
# ==============================================================================

def calculate_shoola_dasha(asc_sign, planets):
    s1, s7 = asc_sign, (asc_sign + 6) % 12
    def _occ(s): return len([p for p in planets if int(planets[p]/30)==s])
    start = s1 if _occ(s1) >= _occ(s7) else s7
    res, age = [], 0.0
    for i in range(12):
        s = (start + i) % 12
        res.append({"sign": ZODIAC_SIGNS[s], "idx": s, "duration": 9.0, "start_age": age, "end_age": age + 9.0})
        age += 9.0
    return res

# ==============================================================================
# 7. KAALACHAKRA DASHA
# ==============================================================================


def calculate_kaala_chakra_dasha(moon_lon):
    span = 13.333333333333334
    n_idx, p = int(moon_lon / span), int((moon_lon % span) / (span/4.0)) + 1
    is_savya = n_idx in SAVYA_NAKS
    seq = (SAVYA_SEQS if is_savya else AP_SEQS).get(p, [])
    frac = (moon_lon % (span/4.0)) / (span/4.0)
    bal = KCD_YEARS[seq[0]] * (1.0 - frac if is_savya else frac)
    
    # Deha and Jeeva calculation
    deha_sign = ZODIAC_SIGNS[seq[0]]
    jeeva_sign = ZODIAC_SIGNS[seq[4] if len(seq) > 4 else seq[0]]
    
    res, age = [], 0.0
    prev_s = None
    for i, s in enumerate(seq * 2):
        d = bal if i == 0 else KCD_YEARS[s]
        
        # Determine Gati (movement pattern)
        gati = "Normal"
        if prev_s is not None:
            diff = (s - prev_s) % 12
            if diff == 1 or diff == 11: gati = "Normal"
            elif diff > 1 and diff < 6: gati = "Atichara"  # Fast forward
            elif diff > 6 and diff < 11: gati = "Mandagati"  # Slow/retrograde
            elif diff == 0: gati = "Stambhana"  # Stopped
        
        res.append({
            "sign": ZODIAC_SIGNS[s], 
            "sign_id": s,
            "duration": d, 
            "start_age": age, 
            "end_age": age + d,
            "gati": gati
        })
        prev_s = s
        age += d
        if age > 120: break
    
    return {
        "type": "Savya" if is_savya else "Apsavya", 
        "nakshatra_pada": p,
        "deha_sign": deha_sign,
        "jeeva_sign": jeeva_sign,
        "dashas": res
    }

# ==============================================================================
# 8. CONDITIONAL DASHAS
# ==============================================================================

def check_condition_dashas(birth_data, planets, asc_sign, sun_lon, moon_lon):
    res = {}
    angle = (moon_lon - sun_lon) % 360
    is_shukla = (angle/12 < 15)
    paksha = "Shukla Paksha" if is_shukla else "Krishna Paksha"
    
    ad = birth_data.get("ascendant_degree", 0.0) % 30
    if (asc_sign % 2 == 0): hora_sun = (ad < 15)
    else: hora_sun = (ad >= 15)
    hora_type = "Sun Hora" if hora_sun else "Moon Hora"
    
    # Birth time (day/night)
    is_day = ((int(sun_lon/30) - asc_sign) % 12 >= 6)
    birth_time = "Day" if is_day else "Night"
    
    # Shodashottari
    app = (not is_shukla and hora_sun) or (is_shukla and not hora_sun)
    res["Shodashottari"] = {
        "applicable": app, 
        "reason": f"Birth is {paksha}, Lagna in {hora_type}. ({paksha.split()[0]}+{hora_type.split()[0]}Hora)"
    }
    
    # Dwisaptati Sama
    ll, l7 = SIGN_LORDS[asc_sign], SIGN_LORDS[(asc_sign+6)%12]
    ll_sign, l7_sign = int(planets[ll]/30), int(planets[l7]/30)
    app = (ll_sign == (asc_sign+6)%12) or (l7_sign == asc_sign)
    res["Dwisaptati_Sama"] = {
        "applicable": app, 
        "reason": f"LagnaLord in 7th or 7thLord in Lagna"
    }
    
    # Dwadashottari
    asc_navamsa = int((asc_sign * 9 + int((ad % 30) / (30/9))) % 12)
    app = (asc_navamsa == 4)  # Leo Navamsa
    res["Dwadashottari"] = {
        "applicable": app,
        "reason": f"Lagna Navamsa is {ZODIAC_SIGNS[asc_navamsa]}. (Not Venus Owned)"
    }
    
    # Shat-Trimshat Sama
    app = (is_day and hora_sun) or (not is_day and not hora_sun)
    res["Shat_Trimshat_Sama"] = {
        "applicable": app, 
        "reason": f"Birth is {birth_time}, Lagna in {hora_type}. ({birth_time}+{hora_type.split()[0]}Hora)"
    }
    return res

# ==============================================================================
# 9. STHIRA & ASHTOTTARI (Symmetry)
# ==============================================================================

def get_sthira_dasha(birth_data):
    p, s, d = birth_data["planets"], int(birth_data["ascendant"]/30), birth_data["date"]
    cands = [SIGN_LORDS[(s+5)%12], SIGN_LORDS[(s+7)%12], SIGN_LORDS[(s+11)%12]]
    best, best_s = cands[0], -1
    for c in cands:
        score = 100 if get_planet_dignity(c, p[c])=="Exalted" else 0
        if int(p[c]/30) in ODD_SIGNS: score += 50
        if score > best_s: best, best_s = c, score
    cur_s, res, cur_d = int(p[best]/30), [], d
    for i in range(12):
        y = 7 if cur_s in MOVABLE_SIGNS else (8 if cur_s in FIXED_SIGNS else 9)
        end = cur_d + datetime.timedelta(days=y * 365.2425)
        res.append({"sign": ZODIAC_SIGNS[cur_s], "years": y, "start": cur_d, "end": end})
        cur_d, cur_s = end, (cur_s + 1) % 12
    return res

# ==============================================================================
# 10. NAVAMSHA DASHA (Jaimini)
# ==============================================================================

def calculate_navamsha_dasha(d1_asc_lon, planets):
    """
    Jaimini Navamsha Dasha.
    Requires D9 positions. Calculates them if not provided (simplified).
    """
    # Calculate D9
    d9_planets = {}
    d9_asc_s, _ = divisional(d1_asc_lon, 9)
    d9_asc_sign = int(d9_asc_s)
    
    for p, lon in planets.items():
        s, d = divisional(lon, 9)
        d9_planets[p] = (s * 30) + d # Store as longitude for consistency
        
    # Start: Odd=Lagna, Even=7th
    is_odd = (d9_asc_sign in ODD_SIGNS) or ((d9_asc_sign % 2) == 0) # 0=Ar(Odd), 1=Ta(Even)
    # Note: ODD_SIGNS constant [0, 2, 4...] are Odd signs (Ar, Ge...)
    
    start_sign = d9_asc_sign if is_odd else (d9_asc_sign + 6) % 12
    direction = 1 if is_odd else -1
    
    res = []
    current_age = 0.0
    
    # Cycle 12 signs
    for i in range(12):
        curr_s = (start_sign + (i * direction)) % 12
        
        # Calculate Duration
        # Count to Lord
        lord = SIGN_LORDS[curr_s]
        lord_lon = d9_planets.get(lord, 0)
        lord_s = int(lord_lon / 30)
        
        # Count logic
        # Odd Sign: Direct (Sign to Lord)
        # Even Sign: Reverse (Sign to Lord)
        # Exception: Lord in Own or 12th -> 12 years?
        # Research: "Lord in own Rashi or 12th from Rashi = 12 years"
        
        is_curr_odd = (curr_s in ODD_SIGNS) or (curr_s % 2 == 0)
        
        if is_curr_odd: # Direct
            count = (lord_s - curr_s) % 12
            if count == 0: count = 12 # Own sign -> 12
            else: count += 1 # 1-based
        else: # Reverse
            count = (curr_s - lord_s) % 12
            if count == 0: count = 12
            else: count += 1
            
        years = float(count - 1)
        
        # Exception Check (12th from Sign)
        if count == 12: years = 12.0
        
        res.append({
            "sign": ZODIAC_SIGNS[curr_s],
            "duration": years,
            "start_age": current_age,
            "end_age": current_age + years
        })
        current_age += years
        
    return res

# ==============================================================================
# 11. MANDOOKA DASHA (Frog Jump)
# ==============================================================================

def calculate_mandooka_dasha(asc_sign, planets):
    """
    Mandooka Dasha (Frog Jump).
    Sequence: 1, 4, 7, 10, 2, 5, 8, 11...
    Duration: Movable=7, Fixed=8, Dual=9.
    
    Condition: 4 or more planets (excluding Rahu/Ketu) must be in Kendras (1, 4, 7, 10).
    """
    # Check Condition
    kendra_houses = [1, 4, 7, 10]
    planets_in_kendra = 0
    for p, lon in planets.items():
        if p in ["Rahu", "Ketu"]: continue
        h = get_house_num_from_lagna(get_sign(lon), asc_sign)
        if h in kendra_houses:
            planets_in_kendra += 1
            
    is_applicable = (planets_in_kendra >= 4)
    
    is_odd = (asc_sign in ODD_SIGNS) or (asc_sign % 2 == 0)
    start = asc_sign if is_odd else (asc_sign + 6) % 12
    
    # Mandooka Sequence (Jump 3)
    # Direct: s, s+3, s+6...
    # Indirect: s, s-3, s-6...
    step = 3 if is_odd else -3
    
    res = []
    current_age = 0.0
    
    curr = start
    for i in range(12):
        # Determine Years
        if curr in MOVABLE_SIGNS: y = 7
        elif curr in FIXED_SIGNS: y = 8
        else: y = 9
        
        res.append({
            "sign": ZODIAC_SIGNS[curr],
            "duration": float(y),
            "start_age": current_age,
            "end_age": current_age + float(y)
        })
        current_age += float(y)
        
        curr = (curr + step) % 12
        
    return {
        "is_applicable": is_applicable,
        "planets_in_kendra_count": planets_in_kendra,
        "dashas": res
    }
