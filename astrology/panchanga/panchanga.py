import datetime

from astrology.constants import (
    CHARA_KARANAS,
    HINDU_MONTHS,
    NAKSHATRA_NAMES,
    RITU_MONTH_MAPPING,
    RITU_NAMES,
    SAMVATSARA_NAMES,
    STHIRA_KARANAS,
    TITHI_NAMES,
    VARA_NAMES,
    VIMSHOTTARI_ORDER,
    YOGA_NAMES,
)
from astrology.enums import Paksha, Tithi, Vara
from astrology.zodiac_division import nakshatra_index, nakshatra_pada
from astronomy.ephemeris import get_planets, normalize
from astronomy.sun_times import get_birth_datetime, get_sunrise_sunset

# ==============================================================================
# ELEMENT CALCULATORS
# ==============================================================================


def get_nakshatra_info(longitude):
    nak_idx = nakshatra_index(longitude)
    return (
        NAKSHATRA_NAMES[nak_idx],
        nakshatra_pada(longitude),
        VIMSHOTTARI_ORDER[nak_idx % 9],
    )


def get_karana(sun_lon, moon_lon):
    t_angle = normalize(moon_lon - sun_lon)
    num = min(60, int(t_angle / 6) + 1)
    return (
        STHIRA_KARANAS[num] if num in STHIRA_KARANAS else CHARA_KARANAS[(num - 2) % 7]
    ), num


def calculate_tithi(sun_lon, moon_lon):
    diff = normalize(moon_lon - sun_lon)
    num = int(diff / 12) + 1
    tithi = Tithi(num)
    paksha = tithi.get_paksha()
    return {
        "index": num,
        "name": tithi.get_name(),
        "paksha": "Shukla" if paksha == Paksha.Shukla else "Krishna",
        "paksha_name": paksha.get_name(),
        "fraction_left": 1.0 - ((diff % 12) / 12.0),
    }


def calculate_yoga(sun_lon, moon_lon):
    idx = min(26, int(normalize(sun_lon + moon_lon) / 13.3333333333))
    return {"index": idx + 1, "name": YOGA_NAMES[idx]}


def calculate_vara(birth_data):
    sr, ss = get_sunrise_sunset(birth_data)
    dt = get_birth_datetime(birth_data)
    actual = dt + datetime.timedelta(
        days=(-1 if int(dt.timestamp()) < int(sr.timestamp()) else 0)
    )
    v_idx = (actual.weekday() + 1) % 7
    return {"index": v_idx, "name": Vara(v_idx).get_name()}


# ==============================================================================
# CALENDAR LOGIC
# ==============================================================================


def get_ayana(sun_lon):
    return "Southward Course" if 90 <= sun_lon < 270 else "Northward Course"


def get_ritu(sun_lon):
    s_idx = int(sun_lon / 30)
    names = ["Spring", "Summer", "Monsoon", "Autumn", "Pre-winter", "Winter"]
    return names[RITU_MONTH_MAPPING.get(s_idx, 0)]


# Bārhaspatya model keys (panchang-core 11.0.0 parity).
MODEL_CLASSICAL_SS = "classical_ss"
MODEL_GRAHALAGHAVA = "grahalaghava"
MODEL_MAKARANDA = "makaranda"
MODEL_MODERN_EPHEMERIS = "modern_ephemeris"
DEFAULT_BRIHASPATI_MODEL = MODEL_CLASSICAL_SS
STATUS_CANONICAL = "canonical"
STATUS_EXPERIMENTAL = "experimental"
STATUS_ASTRONOMICAL_COMPARATOR = "astronomical_comparator"
FAMILY_TRADITIONAL_BARHASPATYA = "traditional_barhaspatya"
FAMILY_TRADITIONAL_MEAN_JUPITER = "traditional_mean_jupiter"
FAMILY_MODERN_EPHEMERIS = "modern_ephemeris"


def get_samvat(year, month):
    """Civil Gregorian approximation only (month ≥ April).

    Do **not** use for day/month Hindu_Calendar labels. Prefer
    :func:`resolve_era_years_from_amanta_context` or values already present on
    the Hindu_Calendar / hindu_calendar payload (Amānta / Chaitradi).
    """
    adj = 0 if month >= 4 else -1
    return {"Vikram_Samvat": year + 57 + adj, "Saka_Samvat": year - 78 + adj}


def era_years_from_hindu_calendar(calendar: dict | None) -> dict | None:
    """Read Amānta-resolved era years from a Hindu_Calendar map, if present."""
    if not calendar:
        return None
    vikram = calendar.get("Vikram_Samvat")
    if vikram is None:
        return None
    vikram = int(vikram)
    saka = calendar.get("Saka_Samvat")
    kali = calendar.get("Kali_Samvat")
    gujarati = calendar.get("Gujarati_Samvat")
    amanta_index = int(calendar.get("Amanta_Index") or 0)
    return {
        "Vikram_Samvat": vikram,
        "Saka_Samvat": int(saka) if saka is not None else vikram - 135,
        "Kali_Samvat": int(kali) if kali is not None else get_kali_samvat(vikram),
        "Gujarati_Samvat": (
            int(gujarati)
            if gujarati is not None
            else get_gujarati_samvat(vikram, amanta_index)
        ),
    }


def resolve_chaitradi_vikram_samvat(amanta_month_start, amanta_index: int) -> int:
    """
    Chaitradi Vikram from current Amānta month start (local datetime).

    Matches panchang-core / calendar-period windows: Māgha–Phālguna (index ≥ 9)
    starting in Jan–Mar use year+56; otherwise year+57. Chaitra Śukla Pratipadā
    therefore opens the new Vikram year.
    """
    year = int(amanta_month_start.year)
    month = int(amanta_month_start.month)
    if int(amanta_index) >= 9 and month <= 3:
        return year + 56
    return year + 57


def resolve_era_years_from_amanta_context(
    amanta_month_start, amanta_index: int
) -> dict:
    """Full era-year block for day/month Hindu_Calendar (period-window parity)."""
    vikram = resolve_chaitradi_vikram_samvat(amanta_month_start, amanta_index)
    return {
        "Vikram_Samvat": vikram,
        "Saka_Samvat": vikram - 135,
        "Kali_Samvat": get_kali_samvat(vikram),
        "Gujarati_Samvat": get_gujarati_samvat(vikram, amanta_index),
    }


def get_samvatsara(v_samvat):
    """Southern continuous 60-name cycle (Shaka / Ugadi-linked bare name)."""
    return get_samvatsara_south(v_samvat)


def get_samvatsara_south(v_samvat):
    # Equivalent to (Saka + 11) % 60 because Vikram − Saka = 135.
    return SAMVATSARA_NAMES[(v_samvat - 135 + 11) % 60]


def get_hindu_month(sun_lon, moon_lon, paksha="Shukla"):
    base = (int(sun_lon / 30) + 1) % 12
    am = base if paksha == "Shukla" else (base - 1) % 12
    return {
        "Amanta": HINDU_MONTHS[am],
        "Purnimanta": HINDU_MONTHS[base],
        "Amanta_Index": am,
        "Purnimanta_Index": base,
    }


def get_kali_samvat(v_samvat):
    return v_samvat + 3044


def get_gujarati_samvat(v_samvat, m_idx):
    return v_samvat - 1 if m_idx < 7 else v_samvat


def get_samvatsara_north(v_samvat):
    """Northern Chaitradi Vikram era-linked name (VS 2083 → Siddharthi)."""
    return SAMVATSARA_NAMES[(v_samvat + 9) % 60]


def get_samvatsara_gujarati(gujarati_samvat):
    """Gujarati Kartika New Year year-name (Gujarati 2082 → Pingala)."""
    return SAMVATSARA_NAMES[(gujarati_samvat + 8) % 60]


def get_samvatsara_brihaspati(date, model: str | None = None):
    """
    Mean-Bṛhaspati (mean-Jovian) name for a civil date.

    Default model classical_ss uses the package continuous approx:
    transition ≈ 21 April (md ≥ 421). Epoch year 1973 → index 0 so that
    2026 after 21 Apr → Raudri and before → Siddharthi.

    Optional model keys are accepted for API parity with panchang-core 11.0.0;
    non-classical models currently share the same continuous name spine
    (full projection engines live in panchang-core PHP).
    """
    _ = model or DEFAULT_BRIHASPATI_MODEL
    if hasattr(date, "month") and hasattr(date, "day") and hasattr(date, "year"):
        year = int(date.year)
        month_day = int(date.month) * 100 + int(date.day)
    else:
        # Accept ISO date string YYYY-MM-DD
        parts = str(date)[:10].split("-")
        year = int(parts[0])
        month_day = int(parts[1]) * 100 + int(parts[2])
    effective_year = year if month_day >= 421 else year - 1
    return SAMVATSARA_NAMES[(effective_year - 1973) % 60]


def build_samvatsara_calendar_fields(
    vikram_samvat, saka_samvat, gujarati_samvat, date=None, model: str | None = None
):
    """Full regional Saṃvatsara block for Hindu_Calendar payloads (11.0.0 parity)."""
    brihaspati_model = (
        model or DEFAULT_BRIHASPATI_MODEL
    ).strip().lower() or DEFAULT_BRIHASPATI_MODEL
    if brihaspati_model in ("classical", "ss", "default"):
        brihaspati_model = MODEL_CLASSICAL_SS
    south = get_samvatsara_south(vikram_samvat)
    north = get_samvatsara_north(vikram_samvat)
    gujarati = get_samvatsara_gujarati(gujarati_samvat)
    brihaspati = (
        get_samvatsara_brihaspati(date, brihaspati_model) if date is not None else None
    )
    north_display = (
        north
        if brihaspati is None or north == brihaspati
        else f"{north} / {brihaspati}"
    )
    model_status = STATUS_CANONICAL
    model_family = FAMILY_TRADITIONAL_BARHASPATYA
    if brihaspati_model in (MODEL_MAKARANDA, MODEL_GRAHALAGHAVA):
        model_status = STATUS_EXPERIMENTAL
        model_family = FAMILY_TRADITIONAL_MEAN_JUPITER
    elif brihaspati_model == MODEL_MODERN_EPHEMERIS:
        model_status = STATUS_ASTRONOMICAL_COMPARATOR
        model_family = FAMILY_MODERN_EPHEMERIS

    return {
        "Samvatsara": south,
        "Samvatsara_South": south,
        "Samvatsara_South_Prefix": "South",
        "Samvatsara_North": north,
        "Samvatsara_Brihaspati": brihaspati,
        "Samvatsara_Brihaspati_Model": brihaspati_model,
        "Samvatsara_Brihaspati_Model_Status": model_status,
        "Samvatsara_North_Display": north_display,
        "Samvatsara_Gujarati": gujarati,
        "Samvatsara_Systems": {
            "south_shaka": {
                "region": "South",
                "era": "Shaka",
                "era_year": saka_samvat,
                "name": south,
                "system": "south_lunisolar_continuous",
            },
            "north_vikram": {
                "region": "North",
                "era": "Vikram_Chaitradi",
                "era_year": vikram_samvat,
                "name": north,
                "system": "north_lunisolar",
            },
            "north_brihaspati": {
                "region": "North/Classical",
                "era": "Barhaspatya_Mean_Sign",
                "era_year": None,
                "name": brihaspati,
                "system": "barhaspatya_mean_sign",
                "model": brihaspati_model,
                "model_status": model_status,
                "model_family": model_family,
            },
            "gujarati_vikram": {
                "region": "Gujarat",
                "era": "Gujarati_Vikram",
                "era_year": gujarati_samvat,
                "name": gujarati,
                "system": "gujarati_lunisolar",
            },
        },
    }


# ==============================================================================
# MAIN PANCHANGA
# ==============================================================================


def get_panchanga(sun_lon, moon_lon, birth_data):
    tithi, vara, yoga, karana = (
        calculate_tithi(sun_lon, moon_lon),
        calculate_vara(birth_data),
        calculate_yoga(sun_lon, moon_lon),
        get_karana(sun_lon, moon_lon),
    )
    nak = get_nakshatra_info(moon_lon)
    sr, ss = get_sunrise_sunset(birth_data)
    dt = get_birth_datetime(birth_data)
    rel_sr = sr
    rel_ss = ss
    if dt < sr:
        prev_date = (dt - datetime.timedelta(days=1)).date()
        rel_sr, rel_ss = get_sunrise_sunset(
            {
                "year": prev_date.year,
                "month": prev_date.month,
                "day": prev_date.day,
                "timezone": birth_data["timezone"],
                "latitude": birth_data["latitude"],
                "longitude": birth_data["longitude"],
            }
        )
        next_sr = sr
    else:
        next_date = (dt + datetime.timedelta(days=1)).date()
        next_sr, _ = get_sunrise_sunset(
            {
                "year": next_date.year,
                "month": next_date.month,
                "day": next_date.day,
                "timezone": birth_data["timezone"],
                "latitude": birth_data["latitude"],
                "longitude": birth_data["longitude"],
            }
        )

    # 1. Dynamic 30-Ghati Clock (Dinamana = 30 Gh, Ratrimana = 30 Gh)
    if dt <= rel_ss:
        dinamana = (rel_ss - rel_sr).total_seconds()
        elapsed = (dt - rel_sr).total_seconds()
        total_30 = 30.0 * (elapsed / dinamana) if dinamana > 0 else 0.0
    else:
        ratrimana = (next_sr - rel_ss).total_seconds()
        elapsed = (dt - rel_ss).total_seconds()
        total_30 = 30.0 + 30.0 * (elapsed / ratrimana) if ratrimana > 0 else 30.0

    # 2. Dynamic 60-Ghati Clock (Ahoratri = 60 Gh, Sunrise to next Sunrise)
    ahoratri = (next_sr - rel_sr).total_seconds()
    elapsed_ahoratri = (dt - rel_sr).total_seconds()
    total_60 = 60.0 * (elapsed_ahoratri / ahoratri) if ahoratri > 0 else 0.0

    def extract_ghati_parts(total_gh):
        norm = total_gh % 60.0
        if norm < 0:
            norm += 60.0
        gh = int(norm)
        rem_gh = norm - gh
        tot_pl = rem_gh * 60.0
        pl = int(tot_pl)
        rem_pl = tot_pl - pl
        vp = int(round(rem_pl * 60.0))
        if vp >= 60:
            vp = 0
            pl += 1
        if pl >= 60:
            pl = 0
            gh = (gh + 1) % 60
        return {
            "ghati": gh,
            "pala": pl,
            "vipala": vp,
            "formatted": f"{gh:02d}:{pl:02d}:{vp:02d}",
        }

    parts_30 = extract_ghati_parts(total_30)
    parts_60 = extract_ghati_parts(total_60)

    # Calculate Sun at Sunrise
    # dictionary for get_planets
    sr_dict = {
        "year": rel_sr.year,
        "month": rel_sr.month,
        "day": rel_sr.day,
        "hour": rel_sr.hour,
        "minute": rel_sr.minute,
        "second": rel_sr.second,
        "timezone": birth_data["timezone"],
        "latitude": birth_data["latitude"],
        "longitude": birth_data["longitude"],
    }
    sr_planets = get_planets(sr_dict)
    sun_at_sunrise = sr_planets["Sun"]
    moon_at_sunrise = sr_planets["Moon"]  # For Sree Lagna

    return {
        "Tithi": tithi,
        "Vara": vara,
        "Nakshatra": {"name": nak[0], "pada": nak[1], "lord": nak[2]},
        "Yoga": yoga,
        "Karana": {"name": karana[0], "index": karana[1]},
        "Sunrise": rel_sr.strftime("%H:%M:%S"),
        "Sunset": rel_ss.strftime("%H:%M:%S"),
        "Ishtkaal": parts_30["formatted"],
        "Ishtkaal_30": parts_30["formatted"],
        "Ishtkaal_30_Parts": {
            "ghati": parts_30["ghati"],
            "pala": parts_30["pala"],
            "vipala": parts_30["vipala"],
        },
        "Ishtkaal_60": parts_60["formatted"],
        "Ishtkaal_60_Parts": {
            "ghati": parts_60["ghati"],
            "pala": parts_60["pala"],
            "vipala": parts_60["vipala"],
        },
        "Ishtkaal_Parts": {
            "ghati": parts_30["ghati"],
            "pala": parts_30["pala"],
            "vipala": parts_30["vipala"],
        },
        "sun_sunrise_lon": sun_at_sunrise,
        "moon_sunrise_lon": moon_at_sunrise,
        "sunrise_hm": (rel_sr.hour, rel_sr.minute),
        "sunrise_dt": rel_sr,
        "sunset_dt": rel_ss,
        "next_sunrise_dt": next_sr,
    }


def is_vishti_karana(sun_lon, moon_lon):
    # Vishti is the 7th Karana names (Bhadra is another name for it)
    # It occurs in half of certain tithis.
    # Total karanas = 60.
    _, idx = get_karana(sun_lon, moon_lon)
    return idx in [8, 15, 22, 29, 36, 43, 50, 57]


# ==============================================================================
# MUHURTA (ELECTIONAL) MATHEMATICS
# ==============================================================================


def calculate_panchaka_rahita(
    tithi_num: int, vara_num: int, nak_num: int, lagna_num: int
) -> dict:
    """
    Calculates Panchaka Rahita for determining the auspiciousness of a Muhurta (time selection).
    Sum = Tithi (1-30) + Vara (1=Sun...7=Sat) + Nakshatra (1-27) + Lagna (1-12)
    Remainder = Sum % 9.

    Interpretations of Remainder:
    0 or 8: Auspicious (Nish-Panchaka / No Dosha)
    1: Mrityu Panchaka (Death/Danger)
    2: Agni Panchaka (Fire/Loss)
    4: Raja Panchaka (Troublemaker/State issues)
    6: Chora Panchaka (Theft/Fraud)
    7: Roga Panchaka (Disease)
    3, 5: Auspicious (Good)
    """
    total = tithi_num + vara_num + nak_num + lagna_num
    r = total % 9

    doshas = {
        1: ("Mrityu Panchaka", "Highly Inauspicious - Danger"),
        2: ("Agni Panchaka", "Inauspicious - Risk of Fire/Loss"),
        4: ("Raja Panchaka", "Inauspicious - Administrative/State Troubles"),
        6: ("Chora Panchaka", "Inauspicious - Risk of Theft"),
        8: ("Roga Panchaka", "Inauspicious - Disease/Illness"),
    }

    if r in doshas:
        name, desc = doshas[r]
        is_good = False
    elif r == 0:
        name = "Nish-Panchaka"
        desc = "Extremely Auspicious - Flawless"
        is_good = True
    else:  # 3, 5, 7
        name = "Shubha Panchaka"
        desc = "Auspicious"
        is_good = True

    return {
        "sum": total,
        "remainder": r,
        "panchaka_name": name,
        "description": desc,
        "is_auspicious": is_good,
    }


def check_21_mahadoshas(t_planets: dict, asc_lon: float, asc_sign: int) -> list:
    """
    Evaluates a given moment against a subset of the classical 21 Mahadoshas for Muhurta.
    Returns a list of active doshas. If empty, the Muhurta is mathematically clean of these core flaws.
    """
    from astrology.core import get_sign

    active_doshas = []

    # Pre-calculate sign placements
    signs = {p: get_sign(lon) for p, lon in t_planets.items()}

    def get_house(p_sign):
        return (p_sign - asc_sign + 12) % 12 + 1

    houses = {p: get_house(s) for p, s in signs.items()}

    # 1. Bhrigu Shatka (Venus in 6th house is an absolute flaw for marriages/starts)
    if houses.get("Venus") == 6:
        active_doshas.append(
            {
                "name": "Bhrigu Shatka",
                "desc": "Venus in 6th House. Disastrous for partnerships.",
                "severity": "High",
            }
        )

    # 2. Kujasthama (Mars in 8th house)
    if houses.get("Mars") == 8:
        active_doshas.append(
            {
                "name": "Kujasthama",
                "desc": "Mars in 8th House. Indicates accidents or sudden breaks.",
                "severity": "High",
            }
        )

    # 3. Karthari Dosha (Malefics in 12th and 2nd houses flanking the Lagna)
    malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
    has_malefic_2nd = any(houses.get(m) == 2 for m in malefics)
    has_malefic_12th = any(houses.get(m) == 12 for m in malefics)
    if has_malefic_2nd and has_malefic_12th:
        active_doshas.append(
            {
                "name": "Karthari Dosha",
                "desc": "Lagna is hemmed between malefics in 2nd and 12th.",
                "severity": "High",
            }
        )

    # 4. Sagraha Chandra (Moon conjunct any planet)
    if "Moon" in signs:
        m_sign = signs["Moon"]
        conjunct = [
            p
            for p, s in signs.items()
            if p != "Moon" and p not in ["Rahu", "Ketu"] and s == m_sign
        ]
        if conjunct:
            active_doshas.append(
                {
                    "name": "Sagraha Chandra",
                    "desc": f"Moon conjunct {', '.join(conjunct)}. Mental stress/instability.",
                    "severity": "Medium",
                }
            )

    # 5. Udayasta Shuddhi constraint (1st and 7th house should ideally be benefic or empty)
    malefics_in_1_7 = [m for m in malefics if houses.get(m) in [1, 7]]
    if malefics_in_1_7:
        active_doshas.append(
            {
                "name": "Udayasta Ashuddhi",
                "desc": f"Malefics {', '.join(malefics_in_1_7)} in Ascendant or 7th house.",
                "severity": "Medium",
            }
        )

    return active_doshas


def calculate_kunda_lagna(asc_lon: float) -> dict:
    """
    Calculates Kunda Lagna for Birth Time Rectification.
    Formula: (Ascendant Longitude in Degrees * 81) % 360.
    The resulting point must fall in the Birth Nakshatra or its trines (1, 10, 19).
    Precision: 9 Decimals.
    """
    kunda_val = (asc_lon * 81.0) % 360.0

    # Identify Nakshatra
    nak_name, pada, lord = get_nakshatra_info(kunda_val)

    return {
        "kunda_longitude": kunda_val,
        "nakshatra": nak_name,
        "pada": pada,
        "lord": lord,
        "formula": "(Asc * 81) % 360",
    }


class PanchangaEngine:
    @staticmethod
    def calculate_tithi(sun_lon, moon_lon):
        return calculate_tithi(sun_lon, moon_lon)

    @staticmethod
    def get_karana(sun_lon, moon_lon):
        return get_karana(sun_lon, moon_lon)

    @staticmethod
    def calculate_yoga(sun_lon, moon_lon):
        return calculate_yoga(sun_lon, moon_lon)

    @staticmethod
    def get_nakshatra_info(moon_lon):
        return get_nakshatra_info(moon_lon)

    @staticmethod
    def calculate_vara(birth_data, sun_service=None):
        if sun_service:
            sr, ss = sun_service.get_sunrise_sunset(birth_data)
        else:
            sr, ss = get_sunrise_sunset(birth_data)
        dt = get_birth_datetime(birth_data)
        actual = dt + datetime.timedelta(
            days=(-1 if int(dt.timestamp()) < int(sr.timestamp()) else 0)
        )
        v_idx = (actual.weekday() + 1) % 7
        return {"index": v_idx, "name": Vara(v_idx).get_name()}

    @staticmethod
    def get_samvat(y, m):
        return get_samvat(y, m)

    @staticmethod
    def resolve_chaitradi_vikram_samvat(amanta_month_start, amanta_index):
        return resolve_chaitradi_vikram_samvat(amanta_month_start, amanta_index)

    @staticmethod
    def resolve_era_years_from_amanta_context(amanta_month_start, amanta_index):
        return resolve_era_years_from_amanta_context(amanta_month_start, amanta_index)

    @staticmethod
    def era_years_from_hindu_calendar(calendar):
        return era_years_from_hindu_calendar(calendar)

    @staticmethod
    def get_samvatsara(v):
        return get_samvatsara(v)

    @staticmethod
    def get_samvatsara_south(v):
        return get_samvatsara_south(v)

    @staticmethod
    def get_samvatsara_north(v):
        return get_samvatsara_north(v)

    @staticmethod
    def get_samvatsara_gujarati(v):
        return get_samvatsara_gujarati(v)

    @staticmethod
    def get_samvatsara_brihaspati(date, model=None):
        return get_samvatsara_brihaspati(date, model=model)

    @staticmethod
    def build_samvatsara_calendar_fields(
        vikram_samvat, saka_samvat, gujarati_samvat, date=None, model=None
    ):
        return build_samvatsara_calendar_fields(
            vikram_samvat,
            saka_samvat,
            gujarati_samvat,
            date=date,
            model=model,
        )

    @staticmethod
    def get_kali_samvat(v):
        return get_kali_samvat(v)

    @staticmethod
    def get_gujarati_samvat(v, m):
        return get_gujarati_samvat(v, m)

    @staticmethod
    def get_ritu(s):
        return get_ritu(s)

    @staticmethod
    def get_ayana(s):
        return get_ayana(s)

    @staticmethod
    def is_vishti_karana(s, m):
        return is_vishti_karana(s, m)

    @staticmethod
    def calculate_panchaka_rahita(t, v, n, l):
        return calculate_panchaka_rahita(t, v, n, l)
