import datetime
from astrology.constants import VARA_NAMES


def calculate_hora(
    sunrise_dt: datetime.datetime,
    sunset_dt: datetime.datetime,
    next_sunrise_dt: datetime.datetime,
    current_dt: datetime.datetime,
    vara_idx: int,
) -> dict:
    """
    Calculates the Planetary Hora (Hour) with precision using 'Unequal Hours'.

    1. Day Horas: (Sunset - Sunrise) / 12
    2. Night Horas: (Next Sunrise - Sunset) / 12

    Sequence (Graha Krama per Surya Siddhanta): Sun, Venus, Mercury, Moon, Saturn, Jupiter, Mars.
    The first Hora of the day is ruled by the Lord of the Weekday (Vara).
    """
    # Graha Krama for Hora (as per Surya Siddhanta / BPHS)
    planets_order = ["Sun", "Venus", "Mercury", "Moon", "Saturn", "Jupiter", "Mars"]

    # Map Vara Index (0=Sun, 1=Mon...6=Sat) to its Ruler
    week_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    start_planet = week_planets[vara_idx]
    start_idx = planets_order.index(start_planet)

    is_day = sunrise_dt <= current_dt < sunset_dt

    if is_day:
        duration_total = (sunset_dt - sunrise_dt).total_seconds()
        elapsed = (current_dt - sunrise_dt).total_seconds()
        hora_duration = round(duration_total / 12.0, 9)
        hora_idx = int(elapsed // hora_duration) + 1
        base_offset = 0
    else:
        duration_total = (next_sunrise_dt - sunset_dt).total_seconds()
        elapsed = (current_dt - sunset_dt).total_seconds()
        if elapsed < 0:
            # Handle before sunrise case if caller didn't normalize
            pass

        hora_duration = round(duration_total / 12.0, 9)
        hora_idx = int(elapsed // hora_duration) + 1
        base_offset = 12

    if hora_idx > 12:
        hora_idx = 12

    total_hours_passed = base_offset + (hora_idx - 1)
    current_ruler = planets_order[(start_idx + total_hours_passed) % 7]

    return {
        "hora_number": base_offset + hora_idx,
        "is_day_hora": is_day,
        "ruler": current_ruler,
        "hora_duration_seconds": hora_duration,
        "hora_duration_minutes": round(hora_duration / 60.0, 2),
    }


def calculate_chogadiya(
    sunrise_dt: datetime.datetime,
    sunset_dt: datetime.datetime,
    next_sunrise_dt: datetime.datetime,
    current_dt: datetime.datetime,
    vara_idx: int,
) -> dict:
    """
    Calculates Chogadiya with 9-decimal precision for durations.
    8 divisions for Day, 8 for Night.
    """
    is_day = sunrise_dt <= current_dt < sunset_dt

    if is_day:
        duration_total = (sunset_dt - sunrise_dt).total_seconds()
        elapsed = (current_dt - sunrise_dt).total_seconds()
        mode = "Day"
    else:
        duration_total = (next_sunrise_dt - sunset_dt).total_seconds()
        elapsed = (current_dt - sunset_dt).total_seconds()
        mode = "Night"

    div_duration = round(duration_total / 8.0, 9)
    div_idx = int(elapsed // div_duration)
    if div_idx >= 8:
        div_idx = 7

    day_seq = {
        0: ["Udveg", "Chal", "Labh", "Amrit", "Kaal", "Shubh", "Rog", "Udveg"],  # Sun
        1: ["Amrit", "Kaal", "Shubh", "Rog", "Udveg", "Chal", "Labh", "Amrit"],  # Mon
        2: ["Rog", "Udveg", "Chal", "Labh", "Amrit", "Kaal", "Shubh", "Rog"],  # Tue
        3: ["Chal", "Labh", "Amrit", "Kaal", "Shubh", "Rog", "Udveg", "Chal"],  # Wed
        4: ["Shubh", "Rog", "Udveg", "Chal", "Labh", "Amrit", "Kaal", "Shubh"],  # Thu
        5: ["Chal", "Labh", "Amrit", "Kaal", "Shubh", "Rog", "Udveg", "Chal"],  # Fri
        6: ["Kaal", "Shubh", "Rog", "Udveg", "Chal", "Labh", "Amrit", "Kaal"],  # Sat
    }

    night_seq = {
        0: [
            "Shubh",
            "Amrit",
            "Chal",
            "Labh",
            "Udveg",
            "Shubh",
            "Amrit",
            "Chal",
        ],  # Sun Night
        1: [
            "Chal",
            "Labh",
            "Amrit",
            "Kaal",
            "Shubh",
            "Rog",
            "Udveg",
            "Chal",
        ],  # Mon Night
        2: [
            "Kaal",
            "Shubh",
            "Rog",
            "Udveg",
            "Chal",
            "Labh",
            "Amrit",
            "Kaal",
        ],  # Tue Night
        3: [
            "Udveg",
            "Chal",
            "Labh",
            "Amrit",
            "Kaal",
            "Shubh",
            "Rog",
            "Udveg",
        ],  # Wed Night
        4: [
            "Amrit",
            "Kaal",
            "Shubh",
            "Rog",
            "Udveg",
            "Chal",
            "Labh",
            "Amrit",
        ],  # Thu Night
        5: [
            "Rog",
            "Udveg",
            "Chal",
            "Labh",
            "Amrit",
            "Kaal",
            "Shubh",
            "Rog",
        ],  # Fri Night
        6: [
            "Chal",
            "Labh",
            "Amrit",
            "Kaal",
            "Shubh",
            "Rog",
            "Udveg",
            "Chal",
        ],  # Sat Night
    }

    seq = (day_seq if is_day else night_seq).get(vara_idx, day_seq[0])
    name = seq[div_idx]

    return {
        "mode": mode,
        "division": div_idx + 1,
        "name": name,
        "is_auspicious": name in ["Amrit", "Shubh", "Labh"],
        "division_duration_minutes": round(div_duration / 60.0, 2),
    }


def calculate_bad_times(
    sunrise_dt: datetime.datetime, sunset_dt: datetime.datetime, vara_idx: int
) -> dict:
    """
    Rahu Kaal, Gulika, Yamaganda with 1/8th day precision.
    """
    day_duration = (sunset_dt - sunrise_dt).total_seconds()
    part = round(day_duration / 8.0, 9)

    rahu_parts = {1: 2, 2: 7, 3: 5, 4: 6, 5: 4, 6: 3, 0: 8}
    gulika_parts = {1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1, 0: 7}
    yama_parts = {1: 4, 2: 3, 3: 2, 4: 1, 5: 7, 6: 6, 0: 5}

    def get_time(p_idx):
        start = sunrise_dt + datetime.timedelta(seconds=(p_idx - 1) * part)
        end = start + datetime.timedelta(seconds=part)
        return {
            "start": start.strftime("%H:%M:%S"),
            "end": end.strftime("%H:%M:%S"),
            "duration_min": round(part / 60.0, 2),
        }

    return {
        "Rahu_Kaal": get_time(rahu_parts[vara_idx]),
        "Gulika": get_time(gulika_parts[vara_idx]),
        "Yamaganda": get_time(yama_parts[vara_idx]),
    }


# =============================================================================
# NAVATARA (Nine Stars) — Tarabala System
# Source: Muhūrta Chintāmaṇi, Nārada Saṁhitā, Kālaprakāśikā
# =============================================================================
NAVATARA_NAMES = {
    1: {
        "name": "Janma",
        "english": "Birth Star",
        "nature": "Neutral",
        "auspicious": False,
    },
    2: {
        "name": "Sampat",
        "english": "Wealth Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    3: {
        "name": "Vipat",
        "english": "Danger Star",
        "nature": "Inauspicious",
        "auspicious": False,
    },
    4: {
        "name": "Kshema",
        "english": "Well-being Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    5: {
        "name": "Pratyak",
        "english": "Obstruction Star",
        "nature": "Inauspicious",
        "auspicious": False,
    },
    6: {
        "name": "Sadhana",
        "english": "Achievement Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    7: {
        "name": "Naidhana",
        "english": "Destruction Star",
        "nature": "Very Inauspicious",
        "auspicious": False,
    },
    8: {
        "name": "Mitra",
        "english": "Friendly Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    9: {
        "name": "Parama Mitra",
        "english": "Best Friend Star",
        "nature": "Most Auspicious",
        "auspicious": True,
    },
}


def calculate_tarabala(birth_nak_idx: int, transit_nak_idx: int) -> dict:
    """
    Calculates Tarabala (Star Strength) using the Navatara system.
    Source: Muhūrta Chintāmaṇi, Nārada Saṁhitā

    Formula:
    1. Count Nakshatras from birth Nakshatra to transit Nakshatra (inclusive)
    2. Divide by 9 → remainder = Tara number (0 remainder = 9th Tara)
    3. Tara 2,4,6,8,9 = Auspicious; 1,3,5,7 = Inauspicious

    Paryaya (Navakam) rules for rejection:
    - Janma Tara in 1st Paryaya (Nak 1-9) → reject
    - Vipat Tara in 2nd Paryaya (Nak 10-18) → reject
    - Pratyak Tara in 3rd Paryaya (Nak 19-27) → reject
    - Naidhana Tara in ANY Paryaya → always reject

    Args:
        birth_nak_idx: Birth Moon Nakshatra index (1-27)
        transit_nak_idx: Transit Moon Nakshatra index (1-27)
    """
    # Count from birth to transit (inclusive of both)
    count = ((transit_nak_idx - birth_nak_idx) % 27) + 1

    # Tara number (1-9)
    remainder = count % 9
    tara_num = remainder if remainder != 0 else 9

    # Paryaya (which cycle of 9 the count falls in)
    paryaya = ((count - 1) // 9) + 1  # 1, 2, or 3

    tara_info = NAVATARA_NAMES[tara_num]

    # Paryaya-level rejection rules (Muhūrta Chintāmaṇi specific)
    paryaya_rejected = False
    rejection_reason = ""
    if tara_num == 7:  # Naidhana — reject in ALL Paryayas
        paryaya_rejected = True
        rejection_reason = "Naidhana Tara is rejected in all three Paryayas"
    elif tara_num == 1 and paryaya == 1:
        paryaya_rejected = True
        rejection_reason = "Janma Tara in 1st Paryaya (Nakshatras 1-9) — reject"
    elif tara_num == 3 and paryaya == 2:
        paryaya_rejected = True
        rejection_reason = "Vipat Tara in 2nd Paryaya (Nakshatras 10-18) — reject"
    elif tara_num == 5 and paryaya == 3:
        paryaya_rejected = True
        rejection_reason = "Pratyak Tara in 3rd Paryaya (Nakshatras 19-27) — reject"

    return {
        "source": "Muhūrta Chintāmaṇi / Nārada Saṁhitā",
        "birth_nakshatra_idx": birth_nak_idx,
        "transit_nakshatra_idx": transit_nak_idx,
        "count": count,
        "tara_number": tara_num,
        "tara_name": tara_info["name"],
        "tara_english": tara_info["english"],
        "tara_nature": tara_info["nature"],
        "is_tarabala_good": tara_info["auspicious"] and not paryaya_rejected,
        "paryaya": paryaya,
        "paryaya_rejected": paryaya_rejected,
        "rejection_reason": rejection_reason,
    }


# =============================================================================
# CHANDRABALA — Lunar Strength for Muhurta
# Source: Muhūrta Chintāmaṇi, Kālaprakāśikā
# =============================================================================
CHANDRABALA_HOUSES = {
    1: {"nature": "Auspicious", "effect": "Happiness & satisfaction", "good": True},
    2: {"nature": "Inauspicious", "effect": "Financial loss", "good": False},
    3: {"nature": "Auspicious", "effect": "Courage & victory", "good": True},
    4: {"nature": "Inauspicious", "effect": "Fear & anxiety", "good": False},
    5: {"nature": "Inauspicious", "effect": "Loss of position", "good": False},
    6: {"nature": "Auspicious", "effect": "Defeat of enemies", "good": True},
    7: {"nature": "Auspicious", "effect": "Success & fulfillment", "good": True},
    8: {
        "nature": "Very Inauspicious",
        "effect": "Ashtama Chandra — danger, illness, emotional instability",
        "good": False,
    },
    9: {"nature": "Inauspicious", "effect": "Mental disturbance", "good": False},
    10: {
        "nature": "Auspicious",
        "effect": "Success in career & endeavors",
        "good": True,
    },
    11: {"nature": "Auspicious", "effect": "Gains & profits", "good": True},
    12: {"nature": "Inauspicious", "effect": "Expenditure & loss", "good": False},
}


def calculate_chandrabala(birth_moon_sign: int, transit_moon_sign: int) -> dict:
    """
    Calculates Chandrabala (Lunar Strength) for Muhurta timing.
    Source: Muhūrta Chintāmaṇi, Kālaprakāśikā

    Formula:
    1. Count signs from Birth Moon Rashi to Transit Moon Rashi (inclusive)
    2. IF count in {1, 3, 6, 7, 10, 11} → Chandrabala is GOOD
    3. IF count in {2, 4, 5, 8, 9, 12} → Chandrabala is BAD
    4. 8th house (Ashtama Chandra) is especially dangerous

    Args:
        birth_moon_sign: Birth Moon sign index (0-11, 0=Aries)
        transit_moon_sign: Transit Moon sign index (0-11, 0=Aries)
    """
    # Count from birth sign to transit sign (inclusive)
    house = ((transit_moon_sign - birth_moon_sign) % 12) + 1

    house_info = CHANDRABALA_HOUSES[house]

    return {
        "source": "Muhūrta Chintāmaṇi / Kālaprakāśikā",
        "birth_moon_sign_idx": birth_moon_sign,
        "transit_moon_sign_idx": transit_moon_sign,
        "house_from_moon": house,
        "nature": house_info["nature"],
        "effect": house_info["effect"],
        "is_chandrabala_good": house_info["good"],
        "is_ashtama_chandra": house == 8,
        "auspicious_houses": [1, 3, 6, 7, 10, 11],
        "inauspicious_houses": [2, 4, 5, 8, 9, 12],
    }


def calculate_abhijit_muhurta(
    sunrise_dt: datetime.datetime, sunset_dt: datetime.datetime
) -> dict:
    """
    Calculates Abhijit Muhurta — the universally auspicious 48-minute window.
    Source: Muhūrta Chintāmaṇi, Nārada Saṁhitā

    Formula:
    1. Total day duration = Sunset - Sunrise
    2. Divide day into 15 Muhurtas (each = day_duration / 15)
    3. The 8th Muhurta = Abhijit Muhurta (centered at solar noon)
    4. Start = Sunrise + 7 × muhurta_duration
    5. End = Start + muhurta_duration

    Abhijit is auspicious for ALL activities except funerals.
    It destroys all doshas (Sarva Dosha Nashaka).
    """
    day_seconds = (sunset_dt - sunrise_dt).total_seconds()
    muhurta_duration = round(day_seconds / 15.0, 9)

    # 8th muhurta (0-indexed: 7th)
    abhijit_start = sunrise_dt + datetime.timedelta(seconds=7 * muhurta_duration)
    abhijit_end = abhijit_start + datetime.timedelta(seconds=muhurta_duration)

    # Also compute solar noon for reference
    solar_noon = sunrise_dt + datetime.timedelta(seconds=day_seconds / 2.0)

    return {
        "source": "Muhūrta Chintāmaṇi / Nārada Saṁhitā",
        "abhijit_start": abhijit_start.strftime("%H:%M:%S"),
        "abhijit_end": abhijit_end.strftime("%H:%M:%S"),
        "solar_noon": solar_noon.strftime("%H:%M:%S"),
        "muhurta_duration_minutes": round(muhurta_duration / 60.0, 2),
        "muhurta_number": "8th of 15 (Abhijit)",
        "nature": "Sarva Dosha Nashaka — destroys all doshas",
        "suitable_for": "ALL auspicious activities (except funerals/antya-karma)",
        "note": "Universally auspicious regardless of Tithi, Nakshatra, or Yoga",
    }
