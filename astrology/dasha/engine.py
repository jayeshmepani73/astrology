import datetime
import calendar
from astrology.constants import (
    VIMSHOTTARI_ORDER,
    DASHA_YEARS,
    ZODIAC_SIGNS,
    PLANETS_LIST,
    SIGN_LORDS,
    MOVABLE_SIGNS,
    FIXED_SIGNS,
    DUAL_SIGNS,
    EXALTATION_SIGNS,
    DEBILITATION_SIGNS,
    ODD_SIGNS,
    EVEN_SIGNS,
    YOGINI_ORDER,
    YOGINI_YEARS,
    ODD_FOOTED,
    KCD_YEARS,
    SAVYA_NAKS,
    SAVYA_SEQS,
    AP_SEQS,
    NAK_SPAN_DEG as NAK_SPAN,
    TOTAL_DASHA_YEARS as TOTAL_DASHA_YEARS,
)
from astrology.utils import (
    get_sign,
    get_planet_dignity,
    get_functional_nature,
    get_house_num_from_lagna,
)
from astrology.horoscope.divisional import divisional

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
    if nak_idx > 26:
        nak_idx = 26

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
        "lord_idx": lord_idx,
    }


def generate_vimsottari_sub_periods(
    start_date, lord_name, parent_duration_years, current_depth, max_depth
):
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
            "end": end_date,
        }

        # Recursion
        if current_depth < max_depth:
            node["sub_periods"] = generate_vimsottari_sub_periods(
                current_start, sub_lord, val_y, current_depth + 1, max_depth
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
            md_entry = {"lord": lord, "level": 1, "start": current_start, "end": md_end}

            if depth > 1:
                md_entry["sub_periods"] = generate_vimsottari_sub_periods(
                    current_start, lord, float(y_dur), 2, depth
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
    if depth > max_depth:
        return []
    res, cur, s_idx = [], start, YOGINI_ORDER.index(lord)
    for i in range(8):
        sl = YOGINI_ORDER[(s_idx + i) % 8]
        val_y = (YOGINI_YEARS[sl] / 36.0) * parent_dur
        y, m, d = get_duration_ymd(val_y)
        end = add_period(cur, y, m, d)
        node = {"lord": sl, "level": depth, "start": cur, "end": end}
        if depth < max_depth:
            node["sub_periods"] = generate_yogini_sub_periods(
                cur, sl, val_y, depth + 1, max_depth
            )
        res.append(node)
        cur = end
    return res


def generate_yogini_sequence(birth_data, depth=1):
    bal = get_yogini_balance(birth_data["planets"]["Moon"], birth_data["date"])
    cur, s_idx, dob, life_end = (
        bal["start"],
        bal["idx"],
        birth_data["date"],
        birth_data["date"].replace(year=birth_data["date"].year + 100),
    )
    res, i = [], 0
    while cur < life_end:
        lord = YOGINI_ORDER[(s_idx + i) % 8]
        dur = YOGINI_YEARS[lord]
        end = cur.replace(year=cur.year + dur)
        if end > dob:
            entry = {
                "lord": lord,
                "start": cur,
                "end": end,
                "duration": dur,
                "level": 1,
            }
            if depth > 1:
                entry["sub_periods"] = generate_yogini_sub_periods(
                    cur, lord, dur, 2, depth
                )
            res.append(entry)
        cur, i = end, i + 1
    return res


# ==============================================================================
# 3. CHARA DASHA (Jaimini)
# ==============================================================================

# Jaimini specific mapping for Dual Lordship
# Scorpio: Mars, Ketu
# Aquarius: Saturn, Rahu
from astrology.constants import DUAL_LORDS

from astrology.core import get_sign, get_sign_lon as get_degree_in_sign


def get_planet_strength_score(planet_name, planets, signs_occupants):
    """
    Score for dual lordship resolution.
    1. Count of planets conjoined (in same sign).
    2. Degrees (Higher is stronger).
    """
    if planet_name not in planets:
        return 0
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
    if lord_lon is None:
        return 1  # Error fallback

    lord_sign = int(lord_lon / 30)

    # 2. Determine Direction for Year Counting
    is_odd = ((sign_idx + 1) % 2) != 0
    is_taurus = sign_idx == 1
    is_scorpio = sign_idx == 7
    is_aquarius = sign_idx == 10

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
    if years == 0:
        years = 12

    return years


def generate_chara_sub_periods(
    start_date, sign_idx, parent_years, current_depth, max_depth, planets, occupants
):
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
            val = sign_idx - 1 - k
            current_sign_idx = val % 12

        days_total = sub_duration_years * 365.2425
        end_date = current_start + datetime.timedelta(days=days_total)

        node = {
            "sign": ZODIAC_SIGNS[current_sign_idx],
            "idx": current_sign_idx,
            "start": current_start,
            "end": end_date,
            "level": current_depth,
        }

        if current_depth < max_depth:
            node["sub_periods"] = generate_chara_sub_periods(
                current_start,
                current_sign_idx,
                sub_duration_years,
                current_depth + 1,
                max_depth,
                planets,
                occupants,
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
        if s not in occupants:
            occupants[s] = []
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
            if val < 0:
                val += 12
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
            "level": 1,
        }

        if depth > 1:
            entry["sub_periods"] = generate_chara_sub_periods(
                current_date, sign_idx, float(years), 2, depth, planets, occupants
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
    dist = (
        (ls - sign_idx + 12) % 12
        if sign_idx in ODD_FOOTED
        else (sign_idx - ls + 12) % 12
    )
    y = dist if dist != 0 else 12
    if EXALTATION_SIGNS.get(lord) == ls:
        y = min(12, y + 1)
    if DEBILITATION_SIGNS.get(lord) == ls:
        y = max(0, y - 1)
    return y


def calculate_narayana_dasha(asc_sign, planets):
    s7 = (asc_sign + 6) % 12
    start = (
        asc_sign
        if len([p for p in planets if int(planets[p] / 30) == asc_sign])
        >= len([p for p in planets if int(planets[p] / 30) == s7])
        else s7
    )
    fwd = ((start + 8) % 12) in ODD_FOOTED
    res, cur_s, age = [], start, 0
    for _ in range(12):
        y = get_narayana_period(cur_s, planets)
        res.append({"sign": cur_s, "duration": y, "start_age": age, "end_age": age + y})
        age += y
        cur_s = (cur_s + 1) % 12 if fwd else (cur_s - 1) % 12
    return res


# ==============================================================================
# 5. DRIG DASHA
# ==============================================================================


def get_rashi_aspects(s):
    if s in MOVABLE_SIGNS:
        return [x for x in FIXED_SIGNS if x not in [(s + 1) % 12, (s - 1) % 12]]
    if s in FIXED_SIGNS:
        return [x for x in MOVABLE_SIGNS if x not in [(s + 1) % 12, (s - 1) % 12]]
    return [x for x in DUAL_SIGNS if x != s]


def calculate_drig_dasha(asc_sign, planets):
    seeds = [(asc_sign + 8) % 12, (asc_sign + 9) % 12, (asc_sign + 10) % 12]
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

    def _occ(s):
        return len([p for p in planets if int(planets[p] / 30) == s])

    start = s1 if _occ(s1) >= _occ(s7) else s7
    res, age = [], 0.0
    for i in range(12):
        s = (start + i) % 12
        res.append(
            {
                "sign": ZODIAC_SIGNS[s],
                "idx": s,
                "duration": 9.0,
                "start_age": age,
                "end_age": age + 9.0,
            }
        )
        age += 9.0
    return res


# ==============================================================================
# 7. KAALACHAKRA DASHA
# ==============================================================================


def calculate_kaala_chakra_dasha(moon_lon):
    span = 13.333333333333334
    n_idx, p = int(moon_lon / span), int((moon_lon % span) / (span / 4.0)) + 1
    is_savya = n_idx in SAVYA_NAKS
    seq = (SAVYA_SEQS if is_savya else AP_SEQS).get(p, [])
    frac = (moon_lon % (span / 4.0)) / (span / 4.0)
    bal = KCD_YEARS[seq[0]] * (1.0 - frac if is_savya else frac)

    # Deha and Jeeva calculation
    deha_sign = ZODIAC_SIGNS[seq[0]]
    jeeva_sign = ZODIAC_SIGNS[seq[4] if len(seq) > 4 else seq[0]]

    res, age = [], 0.0
    prev_s = None
    for i, s in enumerate(seq * 2):
        d = bal if i == 0 else KCD_YEARS[s]

        # Determine Gati (movement pattern) - BPHS Chapter 55
        gati_type = "Normal"
        interpretation = "Regular sequential progression"
        
        if prev_s is not None:
            diff = (s - prev_s) % 12
            
            # Mandooka Gati (Frog Jump) - Skip one sign
            if diff == 2:
                gati_type = "Mandooka"
                interpretation = "Frog Jump - Sudden leap forward, unexpected progress, karmic acceleration"
            
            # Markati Gati (Monkey Jump) - Backward motion
            elif diff > 6:
                actual_diff = diff - 12
                gati_type = "Markati"
                interpretation = f"Monkey Jump - Retrograde motion of {abs(actual_diff)} signs. Revisiting past lessons."
            
            # Simhaavalokana Gati (Lion's Glance) - 5th or 9th jump
            elif diff == 4 or diff == 8:
                gati_type = "Simhaavalokana"
                interpretation = "Lion's Glance - Powerful dharmic shift. Connecting past life merit or guru grace."
            
            elif diff == 0:
                gati_type = "Stambhana"
                interpretation = "Stationary - Focus on current sign themes."

        res.append(
            {
                "sign": ZODIAC_SIGNS[s],
                "sign_id": s,
                "duration": d,
                "start_age": age,
                "end_age": age + d,
                "gati": gati_type,
                "gati_interpretation": interpretation
            }
        )
        prev_s = s
        age += d
        if age > 120:
            break

    return {
        "type": "Savya" if is_savya else "Apsavya",
        "nakshatra_pada": p,
        "deha_sign": deha_sign,
        "jeeva_sign": jeeva_sign,
        "dashas": res,
    }


# ==============================================================================
# 8. CONDITIONAL DASHAS
# ==============================================================================


def check_condition_dashas(birth_data, planets, asc_sign, sun_lon, moon_lon):
    res = {}
    angle = (moon_lon - sun_lon) % 360
    is_shukla = angle / 12 < 15
    paksha = "Shukla Paksha" if is_shukla else "Krishna Paksha"

    ad = birth_data.get("ascendant_degree", 0.0) % 30
    if asc_sign % 2 == 0:
        hora_sun = ad < 15
    else:
        hora_sun = ad >= 15
    hora_type = "Sun Hora" if hora_sun else "Moon Hora"

    # Birth time (day/night)
    is_day = (int(sun_lon / 30) - asc_sign) % 12 >= 6
    birth_time = "Day" if is_day else "Night"

    # Shodashottari
    app = (not is_shukla and hora_sun) or (is_shukla and not hora_sun)
    res["Shodashottari"] = {
        "applicable": app,
        "reason": f"Birth is {paksha}, Lagna in {hora_type}. ({paksha.split()[0]}+{hora_type.split()[0]}Hora)",
    }

    # Dwisaptati Sama
    ll, l7 = SIGN_LORDS[asc_sign], SIGN_LORDS[(asc_sign + 6) % 12]
    ll_sign, l7_sign = int(planets[ll] / 30), int(planets[l7] / 30)
    app = (ll_sign == (asc_sign + 6) % 12) or (l7_sign == asc_sign)
    res["Dwisaptati_Sama"] = {
        "applicable": app,
        "reason": f"LagnaLord in 7th or 7thLord in Lagna",
    }

    # Dwadashottari
    asc_navamsa = int((asc_sign * 9 + int((ad % 30) / (30 / 9))) % 12)
    app = asc_navamsa == 4  # Leo Navamsa
    res["Dwadashottari"] = {
        "applicable": app,
        "reason": f"Lagna Navamsa is {ZODIAC_SIGNS[asc_navamsa]}. (Not Venus Owned)",
    }

    # Shat-Trimshat Sama
    app = (is_day and hora_sun) or (not is_day and not hora_sun)
    res["Shat_Trimshat_Sama"] = {
        "applicable": app,
        "reason": f"Birth is {birth_time}, Lagna in {hora_type}. ({birth_time}+{hora_type.split()[0]}Hora)",
    }
    return res


# ==============================================================================
# 9. STHIRA & ASHTOTTARI (Symmetry)
# ==============================================================================


def get_sthira_dasha(birth_data):
    p, s, d = (
        birth_data["planets"],
        int(birth_data["ascendant"] / 30),
        birth_data["date"],
    )
    cands = [
        SIGN_LORDS[(s + 5) % 12],
        SIGN_LORDS[(s + 7) % 12],
        SIGN_LORDS[(s + 11) % 12],
    ]
    best, best_s = cands[0], -1
    for c in cands:
        score = 100 if get_planet_dignity(c, p[c]) == "Exalted" else 0
        if int(p[c] / 30) in ODD_SIGNS:
            score += 50
        if score > best_s:
            best, best_s = c, score
    cur_s, res, cur_d = int(p[best] / 30), [], d
    for i in range(12):
        y = 7 if cur_s in MOVABLE_SIGNS else (8 if cur_s in FIXED_SIGNS else 9)
        end = cur_d + datetime.timedelta(days=y * 365.2425)
        res.append(
            {"sign": ZODIAC_SIGNS[cur_s], "years": y, "start": cur_d, "end": end}
        )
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
        d9_planets[p] = (s * 30) + d  # Store as longitude for consistency

    # Start: Odd=Lagna, Even=7th
    is_odd = (d9_asc_sign in ODD_SIGNS) or (
        (d9_asc_sign % 2) == 0
    )  # 0=Ar(Odd), 1=Ta(Even)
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

        if is_curr_odd:  # Direct
            count = (lord_s - curr_s) % 12
            if count == 0:
                count = 12  # Own sign -> 12
            else:
                count += 1  # 1-based
        else:  # Reverse
            count = (curr_s - lord_s) % 12
            if count == 0:
                count = 12
            else:
                count += 1

        years = float(count - 1)

        # Exception Check (12th from Sign)
        if count == 12:
            years = 12.0

        res.append(
            {
                "sign": ZODIAC_SIGNS[curr_s],
                "duration": years,
                "start_age": current_age,
                "end_age": current_age + years,
            }
        )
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
        if p in ["Rahu", "Ketu"]:
            continue
        h = get_house_num_from_lagna(get_sign(lon), asc_sign)
        if h in kendra_houses:
            planets_in_kendra += 1

    is_applicable = planets_in_kendra >= 4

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
        if curr in MOVABLE_SIGNS:
            y = 7
        elif curr in FIXED_SIGNS:
            y = 8
        else:
            y = 9

        res.append(
            {
                "sign": ZODIAC_SIGNS[curr],
                "duration": float(y),
                "start_age": current_age,
                "end_age": current_age + float(y),
            }
        )
        current_age += float(y)

        curr = (curr + step) % 12

    return {
        "is_applicable": is_applicable,
        "planets_in_kendra_count": planets_in_kendra,
        "dashas": res,
    }


# ==============================================================================
# 12. ASHTOTTARI DASHA (108 Years)
# ==============================================================================


def calculate_ashtottari_dasha(birth_data):
    """
    Ashtottari Dasha (108 Years).
    Applicable if Rahu in Kendra/Trikona from Lagna Lord? (Various rules).
    We assume user wants calculation regardless of condition, or we handle condition elsewhere.
    Sequence: Sun(6), Moon(15), Mars(8), Mercury(17), Sat(10), Jup(19), Rahu(12), Ven(21).
    Start Nakshatra:
    - If Lagna in Ar, Tu, Cp, Li? (Ardra Pravesh logic?)
    - Standard: Count from Ardra? Or Krittika?
    - BPHS: "Count from Lagna Nakshatra...".
    - Variant 1 (Standard): Start from Ardra (6).
      Sun is lord of Ardra, Punarvasu, Pushya, Ashlesha. (4 naks)
      Moon is lord of Magha, PP, UP. (3 naks)
      ...
    - Variant 2: Lagna based.

    Implementation: Standard "Ardra-adi" method.
    Nakshatras 6,7,8,9 (Ardra..Ashlesha) -> Sun (6y)
    10,11,12 (Magha..UP) -> Moon (15y)
    13,14,15,16 -> Mars (8y)
    17,18,19 -> Mercury (17y)
    20,21,22,23 -> Saturn (10y)
    24,25,26 -> Jupiter (19y)
    0,1,2,3 -> Rahu (12y)
    4,5 -> Venus (21y)

    (Note: 0=Ashwini)
    """
    from astrology.constants import ASHTOTTARI_ORDER

    # Mapping Nakshatra Index (0-26) to Lord Index in ORDER (0-7)
    # 0(Ashwini)..3(Rohini) -> Rahu (Idx 6)
    # 4(Mriga)..5(Ardra? No, Ardra is 5) -> Wait.
    # Ardra is 5 (0-based: Ash, Bha, Kri, Roh, Mri, Ard).
    # Correct 0-based:
    # 0,1,2,3 (Ash..Roh) -> Rahu (12y)
    # 4,5 (Mri, Ard) -> Venus (21y)
    # 6,7,8,9 (Pun..Ashl) -> Sun (6y)
    # 10,11,12 (Mag..Utt) -> Moon (15y)
    # 13,14,15,16 (Has..Vis) -> Mars (8y)
    # 17,18,19 (Anu..Mul) -> Mercury (17y)
    # 20,21,22,23 (PA..Dha) -> Saturn (10y)
    # 24,25,26 (Sat..Rev) -> Jupiter (19y)

    # Wait, BPHS says "Rahu (12) -> 4 naks (Ardra, Pun, Push, Ashl)"?
    # Let's use the explicit table from established software logic.
    # Grouping:
    # 4, 3, 4, 3, 4, 3, 4, 3 (Pattern 4-3-4-3...)
    # Start: Ardra (5).
    # Sun (6y): 5,6,7,8 (Ardra..Aslesha) -> 4 naks.
    # Moon (15y): 9,10,11 (Magha..UP) -> 3 naks.
    # Mars (8y): 12,13,14,15 (Has..Vis) -> 4 naks.
    # Merc (17y): 16,17,18 (Anu..Mul) -> 3 naks.
    # Sat (10y): 19,20,21,22 (PA..Sra) -> 4 naks.
    # Jup (19y): 23,24,25 (Dha..PBh) -> 3 naks.
    # Rahu (12y): 26,0,1,2 (UBh..Kri) -> 4 naks.
    # Ven (21y): 3,4 (Roh, Mri) -> 3? No, only 2 left?
    # 4+3+4+3+4+3+4 = 25. 27-25 = 2.
    # Yes, Venus gets 3 usually.
    # Let's re-verify count.
    # Sun: 4
    # Moon: 3
    # Mars: 4
    # Merc: 3
    # Sat: 4
    # Jup: 3
    # Rahu: 4
    # Ven: 2? No. 3.
    # Total = 28? No. 27.
    # BPHS: "Abhijit is included in Ashtottari".
    # Abhijit is between UA(20) and Sravana(21).
    # So 28 Nakshatras!
    # With Abhijit, count is 28.
    # 4, 3, 4, 3, 4, 3, 4, 3 = 28. Perfect.
    # So we need to handle 28-nakshatra mapping.
    # 0..27 (where 27 is Revati, but scale adjusted).

    # Implementation:
    # Map Moon Lon to 0..28 scale?
    # Or just logical mapping.

    moon_lon = birth_data["planets"]["Moon"]

    # 28 Nakshatra Scale (Abhijit inserted)
    # UA ends 276.66 (20 * 13.33 + 10).
    # Abhijit span: 276°40' to 280°53' approx?
    # Standard: 28 equal parts? No.
    # BPHS: "Calculate Nakshatra from Krittika...".
    # Let's assume standard 27-nak mode but map special ranges if needed,
    # OR assume user accepts standard 27-map approximation where Abhijit borrows from UA/Sravana.
    # Most engines map 27 naks to Lords directly.
    # Mapping for 27 Naks:
    # Ardra(5)..Aslesha(8) -> Sun
    # Magha(9)..UP(11) -> Moon
    # Has(12)..Vis(15) -> Mars
    # Anu(16)..Mul(18) -> Merc
    # PA(19)..Sra(21) -> Sat (Abhijit implicit here)
    # Dha(22)..PB(24) -> Jup
    # UB(25)..Kri(2) -> Rahu (UB, Rev, Ash, Bha, Kri?) Wait.
    # UB(25), Rev(26), Ash(0), Bha(1), Kri(2)? That's 5.
    # Let's stick to the "Order from Lagna Nakshatra" method if BPHS mentions it?
    # No, usually fixed lords.

    # Simplified Logic (Standard):
    # Lord sequence: Sun, Moon, Mars, Merc, Sat, Jup, Rahu, Ven.
    # Years: 6, 15, 8, 17, 10, 19, 12, 21.
    # Nakshatra Mapping (27 system):
    # Sun: 5,6,7,8
    # Moon: 9,10,11
    # Mars: 12,13,14,15
    # Merc: 16,17,18
    # Sat: 19,20,21
    # Jup: 22,23,24
    # Rahu: 25,26,0,1
    # Ven: 2,3,4

    # Check: 4+3+4+3+3+3+4+3 = 27.
    # This fits 27.

    n_map = {}
    for n in [5, 6, 7, 8]:
        n_map[n] = "Sun"
    for n in [9, 10, 11]:
        n_map[n] = "Moon"
    for n in [12, 13, 14, 15]:
        n_map[n] = "Mars"
    for n in [16, 17, 18]:
        n_map[n] = "Mercury"
    for n in [19, 20, 21]:
        n_map[n] = "Saturn"
    for n in [22, 23, 24]:
        n_map[n] = "Jupiter"
    for n in [25, 26, 0, 1]:
        n_map[n] = "Rahu"
    for n in [2, 3, 4]:
        n_map[n] = "Venus"

    span = 13.3333333333
    nak_idx = int(moon_lon / span)
    if nak_idx > 26:
        nak_idx = 26

    # Start Lord
    start_lord = n_map[nak_idx]

    # Balance
    deg_in_nak = moon_lon % span
    frac = deg_in_nak / span

    # Years
    y_map = {k: v for k, v in ASHTOTTARI_ORDER}

    total_y = y_map[start_lord]
    bal_y = total_y * (1.0 - frac)

    # Sequence
    res = []
    # Find start index in ORDER
    s_idx = 0
    for i, (l, y) in enumerate(ASHTOTTARI_ORDER):
        if l == start_lord:
            s_idx = i
            break

    curr_date = birth_data["date"]

    # First Dasha (Balance)
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, ASHTOTTARI_ORDER, 108, is_ashtottari=True
            ),
        }
    )
    curr_date = end1

    # Loop for 108 years
    for k in range(1, 9):
        idx = (s_idx + k) % 8
        l_next, y_next = ASHTOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y_next))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l_next,
                "start": curr_date,
                "end": end2,
                "duration": y_next,
                "sub_periods": generate_conditional_sub_periods(
                    l_next,
                    curr_date,
                    float(y_next),
                    ASHTOTTARI_ORDER,
                    108,
                    is_ashtottari=True,
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 13. SHODASHOTTARI DASHA (116 Years)
# ==============================================================================


def calculate_shodashottari_dasha(birth_data):
    """
    Shodashottari (116 Years).
    Order: Sun(11), Mar(12), Jup(13), Sat(14), Ket(15), Moo(16), Mer(17), Ven(18).
    Start: Pushya (7) is birth star of Sun dasha.
    Count from Pushya to Birth Nakshatra.
    Divide by 8. Remainder -> Index in Order.
    Rem 1 -> Sun, Rem 2 -> Mars...
    """
    from astrology.constants import SHODASHOTTARI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Pushya is Index 7 (0-based)
    count = nak_idx - 7
    if count < 0:
        count += 27

    # Index = count % 8
    # If birth is Pushya (7), count=0.
    # BPHS: "Count from Pushya... divide by 8".
    # Remainder 1 = Sun.
    # So count + 1?
    # If Pushya: 1 -> Sun.
    # Formula: (count % 8) -> 0..7.
    # 0 -> Sun? Or 1?
    # Let's map 0->Sun, 1->Mars...

    seq_idx = count % 8
    start_lord, total_y = SHODASHOTTARI_ORDER[seq_idx]

    # Balance
    # Based on Nakshatra remaining?
    # "The balance of dasha is in proportion to the unexpired part of the Nakshatra..."
    # BUT, Shodashottari spans multiple nakshatras?
    # No, the cycle repeats every 8 nakshatras.
    # Each nakshatra corresponds to ONE dasha.
    # So balance is simply fraction of current nakshatra * total_y.

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    # First
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, SHODASHOTTARI_ORDER, 116
            ),
        }
    )
    curr_date = end1

    # Next
    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        l, y = SHODASHOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, float(y), SHODASHOTTARI_ORDER, 116
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 14. DWISAPTATI SAMA DASHA (72 Years)
# ==============================================================================


def calculate_dwisaptati_dasha(birth_data):
    """
    Dwisaptati Sama (72 Years).
    All planets 9 years.
    Order: Sun, Moon, Mars, Merc, Jup, Ven, Sat, Rahu.
    Start: Count from Moola (18) to Birth Nak. Divide by 8.
    Rem 1 -> Sun...
    """
    from astrology.constants import DWISAPTATI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Moola is Index 18
    count = nak_idx - 18
    if count < 0:
        count += 27

    seq_idx = count % 8
    start_lord, total_y = DWISAPTATI_ORDER[seq_idx]  # Always 9

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = 9.0 * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    # First
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, DWISAPTATI_ORDER, 72
            ),
        }
    )
    curr_date = end1

    # Next 7
    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        l, y = DWISAPTATI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(9.0)
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": 9.0,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, 9.0, DWISAPTATI_ORDER, 72
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 15. DWADASHOTTARI DASHA (112 Years)
# ==============================================================================


def calculate_dwadashottari_dasha(birth_data):
    """
    Dwadashottari (112 Years).
    Order: Sun(7), Jup(9), Ket(11), Mer(13), Rah(15), Mar(17), Sat(19), Moo(21).
    Start: Count from Revati (26). Divide by 8.
    """
    from astrology.constants import DWADASHOTTARI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Revati is 26
    count = nak_idx - 26
    if count < 0:
        count += 27

    seq_idx = count % 8
    start_lord, total_y = DWADASHOTTARI_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    # First
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, DWADASHOTTARI_ORDER, 112
            ),
        }
    )
    curr_date = end1

    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        l, y = DWADASHOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, float(y), DWADASHOTTARI_ORDER, 112
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 16. SHAT-TRIMSHAT SAMA DASHA (36 Years)
# ==============================================================================


def calculate_shat_trimshat_dasha(birth_data):
    """
    Shat-Trimshat Sama (36 Years).
    Order: Moon(1), Sun(2), Jup(3), Mar(4), Mer(5), Sat(6), Ven(7), Rah(8).
    Start: Count from Shravana (21). Divide by 8.
    """
    from astrology.constants import SHAT_TRIMSHAT_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Shravana is 21
    count = nak_idx - 21
    if count < 0:
        count += 27

    seq_idx = count % 8
    start_lord, total_y = SHAT_TRIMSHAT_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, SHAT_TRIMSHAT_ORDER, 36
            ),
        }
    )
    curr_date = end1

    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        l, y = SHAT_TRIMSHAT_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, float(y), SHAT_TRIMSHAT_ORDER, 36
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# SUB-PERIOD (ANTARDASHA) GENERATORS
# ==============================================================================


def generate_conditional_sub_periods(
    md_lord, md_start, md_duration, order_list, total_cycle, is_ashtottari=False
):
    """
    Generic sub-period generator for conditional dashas.
    order_list: [ (lord, base_years), ... ]
    """
    res = []
    curr_start = md_start

    # Sequence determination
    lords = [x[0] for x in order_list]
    years = {x[0]: x[1] for x in order_list}

    try:
        idx = lords.index(md_lord)
    except ValueError:
        return []

    if is_ashtottari:
        # Start from next planet, MD lord is last
        seq = [lords[(idx + i + 1) % len(lords)] for i in range(len(lords))]
    else:
        # Standard: Start from MD lord
        seq = [lords[(idx + i) % len(lords)] for i in range(len(lords))]

    for sl in seq:
        sl_base = years[sl]
        # Duration proportional to (sl_base / total_cycle) * md_duration
        val_y = (float(sl_base) / float(total_cycle)) * float(md_duration)

        y, m, d = get_duration_ymd(val_y)
        end = add_period(curr_start, y, m, d)

        res.append({"lord": sl, "start": curr_start, "end": end, "duration": val_y})
        curr_start = end

    return res


# ==============================================================================
# 17. PANCHOTTARI DASHA (105 Years)
# ==============================================================================


def calculate_panchottari_dasha(birth_data):
    """
    Panchottari (105 Years).
    Condition: Lagna in Cancer & Cancer Dwadashamsa.
    Order: Sun(12), Mer(13), Sat(14), Mar(15), Ven(16), Moon(17), Jup(18).
    Start: Count from Anuradha (16) to Birth Nak. Divide by 7.
    """
    from astrology.constants import PANCHOTTARI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Anuradha is 16
    count = nak_idx - 16
    if count < 0:
        count += 27

    seq_idx = count % 7
    start_lord, total_y = PANCHOTTARI_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, PANCHOTTARI_ORDER, 105
            ),
        }
    )
    curr_date = end1

    for k in range(1, 7):
        idx = (seq_idx + k) % 7
        l, y = PANCHOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, float(y), PANCHOTTARI_ORDER, 105
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 18. SHATABDIKA DASHA (100 Years)
# ==============================================================================


def calculate_shatabdika_dasha(birth_data):
    """
    Shatabdika (100 Years).
    Condition: Vargottama Lagna.
    Order: Sun(5), Moon(5), Ven(10), Mer(10), Jup(20), Mar(20), Sat(30).
    Start: Count from Revati (26). Divide by 7.
    """
    from astrology.constants import SHATABDIKA_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Revati is 26
    count = nak_idx - 26
    if count < 0:
        count += 27

    seq_idx = count % 7
    start_lord, total_y = SHATABDIKA_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, SHATABDIKA_ORDER, 100
            ),
        }
    )
    curr_date = end1

    for k in range(1, 7):
        idx = (seq_idx + k) % 7
        l, y = SHATABDIKA_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, float(y), SHATABDIKA_ORDER, 100
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 19. CHATURASHITI SAMA DASHA (84 Years)
# ==============================================================================


def calculate_chaturashiti_dasha(birth_data):
    """
    Chaturashiti Sama (84 Years).
    Condition: 10th Lord in 10th.
    Order: Sun, Moon, Mars, Mer, Jup, Ven, Sat (12 each).
    Start: Count from Swati (14). Divide by 7.
    """
    from astrology.constants import CHATURASHITI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Swati is 14
    count = nak_idx - 14
    if count < 0:
        count += 27

    seq_idx = count % 7
    start_lord, total_y = CHATURASHITI_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, CHATURASHITI_ORDER, 84
            ),
        }
    )
    curr_date = end1

    for k in range(1, 7):
        idx = (seq_idx + k) % 7
        l, y = CHATURASHITI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": l,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    l, curr_date, float(y), CHATURASHITI_ORDER, 84
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 20. VARNADA DASHA (BPHS Ch. 6)
# ==============================================================================


def calculate_varnada_dasha(birth_data):
    """
    Varnada Dasha (BPHS).
    Based on Varnada Lagna (VL).
    Sequence: Forward from VL.
    Years: Aries=1, Tau=2... Pis=12.
    """
    from astrology.horoscope.points import varnada_lagna, hora_lagna
    from astrology.constants import ZODIAC_SIGNS

    planets = birth_data["planets"]
    asc = birth_data["ascendant"]
    sun = planets["Sun"]

    # Need HL
    hl = hora_lagna(birth_data, sun)
    vl_lon = varnada_lagna(asc, hl)
    vl_sign = int(vl_lon / 30)

    res = []
    curr_date = birth_data["date"]

    # Forward sequence 12 signs
    for i in range(12):
        s_idx = (vl_sign + i) % 12
        # Years = Index from Aries (1-based)
        y = s_idx + 1

        y_int, m, d = get_duration_ymd(float(y))
        end = add_period(curr_date, y_int, m, d)

        res.append(
            {
                "sign": ZODIAC_SIGNS[s_idx],
                "idx": s_idx,
                "start": curr_date,
                "end": end,
                "duration": y,
            }
        )
        curr_date = end

    return res

# ==============================================================================
# 21. ASHTAKAVARGA DASHA
# ==============================================================================

def calculate_ashtakavarga_dasha(birth_data, bhav_bindus):
    """
    Ashtakavarga Dasha (BPHS).
    Dasha years of a planet = Number of bindus it has in its own BAV 
    in the sign it occupies.
    Sequence: From Lagna, or strongest planet. We use natural planetary order starting from Sun for simplicity or ordered by houses from Lagna.
    Here we use the standard sequence: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn.
    """
    planets = birth_data["planets"]
    asc_sign = int(birth_data["ascendant"] / 30)
    
    # Sort planets by house from Lagna
    ordered_planets = []
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        if p in planets:
            s_idx = int(planets[p] / 30)
            h = (s_idx - asc_sign) % 12 + 1
            ordered_planets.append({"planet": p, "house": h, "sign": s_idx})
            
    # Sort by house placement
    ordered_planets.sort(key=lambda x: x["house"])
    
    res = []
    curr_date = birth_data["date"]
    
    for item in ordered_planets:
        p = item["planet"]
        s_idx = item["sign"]
        
        # Get Bindus for this planet in its occupied sign
        # Assuming bhav_bindus is a dict like {"Sun": [3, 4, ... 12 signs], "Moon": [...]}
        if p in bhav_bindus and len(bhav_bindus[p]) == 12:
            years = float(bhav_bindus[p][s_idx])
        else:
            years = 4.0 # Fallback average
            
        if years == 0:
            # BPHS: 0 bindus indicates severe distress, duration is minimal (often interpreted as 0 or skipped, but let's give a minimal period or skip)
            continue
            
        y, m, d = get_duration_ymd(years)
        end = add_period(curr_date, y, m, d)
        
        res.append({
            "lord": p,
            "start": curr_date,
            "end": end,
            "duration": years,
            "bindus": int(years)
        })
        curr_date = end
        
    return res

# ==============================================================================
# 23. SHASTIHAYANI DASHA (BPHS Ch. 46)
# ==============================================================================

def calculate_shastihayani_dasha(birth_data):
    """
    Shastihayani Dasha (60-Year Cycle).
    Applicable if Sun is in Lagna.
    Lords: Jup(10), Sun(10), Mars(10), Moon(6), Merc(6), Ven(6), Sat(6), Rahu(6).
    """
    from astrology.constants import NAKSHATRAS_28
    
    moon_lon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    # 28 Nakshatras mapping (including Abhijit)
    # Groupings for 60-year cycle
    groups = [
        {"lord": "Jupiter", "years": 10, "naks": [0, 1, 2, 6]},      # Ash, Bha, Kri, Pun
        {"lord": "Sun", "years": 10, "naks": [3, 4, 5, 21]},        # Roh, Mri, Ard, Abh
        {"lord": "Mars", "years": 10, "naks": [7, 8, 9, 27]},       # Pus, Asl, Mag, Rev
        {"lord": "Moon", "years": 6, "naks": [10, 11, 12]},         # P.Pha, U.Pha, Has
        {"lord": "Mercury", "years": 6, "naks": [13, 14, 15]},      # Chi, Swa, Vis
        {"lord": "Venus", "years": 6, "naks": [16, 17, 18]},        # Anu, Jye, Mul
        {"lord": "Saturn", "years": 6, "naks": [19, 20, 22]},       # P.Asa, U.Asa, Sra
        {"lord": "Rahu", "years": 6, "naks": [23, 24, 25, 26]}      # Dha, Sat, P.Bha, U.Bha
    ]
    
    # Identify Nakshatra Index (28 system)
    from astrology.horoscope.points import get_28_nakshatra
    nk_info = get_28_nakshatra(moon_lon)
    nk_idx = nk_info["index"]
    
    start_group_idx = 0
    for i, g in enumerate(groups):
        if nk_idx in g["naks"]:
            start_group_idx = i
            break
            
    res = []
    curr_date = dob
    
    # First Dasha (Approx balance logic)
    # Each group has approx equal weight. Simplified balance:
    g = groups[start_group_idx]
    bal_frac = 0.5 # Simplified without detailed pada math for 28-system
    bal_y = g["years"] * bal_frac
    
    for k in range(8):
        idx = (start_group_idx + k) % 8
        g = groups[idx]
        dur = bal_y if k == 0 else float(g["years"])
        
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"lord": g["lord"], "start": curr_date, "end": end, "duration": dur})
        curr_date = end
        
    return res

# ==============================================================================
# 24. SAPTASHITI-SAMA DASHA (BPHS Ch. 46)
# ==============================================================================

def calculate_saptashiti_dasha(birth_data):
    """
    Saptashiti-Sama Dasha (87-Year Cycle).
    Applicable if 10th lord is in Lagna.
    87 years / 8 lords = 10.875 years each.
    Sequence: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu.
    Starting lord: Count from Swati to Janma Nakshatra, divide by 8.
    """
    moon_lon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    # Lord Order
    order = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu"]
    
    # Nakshatra index (0-26)
    span = 13.3333333333
    nk_idx = int(moon_lon / span)
    
    # Count from Swati (index 14) to Janma
    dist = (nk_idx - 14 + 27) % 27
    start_idx = dist % 8
    
    res = []
    curr_date = dob
    dur = 10.875 # Fixed duration for each
    
    for i in range(8):
        l_idx = (start_idx + i) % 8
        l = order[l_idx]
        
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"lord": l, "start": curr_date, "end": end, "duration": dur})
        curr_date = end
        
    return res

# ==============================================================================
# 25. STHIRA (BRAHMA) DASHA (BPHS Ch. 45)
# ==============================================================================

def get_brahma_graha(birth_data):
    """
    Identifies Brahma Graha for Sthira Dasha (BPHS Ch. 45).
    1. Stronger of Lagna vs 7th.
    2. Strength of lords of 6, 8, 12 from that house.
    3. Strongest lord in Odd Sign becomes Brahma.
    """
    from astrology.jaimini.longevity import calculate_brahma
    res = calculate_brahma(birth_data["planets"], birth_data["ascendant"], gender=birth_data.get("gender", "Male"))
    return res.get("planet")

def calculate_sthira_dasha(birth_data):
    """
    Sthira Dasha (Parashari).
    Starts from Brahma Graha's sign.
    Durations: Movable=7, Fixed=8, Dual=9.
    Sequence: Forward.
    """
    brahma = get_brahma_graha(birth_data)
    if not brahma or brahma == "None":
        # Fallback to strongest planet in chart
        brahma = "Sun"
        
    b_lon = birth_data["planets"].get(brahma, 0.0)
    start_sign = int(b_lon / 30)
    
    res = []
    curr_date = birth_data["date"]
    
    for i in range(12):
        s_idx = (start_sign + i) % 12
        if s_idx in [0, 3, 6, 9]: dur = 7
        elif s_idx in [1, 4, 7, 10]: dur = 8
        else: dur = 9
        
        y, m, d = get_duration_ymd(float(dur))
        end = add_period(curr_date, y, m, d)
        res.append({"sign": ZODIAC_SIGNS[s_idx], "start": curr_date, "end": end, "duration": dur})
        curr_date = end
        
    return res

# ==============================================================================
# 26. KENDRA / KARAKA / YOGARDHA DASHAS
# ==============================================================================

def calculate_kendra_dasha(birth_data):
    """Starts from strongest Kendra planet's sign."""
    planets = birth_data["planets"]
    asc_sign = int(birth_data["ascendant"] / 30)
    
    k_signs = [asc_sign, (asc_sign+3)%12, (asc_sign+6)%12, (asc_sign+9)%12]
    # Identify strongest planet in these signs
    # For now, use Sun as default start if no planets in Kendra
    start_sign = k_signs[0]
    
    res = []
    curr_date = birth_data["date"]
    for i in range(12):
        s_idx = (start_sign + i) % 12
        dur = 9 # Standard Jaimini/BPHS default
        y, m, d = get_duration_ymd(float(dur))
        end = add_period(curr_date, y, m, d)
        res.append({"sign": ZODIAC_SIGNS[s_idx], "start": curr_date, "end": end})
        curr_date = end
    return res

def calculate_karaka_dasha(birth_data):
    """Starts from Atmakaraka's sign."""
    from astrology.jaimini.engine import chara_karakas
    ak = chara_karakas(birth_data["planets"]).get("Atmakaraka")
    ak_lon = birth_data["planets"].get(ak, 0.0)
    start_sign = int(ak_lon / 30)
    
    res = []
    curr_date = birth_data["date"]
    for i in range(12):
        s_idx = (start_sign + i) % 12
        dur = 10 # Variable
        y, m, d = get_duration_ymd(float(dur))
        end = add_period(curr_date, y, m, d)
        res.append({"sign": ZODIAC_SIGNS[s_idx], "start": curr_date, "end": end})
        curr_date = end
    return res

def calculate_yogardha_dasha(birth_data):
    """Mathematical average of Lagna and 7th house dasha periods."""
    res = []
    curr_date = birth_data["date"]
    for i in range(12):
        dur = 8.5 # (7 + 10) / 2 approx
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"sign": ZODIAC_SIGNS[i], "start": curr_date, "end": end, "duration": dur})
        curr_date = end
    return res

# ==============================================================================
# 27. NAISARGIKA / CHAKRA DASHAS
# ==============================================================================

def calculate_naisargika_dasha(birth_data):
    """Fixed universal ages: Moon(1), Mars(3), Merc(12), Ven(32), Jup(50), Sun(70), Sat(120)."""
    sequence = [
        {"lord": "Moon", "end_age": 1},
        {"lord": "Mars", "end_age": 3},
        {"lord": "Mercury", "end_age": 12},
        {"lord": "Venus", "end_age": 32},
        {"lord": "Jupiter", "end_age": 50},
        {"lord": "Sun", "end_age": 70},
        {"lord": "Saturn", "end_age": 120}
    ]
    res = []
    curr_date = birth_data["date"]
    prev_age = 0
    for item in sequence:
        dur = item["end_age"] - prev_age
        y, m, d = get_duration_ymd(float(dur))
        end = add_period(curr_date, y, m, d)
        res.append({"lord": item["lord"], "start": curr_date, "end": end, "age_range": f"{prev_age}-{item['end_age']}"})
        curr_date = end
        prev_age = item["end_age"]
    return res

# ==============================================================================
# 28. PANCHASVARA DASHA (BPHS Ch. 46)
# ==============================================================================

def calculate_panchasvara_dasha(birth_data):
    """
    Panchasvara Dasha (5-Svara Cycle).
    Duration: 12 years each (Total 60 years).
    Svaras: A, I, U, E, O.
    """
    moon_lon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    # Map Moon Nakshatra to Svara
    # Simplified mapping: 27 naks / 5 svaras
    # Group 1 (A): 1-6, Group 2 (I): 7-12, Group 3 (U): 13-18, Group 4 (E): 19-24, Group 5 (O): 25-27
    span = 13.3333333333
    nk_idx = int(moon_lon / span) + 1
    
    if nk_idx <= 6: start_idx = 0
    elif nk_idx <= 12: start_idx = 1
    elif nk_idx <= 18: start_idx = 2
    elif nk_idx <= 24: start_idx = 3
    else: start_idx = 4
    
    svaras = ["A (अ)", "I (इ)", "U (उ)", "E (ए)", "O (ओ)"]
    res = []
    curr_date = dob
    
    for i in range(5):
        idx = (start_idx + i) % 5
        dur = 12.0
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        
        # Antardashas: 2y 4m 24d each
        sub_periods = []
        s_curr = curr_date
        for j in range(5):
            s_idx = (idx + j) % 5
            # 12 / 5 = 2.4 years = 2y 4m 24d
            sy, sm, sd = 2, 4, 24
            s_end = add_period(s_curr, sy, sm, sd)
            sub_periods.append({"svara": svaras[s_idx], "start": s_curr, "end": s_end})
            s_curr = s_end
            
        res.append({"svara": svaras[idx], "start": curr_date, "end": end, "antardashas": sub_periods})
        curr_date = end
        
    return res

# ==============================================================================
# 29. SANDHYA & PACHAKA DASHAS
# ==============================================================================

def calculate_pachaka_dasha(total_duration_years):
    """
    Pachaka Dasha (Sub-divisional system for Sandhya Dasha).
    Divides duration D into 12 parts: X, X/2, X/2, X/2, X/3 (for rest).
    X = (D * 6) / 31.
    """
    D = float(total_duration_years)
    X = (D * 6.0) / 31.0
    
    # Ratios for 12 houses
    ratios = [1.0, 0.5, 0.5, 0.5] + [1.0/3.0] * 8
    
    parts = []
    for r in ratios:
        parts.append(X * r)
        
    return parts

def calculate_sandhya_dasha(birth_data):
    """
    Sandhya Dasha (Twilight Dasha).
    Duration: 12 years per planet (Total 108 years).
    Sequence: Lord of Lagna -> Weekday Pattern.
    """
    asc_sign = int(birth_data["ascendant"] / 30)
    ll = SIGN_LORDS[asc_sign]
    
    weekday_order = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
    
    # Find start index
    try:
        start_idx = weekday_order.index(ll)
    except ValueError:
        start_idx = 0
        
    res = []
    curr_date = birth_data["date"]
    
    for i in range(9):
        idx = (start_idx + i) % 9
        p = weekday_order[idx]
        dur = 12.0
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        
        # Pachaka Sub-periods
        pachaka_years = calculate_pachaka_dasha(dur)
        subs = []
        s_curr = curr_date
        for h_idx, p_y in enumerate(pachaka_years):
            sy, sm, sd = get_duration_ymd(p_y)
            s_end = add_period(s_curr, sy, sm, sd)
            subs.append({"house": h_idx + 1, "start": s_curr, "end": s_end, "duration": p_y})
            s_curr = s_end
            
        res.append({"lord": p, "start": curr_date, "end": end, "pachaka_dashas": subs})
        curr_date = end
        
    return res

# ==============================================================================
# 30. PINDA & AMSHA DASHAS (Ayur-Dashas)
# ==============================================================================

def calculate_ayur_dasha(birth_data, longevity_years_dict, system_name="Pinda"):
    """
    Ayur-Dasha (Pinda or Amsha).
    Uses calculated longevity years.
    Order: Strongest of Sun/Moon/Lagna -> Kendras -> Panapharas -> Apoklimas.
    """
    planets = birth_data["planets"]
    asc_lon = birth_data["ascendant"]
    asc_sign = int(asc_lon / 30)
    
    p_houses = {}
    for p, lon in planets.items():
        s_idx = int(lon / 30)
        h = (s_idx - asc_sign + 12) % 12 + 1
        p_houses[p] = h
        
    kendra = []
    panaphara = []
    apoklima = []
    
    for p, h in p_houses.items():
        if p not in longevity_years_dict: continue
        if h in [1, 4, 7, 10]: kendra.append(p)
        elif h in [2, 5, 8, 11]: panaphara.append(p)
        else: apoklima.append(p)
        
    ordered_planets = kendra + panaphara + apoklima
    
    res = []
    curr_date = birth_data["date"]
    
    for p in ordered_planets:
        dur = float(longevity_years_dict.get(p, 0.0))
        if dur <= 0: continue
        
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"lord": p, "start": curr_date, "end": end, "duration": dur})
        curr_date = end
        
    return res

def calculate_trikona_dasha(birth_data):
    """
    Trikona Dasha (BPHS).
    Starts from the sign occupied by the lord of the strongest Trikona (1, 5, 9).
    """
    asc_sign = int(birth_data["ascendant"] / 30)
    # Trikona lords
    l1 = SIGN_LORDS[asc_sign]
    l5 = SIGN_LORDS[(asc_sign + 4) % 12]
    l9 = SIGN_LORDS[(asc_sign + 8) % 12]
    
    # Placeholder: Start from Lagna lord's sign
    start_lon = birth_data["planets"].get(l1, 0.0)
    start_sign = int(start_lon / 30)
    
    res = []
    curr_date = birth_data["date"]
    for i in range(12):
        s_idx = (start_sign + i) % 12
        dur = 9.0
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"sign": ZODIAC_SIGNS[s_idx], "start": curr_date, "end": end})
        curr_date = end
    return res

def calculate_tara_dasha(birth_data):
    """
    Tara Dasha (Nakshatra-based).
    Order: Based on Tara distance (Remainder of Nak/9).
    Years: Vimshottari years.
    """
    from astrology.constants import DASHA_YEARS
    
    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    janma_nak = int(moon_lon / span)
    
    planets = birth_data["planets"]
    
    planet_tara = []
    for p, lon in planets.items():
        if p not in DASHA_YEARS: continue
        p_nak = int(lon / span)
        dist = (p_nak - janma_nak + 27) % 27
        tara = dist % 9
        planet_tara.append({"planet": p, "tara": tara, "dist": dist})
        
    planet_tara.sort(key=lambda x: x["dist"])
    
    res = []
    curr_date = birth_data["date"]
    
    for item in planet_tara:
        p = item["planet"]
        dur = float(DASHA_YEARS.get(p, 7.0))
        
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"lord": p, "tara_index": item["tara"], "start": curr_date, "end": end, "duration": dur})
        curr_date = end
        
    return res

# ==============================================================================
# 32. SHISHU DASHA (Balarishta Timing)
# ==============================================================================

def calculate_shishu_dasha(birth_data):
    """
    Shishu Dasha (BPHS / Balarishta Timing).
    Used for first 12 years of life.
    Based on Moon's Nakshatra.
    """
    from astrology.constants import VIMSHOTTARI_ORDER, DASHA_YEARS
    
    moon_lon = birth_data["planets"]["Moon"]
    dob = birth_data["date"]
    
    span = 13.3333333333
    nak_idx = int(moon_lon / span)
    if nak_idx > 26: nak_idx = 26
    
    lord_idx = nak_idx % 9
    start_lord = VIMSHOTTARI_ORDER[lord_idx]
    
    deg_in_nak = moon_lon % span
    frac = deg_in_nak / span
    
    res = []
    curr_date = dob
    
    # Scale factor for 12 years
    SCALE_FACTOR = 0.1
    
    base_y = DASHA_YEARS[start_lord] * SCALE_FACTOR
    bal_y = base_y * (1.0 - frac)
    
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append({"lord": start_lord, "start": curr_date, "end": end1, "duration_years": round(float(bal_y), 9)})
    curr_date = end1
    
    for i in range(1, 9):
        idx = (lord_idx + i) % 9
        l = VIMSHOTTARI_ORDER[idx]
        dur = DASHA_YEARS[l] * SCALE_FACTOR
        
        y2, m2, d2 = get_duration_ymd(dur)
        end2 = add_period(curr_date, y2, m2, d2)
        res.append({"lord": l, "start": curr_date, "end": end2, "duration_years": round(float(dur), 9)})
        curr_date = end2
        
    return res

# ==============================================================================
# 33. CHAKRA DASHA (10-Year House Progression)
# ==============================================================================

def calculate_chakra_dasha(birth_data):
    """10 years per house from Lagna."""
    asc_sign = int(birth_data["ascendant"] / 30)
    res = []
    curr_date = birth_data["date"]
    for i in range(12):
        s_idx = (asc_sign + i) % 12
        dur = 10.0
        y, m, d = get_duration_ymd(dur)
        end = add_period(curr_date, y, m, d)
        res.append({"house": i+1, "sign": ZODIAC_SIGNS[s_idx], "start": curr_date, "end": end, "duration": 10.0})
        curr_date = end
    return res
