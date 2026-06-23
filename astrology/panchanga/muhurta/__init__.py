import datetime
from typing import Any, Optional

from astrology.constants import CHANDRABALA_HOUSES, NAVATARA_NAMES

from .chogadiya_calculator import ChogadiyaCalculator
from .daily_periods_calculator import DailyPeriodsCalculator
from .gowri_panchangam_calculator import GowriPanchangamCalculator
from .hora_calculator import HoraCalculator
from .inauspicious_periods_calculator import InauspiciousPeriodsCalculator
from .lagna_table_calculator import LagnaTableCalculator

# ==============================================================================
# LEGACY WRAPPERS FOR ASTROLOGY MODULE COMPATIBILITY
# ==============================================================================


def calculate_hora(
    sunrise_dt: datetime.datetime,
    sunset_dt: datetime.datetime,
    next_sunrise_dt: datetime.datetime,
    current_dt: datetime.datetime,
    vara_idx: int,
) -> dict:
    calc = HoraCalculator()
    return calc.calculate_hora(
        sunrise_dt, sunset_dt, next_sunrise_dt, current_dt, vara_idx
    )


def calculate_chogadiya(
    sunrise_dt: datetime.datetime,
    sunset_dt: datetime.datetime,
    next_sunrise_dt: datetime.datetime,
    current_dt: datetime.datetime,
    vara_idx: int,
) -> dict:
    calc = ChogadiyaCalculator()
    return calc.calculate_chogadiya(
        sunrise_dt, sunset_dt, next_sunrise_dt, current_dt, vara_idx
    )


def calculate_bad_times(
    sunrise_dt: datetime.datetime, sunset_dt: datetime.datetime, vara_idx: int
) -> dict:
    calc = InauspiciousPeriodsCalculator()
    return calc.calculate_bad_times(sunrise_dt, sunset_dt, vara_idx)


def calculate_abhijit_muhurta(
    sunrise_dt: datetime.datetime, sunset_dt: datetime.datetime
) -> dict:
    calc = DailyPeriodsCalculator()
    res = calc.calculate_abhijit_muhurta(sunrise_dt, sunset_dt)
    return {
        "source": "Muhūrta Chintāmaṇi / Nārada Saṁhitā",
        "abhijit_start": res["abhijit_start"],
        "abhijit_end": res["abhijit_end"],
        "solar_noon": res["daylight_midpoint"],
        "muhurta_duration_minutes": res["muhurta_duration_minutes"],
        "muhurta_number": res["muhurta_number"],
        "nature": "Sarva Dosha Nashaka — destroys all doshas",
        "suitable_for": "ALL auspicious activities (except funerals/antya-karma)",
        "note": "Universally auspicious regardless of Tithi, Nakshatra, or Yoga",
    }


def calculate_tarabala(birth_nak_idx: int, transit_nak_idx: int) -> dict:
    count = ((transit_nak_idx - birth_nak_idx) % 27) + 1
    remainder = count % 9
    tara_num = remainder if remainder != 0 else 9
    paryaya = ((count - 1) // 9) + 1
    tara_info = NAVATARA_NAMES[tara_num]

    paryaya_rejected = False
    rejection_reason = ""
    if tara_num == 7:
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


def calculate_chandrabala(birth_moon_sign: int, transit_moon_sign: int) -> dict:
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
