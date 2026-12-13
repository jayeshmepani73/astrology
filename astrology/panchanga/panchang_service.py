import datetime
import json
import math
import re
from collections.abc import Callable
from typing import Any, Optional

import pytz

from astrology.constants import CHARA_KARANAS, STHIRA_KARANAS
from astrology.core import (
    format_angle,
    format_date_time,
    format_duration,
    format_time,
    minimal_angular_separation,
    normalize,
    signed_diff,
    to_decimal_hours_from_base,
)
from astrology.enums import (
    CalendarType,
    Karana,
    Masa,
    Nakshatra,
    Paksha,
    Rasi,
    Ritu,
    Samvatsara,
    Tithi,
    Vara,
    Yoga,
)
from astrology.panchanga.doshas.bhadra_calculator import BhadraCalculator
from astrology.panchanga.doshas.bhadra_engine import BhadraEngine
from astrology.panchanga.doshas.panchak_calculator import PanchakCalculator
from astrology.panchanga.electional_evaluator import ElectionalEvaluator
from astrology.panchanga.festival_rule_engine import FestivalRuleEngine
from astrology.panchanga.festival_service import FestivalService
from astrology.panchanga.kala_nirnaya import KalaNirnayaEngine
from astrology.panchanga.mahadiksha_guidance import MahadikshaGuidance
from astrology.panchanga.muhurta.muhurta_service import MuhurtaService
from astrology.panchanga.panchanga import PanchangaEngine
from astrology.panchanga.residences.shoola_calculator import ShoolaCalculator
from astrology.panchanga.residences.vaasa_calculator import VaasaCalculator
from astrology.panchanga.vrata.ekadashi_parana_calculator import (
    EkadashiParanaCalculator,
)
from astrology.panchanga.yogas.special_yoga_calculator import SpecialYogaCalculator
from astronomy.interval_tracker import IntervalTracker
from astronomy.jme_compat import FLG_JME, FLG_SIDEREAL, FLG_SPEED, MOON, SUN
from astronomy.service import AstronomyService
from astronomy.sun_service import SunService
from astronomy.transit import TransitEngine


class PanchangService:
    CORE_EN_MONTH_NAMES = [
        "Chaitra",
        "Vaishakha",
        "Jyeshtha",
        "Ashadha",
        "Shravana",
        "Bhadrapada",
        "Ashwin",
        "Kartika",
        "Margashirsha",
        "Pausha",
        "Magha",
        "Phalguna",
    ]

    """
    Panchang Service - The master orchestrator for all Hindu Almanac calculations.
    Ported 1:1 from PHP panchang-core.
    """

    YEARLY_SINGLE_OBSERVANCE_FESTIVALS = [
        "Ganga Dussehra",
        "Samaveda Upakarma",
        "Yashoda Jayanti",
        "Shabari Jayanti",
        "Janaki Jayanti",
    ]

    @staticmethod
    def default_calendar_type() -> str:
        from config import PANCHANGA_CALENDAR_TYPE

        value = str(PANCHANGA_CALENDAR_TYPE)
        return (
            "Purnimanta" if value.lower() in ("purnimanta", "purnimant") else "Amanta"
        )

    def __init__(self, jme_lib):
        self.jme = jme_lib
        self.astronomy = AstronomyService(jme_lib)
        self.sun_service = SunService(jme_lib)
        self.transit_engine = TransitEngine(jme_lib)
        self.interval_tracker = IntervalTracker(self.transit_engine, self.sun_service)
        self.panchanga = PanchangaEngine()
        self.muhurta = MuhurtaService(jme_lib)
        self.festival_rule_engine = FestivalRuleEngine(self.transit_engine)
        self.festival_service = FestivalService(self.festival_rule_engine)
        self.bhadra_engine = BhadraEngine()
        self.bhadra_calculator = BhadraCalculator(
            self.transit_engine, self.bhadra_engine
        )
        self.panchak_calculator = PanchakCalculator(self.interval_tracker)
        self.vaasa_calculator = VaasaCalculator(self.sun_service)
        self.shoola_calculator = ShoolaCalculator(self.sun_service)
        self.special_yoga_calculator = SpecialYogaCalculator(
            self.sun_service, self.interval_tracker
        )
        self.ekadashi_parana_calculator = EkadashiParanaCalculator(
            self.transit_engine, self.sun_service
        )

        self.month_cache = []
        self.snapshot_cache = {}
        self.festival_snapshot_cache = {}
        self._festival_month_contexts: list[dict[str, Any]] = []
        self._festival_moonrise_tithi_indices: set[int] | None = None
        self.FESTIVAL_SNAPSHOT_CACHE_MAX = 5000
        self.FESTIVAL_SNAPSHOT_CACHE_TRIM_TO = 4000
        self._festival_year_cache: dict[str, dict[str, Any]] = {}

    def clear_caches(self) -> None:
        self.snapshot_cache = {}
        self.festival_snapshot_cache = {}
        self._festival_month_contexts = []
        self._festival_moonrise_tithi_indices = None
        self.month_cache = []
        self._festival_year_cache = {}
        if hasattr(self.astronomy, "clear_caches"):
            self.astronomy.clear_caches()
        if hasattr(self.sun_service, "clear_caches"):
            self.sun_service.clear_caches()
        if hasattr(self.transit_engine, "clear_cache"):
            self.transit_engine.clear_cache()

    def get_day_details(
        self,
        date: datetime.date,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calculation_at: datetime.datetime | None = None,
        calendar_type: str | None = None,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if options is None:
            options = {}
        self.festival_service.timezone = tz
        calendar_type = calendar_type or self.default_calendar_type()
        cache_key = None
        if calculation_at is None and not options:
            cache_key = (
                f"{date.isoformat()}|{lat}|{lon}|{tz}|{elevation}|{calendar_type}"
            )
            if cache_key in self.snapshot_cache:
                return self.snapshot_cache[cache_key]
        birth_base = {
            "year": date.year,
            "month": date.month,
            "day": date.day,
            "hour": 0,
            "minute": 0,
            "second": 0,
            "timezone": tz,
            "latitude": lat,
            "longitude": lon,
            "elevation": elevation,
        }
        sr, ss = self.sun_service.get_sunrise_sunset(birth_base)
        if calculation_at is None:
            calculation_at = sr
        rel_sr = sr
        if calculation_at < sr:
            prev_dt = pytz.timezone(tz).localize(
                datetime.datetime.combine(
                    date - datetime.timedelta(days=1), datetime.time.min
                )
            )
            prev_b = self._build_birth(prev_dt, lat, lon, tz, elevation)
            rel_sr, _ = self.sun_service.get_sunrise_sunset(prev_b)

        rel_sr_jd_dt = rel_sr.replace(microsecond=0)
        ss_jd_dt = ss.replace(microsecond=0)
        jd_sr = self.sun_service._to_julian_day(rel_sr_jd_dt)
        jd_at = self.sun_service._to_julian_day(calculation_at.replace(microsecond=0))
        sr_p = self.astronomy.get_planets(
            self._build_birth(rel_sr, lat, lon, tz, elevation)
        )
        sun_sr, moon_sr = sr_p["Sun"], sr_p["Moon"]
        ayanamsa_deg = self.astronomy.get_ayanamsa(jd_at)
        sayana_sun_sr = normalize(sun_sr + ayanamsa_deg)

        # Core crossings
        t_num = Tithi.from_angle(normalize(moon_sr - sun_sr)).value
        t_start_jd = self.transit_engine.find_angle_crossing(
            jd_sr, (t_num - 1) * 12.0, -1, self.transit_engine.get_moon_sun_angle
        )
        t_end_jd = self.transit_engine.find_angle_crossing(
            jd_sr, t_num * 12.0, 1, self.transit_engine.get_moon_sun_angle
        )

        y_idx = int(normalize(sun_sr + moon_sr) // (360.0 / 27.0))
        y_end_jd = self.transit_engine.find_angle_crossing(
            jd_sr, (y_idx + 1) * (360.0 / 27.0), 1, self.transit_engine.get_sun_moon_sum
        )

        _, k_idx = self.panchanga.get_karana(sun_sr, moon_sr)
        k_end_jd = self.transit_engine.find_angle_crossing(
            jd_sr, k_idx * 6.0, 1, self.transit_engine.get_moon_sun_angle
        )

        n_idx = int(moon_sr // (360.0 / 27.0))
        n_start_jd = self.transit_engine.find_angle_crossing(
            jd_sr, n_idx * (360.0 / 27.0), -1, self.transit_engine.get_moon_longitude
        )
        n_end_jd = self.transit_engine.find_angle_crossing(
            jd_sr,
            (n_idx + 1) * (360.0 / 27.0),
            1,
            self.transit_engine.get_moon_longitude,
        )

        # Snaps
        tithi = self.panchanga.calculate_tithi(sun_sr, moon_sr)
        vara = self.panchanga.calculate_vara(
            self._build_birth(rel_sr, lat, lon, tz, elevation), self.sun_service
        )
        yoga = self.panchanga.calculate_yoga(sun_sr, moon_sr)
        nak = self.panchanga.get_nakshatra_info(moon_sr)
        karana = self.panchanga.get_karana(sun_sr, moon_sr)

        curr_p = self.astronomy.get_planets(
            self._build_birth(calculation_at, lat, lon, tz, elevation)
        )
        curr_tithi = self.panchanga.calculate_tithi(curr_p["Sun"], curr_p["Moon"])
        curr_yoga = self.panchanga.calculate_yoga(curr_p["Sun"], curr_p["Moon"])
        curr_karana = self.panchanga.get_karana(curr_p["Sun"], curr_p["Moon"])
        curr_nak = self.panchanga.get_nakshatra_info(curr_p["Moon"])
        curr_tithi_end_jd = self.transit_engine.find_angle_crossing(
            jd_at, curr_tithi["index"] * 12.0, 1, self.transit_engine.get_moon_sun_angle
        )
        curr_tithi_start_jd = self.transit_engine.find_angle_crossing(
            jd_at,
            (curr_tithi["index"] - 1) * 12.0,
            -1,
            self.transit_engine.get_moon_sun_angle,
        )

        hindu_m = self.get_true_hindu_month(jd_sr)
        era_years = self._resolve_era_years_for_hindu_month(hindu_m, tz)
        samvatsara_fields = self.panchanga.build_samvatsara_calendar_fields(
            era_years["Vikram_Samvat"],
            era_years["Saka_Samvat"],
            era_years["Gujarati_Samvat"],
            date,
        )
        next_dt = pytz.timezone(tz).localize(
            datetime.datetime.combine(
                date + datetime.timedelta(days=1), datetime.time.min
            )
        )
        next_b = self._build_birth(next_dt, lat, lon, tz, elevation)
        nsr, _ = self.sun_service.get_sunrise_sunset(next_b)
        jd_nsr = self.sun_service._to_julian_day(nsr.replace(microsecond=0))
        prev_for_sunset = self._build_birth(
            rel_sr - datetime.timedelta(days=1), lat, lon, tz, elevation
        )
        previous_sunrise, prev_sunset = self.sun_service.get_sunrise_sunset(
            prev_for_sunset
        )
        moonrise, moonset = self.sun_service.get_moonrise_moonset(birth_base)
        sankranti_info = self._check_sankranti_detailed(
            date, tz, jd_sr, self.sun_service._to_julian_day(ss), lat, lon
        )
        sunset_p = self.astronomy.get_planets(
            self._build_birth(ss, lat, lon, tz, elevation)
        )
        sunset_phase_angle = minimal_angular_separation(
            sunset_p["Moon"], sunset_p["Sun"]
        )
        sunset_illumination_percent = (
            (1.0 - math.cos(math.radians(sunset_phase_angle))) / 2.0
        ) * 100.0

        v_idx = vara["index"]

        # Transitions

        transitions = self._build_transitions(
            jd_sr,
            jd_nsr,
            sun_sr,
            moon_sr,
            curr_p["Sun"],
            curr_p["Moon"],
            tithi["index"],
            curr_tithi["index"],
            n_idx,
            int(curr_p["Moon"] // (360 / 27)),
            yoga["index"],
            curr_yoga["index"],
            k_idx,
            curr_karana[1],
            tz,
        )
        transitions["tithi"]["current"] = curr_tithi["name"]
        transitions["tithi"]["current_at_sunrise"] = tithi["name"]
        transitions["tithi"]["current_at_input_now"] = curr_tithi["name"]
        transitions["nakshatra"]["current_at_sunrise"] = nak[0]
        transitions["nakshatra"]["current_at_input_now"] = curr_nak[0]
        transitions["yoga"]["current"] = curr_yoga["name"]
        transitions["yoga"]["current_at_sunrise"] = yoga["name"]
        transitions["yoga"]["current_at_input_now"] = curr_yoga["name"]
        transitions["karana"]["current"] = curr_karana[0]
        transitions["karana"]["current_at_sunrise"] = karana[0]
        transitions["karana"]["current_at_input_now"] = curr_karana[0]
        transitions["moon_sign"]["current"] = Rasi(
            int(curr_p["Moon"] // 30.0)
        ).get_name()
        transitions["moon_sign"]["current_at_sunrise"] = Rasi(
            int(moon_sr // 30.0)
        ).get_name()
        transitions["moon_sign"]["current_at_input_now"] = Rasi(
            int(curr_p["Moon"] // 30.0)
        ).get_name()
        transitions["sun_sign"]["current"] = Rasi(int(curr_p["Sun"] // 30.0)).get_name()
        transitions["sun_sign"]["current_at_sunrise"] = Rasi(
            int(sun_sr // 30.0)
        ).get_name()
        transitions["sun_sign"]["current_at_input_now"] = Rasi(
            int(curr_p["Sun"] // 30.0)
        ).get_name()
        transitions["sun_sign"]["sankranti_today"] = False
        transitions["sun_sign"]["next_sign"] = None

        isth = self._ishtkaal(rel_sr, calculation_at, ss, nsr)

        # Build payload
        payload = {
            "Display_Settings": {
                "measurement_system": options.get(
                    "measurement_system", "indian_metric"
                ),
                "date_time_format": options.get("date_time_format", "indian_12h"),
                "time_notation": options.get("time_notation", "12h"),
                "coordinate_format": options.get("coordinate_format", "decimal"),
                "angle_unit": options.get("angle_unit", "degree"),
                "duration_format": options.get("duration_format", "mixed"),
                "timezone": tz,
            },
            "Units": self._units(),
            "Tithi": tithi,
            "Tithi_At_Sunrise": tithi,
            "Current_Tithi_At_Input_Now": curr_tithi,
            "Vara": vara,
            "Nakshatra": {"name": nak[0], "pada": nak[1], "lord": nak[2]},
            "Nakshatra_At_Sunrise": {"name": nak[0], "pada": nak[1], "lord": nak[2]},
            "Current_Nakshatra_At_Input_Now": {
                "name": curr_nak[0],
                "pada": curr_nak[1],
                "lord": curr_nak[2],
            },
            "Yoga": yoga,
            "Current_Yoga_At_Input_Now": curr_yoga,
            "Karana": {"name": karana[0], "index": k_idx},
            "Karana_At_Sunrise": {"name": karana[0], "index": k_idx},
            "Current_Karana_At_Input_Now": {
                "name": curr_karana[0],
                "index": curr_karana[1],
            },
            "Sun_Sign": Rasi(int(sun_sr // 30.0)).get_name(),
            "Sun_Sign_Index": int(sun_sr // 30.0) % 12,
            "Moon_Sign": Rasi(int(moon_sr // 30.0)).get_name(),
            "Moon_Sign_Index": int(moon_sr // 30.0) % 12,
            "Moon_Phase": self._build_moon_phase(sun_sr, moon_sr),
            "Moon_Phase_At_Sunrise": self._build_moon_phase(sun_sr, moon_sr),
            "Current_Moon_Phase_At_Input_Now": self._build_moon_phase(
                curr_p["Sun"], curr_p["Moon"]
            ),
            "Is_Vishti_Karana": self.panchanga.is_vishti_karana(sun_sr, moon_sr),
            "Sunrise": format_time(rel_sr),
            "Sunset": format_time(ss),
            "Moonrise": format_time(moonrise) if moonrise else None,
            "Moonset": format_time(moonset) if moonset else None,
            "Moonrise_JD": self.sun_service._to_julian_day(
                moonrise.replace(microsecond=0)
            )
            if moonrise
            else None,
            "Moonset_JD": self.sun_service._to_julian_day(
                moonset.replace(microsecond=0)
            )
            if moonset
            else None,
            "Moonrise_Date": moonrise.date().isoformat() if moonrise else None,
            "Moonset_Date": moonset.date().isoformat() if moonset else None,
            "Moonrise_ISO": format_date_time(moonrise) if moonrise else None,
            "Moonset_ISO": format_date_time(moonset) if moonset else None,
            "Moonset_Day_Relation": self._moonset_day_relation(date, moonset),
            "Ishtkaal": isth["formatted"],
            "Ishtkaal_30": isth["ishtkaal_30"],
            "Ishtkaal_30_Parts": isth["ishtkaal_30_parts"],
            "Ishtkaal_60": isth["ishtkaal_60"],
            "Ishtkaal_60_Parts": isth["ishtkaal_60_parts"],
            "Ishtkaal_Parts": isth["ishtkaal_30_parts"],
            "Ishtkaal_iso": format_date_time(calculation_at),
            "sun_sunrise_lon": format_angle(sun_sr),
            "moon_sunrise_lon": format_angle(moon_sr),
            "sunrise_hm": [rel_sr.hour, rel_sr.minute],
            "sunrise_dt": format_date_time(rel_sr),
            "Ayanamsa": "True Chitra",
            "Ayanamsa_Degree": format_angle(ayanamsa_deg),
            "Ayanamsa_JD": jd_at,
            "Hindu_Calendar": {
                **hindu_m,
                "Vikram_Samvat": era_years["Vikram_Samvat"],
                "Saka_Samvat": era_years["Saka_Samvat"],
                "Gujarati_Samvat": era_years["Gujarati_Samvat"],
                "Kali_Samvat": era_years["Kali_Samvat"],
                **samvatsara_fields,
                "Ritu": self.panchanga.get_ritu(sun_sr),
                "Ayana": self.panchanga.get_ayana(sun_sr),
                "Sayana_Ritu": self.panchanga.get_ritu(sayana_sun_sr),
                "Sayana_Ayana": self.panchanga.get_ayana(sayana_sun_sr),
                "Calendar_Type": calendar_type.lower(),
            },
            "Panchanga": {
                "Tithi": tithi,
                "Tithi_At_Sunrise": tithi,
                "Current_Tithi_At_Input_Now": curr_tithi,
                "Vara": vara,
                "Nakshatra": {"name": nak[0], "pada": nak[1], "lord": nak[2]},
                "Nakshatra_At_Sunrise": {
                    "name": nak[0],
                    "pada": nak[1],
                    "lord": nak[2],
                },
                "Current_Nakshatra_At_Input_Now": {
                    "name": curr_nak[0],
                    "pada": curr_nak[1],
                    "lord": curr_nak[2],
                },
                "Yoga": yoga,
                "Current_Yoga_At_Input_Now": curr_yoga,
                "Karana": {"name": karana[0], "index": k_idx},
                "Karana_At_Sunrise": {"name": karana[0], "index": k_idx},
                "Current_Karana_At_Input_Now": {
                    "name": curr_karana[0],
                    "index": curr_karana[1],
                },
                "Sunrise": {
                    "jd": jd_sr,
                    "iso": format_date_time(rel_sr),
                    "display": format_time(rel_sr),
                    "timestamp": int(rel_sr.timestamp()),
                },
                "Sunset": {
                    "jd": self.sun_service._to_julian_day(ss_jd_dt),
                    "iso": format_date_time(ss),
                    "display": format_time(ss),
                    "timestamp": int(ss.timestamp()),
                },
                "Moonrise": {
                    "jd": self.sun_service._to_julian_day(
                        moonrise.replace(microsecond=0)
                    )
                    if moonrise
                    else None,
                    "iso": format_date_time(moonrise) if moonrise else None,
                    "display": format_time(moonrise) if moonrise else None,
                    "timestamp": int(moonrise.timestamp()) if moonrise else None,
                },
                "Moonset": {
                    "jd": self.sun_service._to_julian_day(
                        moonset.replace(microsecond=0)
                    )
                    if moonset
                    else None,
                    "iso": format_date_time(moonset) if moonset else None,
                    "display": format_time(moonset) if moonset else None,
                    "timestamp": int(moonset.timestamp()) if moonset else None,
                },
                "Ishtkaal": isth["formatted"],
                "Ishtkaal_30": isth["ishtkaal_30"],
                "Ishtkaal_30_Parts": isth["ishtkaal_30_parts"],
                "Ishtkaal_60": isth["ishtkaal_60"],
                "Ishtkaal_60_Parts": isth["ishtkaal_60_parts"],
                "Ishtkaal_Parts": isth["ishtkaal_30_parts"],
                "Ishtkaal_iso": format_date_time(calculation_at),
                "sun_sunrise_lon": format_angle(sun_sr),
                "moon_sunrise_lon": format_angle(moon_sr),
                "sunrise_hm": [rel_sr.hour, rel_sr.minute],
                "sunrise_dt": format_date_time(rel_sr),
                "tithi_start_dt": format_date_time(
                    self.sun_service._jd_to_datetime(t_start_jd, tz)
                ),
                "tithi_end_dt": format_date_time(
                    self.sun_service._jd_to_datetime(t_end_jd, tz)
                ),
                "nakshatra_end_dt": format_date_time(
                    self.sun_service._jd_to_datetime(n_end_jd, tz)
                ),
                "yoga_end_dt": format_date_time(
                    self.sun_service._jd_to_datetime(y_end_jd, tz)
                ),
                "karana_end_dt": format_date_time(
                    self.sun_service._jd_to_datetime(k_end_jd, tz)
                ),
            },
            "Transitions": transitions,
            "Resolution_Context": {
                "sunrise_jd": jd_sr,
                "previous_sunrise_jd": self.sun_service._to_julian_day(
                    previous_sunrise.replace(microsecond=0)
                ),
                "sunset_jd": self.sun_service._to_julian_day(ss_jd_dt),
                "next_sunrise_jd": jd_nsr,
                "next_sunrise_iso": format_date_time(nsr),
                "tithi_index_abs": tithi["index"],
                "tithi_index_phase": tithi["index"] - 15
                if tithi["index"] > 15
                else tithi["index"],
                "paksha": tithi["paksha"],
                "sunrise_iso": format_date_time(rel_sr),
                "previous_sunrise_iso": format_date_time(previous_sunrise),
                "sunset_iso": format_date_time(ss),
                "prev_tithi_end_jd": t_start_jd,
                "tithi_start_jd": t_start_jd,
                "tithi_end_jd": t_end_jd,
                "nakshatra_index": n_idx + 1,
                "nakshatra_start_jd": n_start_jd,
                "nakshatra_end_jd": n_end_jd,
                "moonrise_jd": self.sun_service._to_julian_day(moonrise)
                if moonrise
                else None,
                "moonset_jd": self.sun_service._to_julian_day(moonset)
                if moonset
                else None,
                "moon_sun_elongation_at_sunset_degrees": sunset_phase_angle,
                "moon_illumination_at_sunset_percent": sunset_illumination_percent,
                "observer_latitude": lat,
                "observer_longitude": lon,
                "observer_elevation_m": elevation,
                "observer_timezone": tz,
                "sankranti_rashi": sankranti_info["rashi"] if sankranti_info else None,
                "sankranti_jd": sankranti_info["jd"] if sankranti_info else None,
                "tithi_intervals": self.interval_tracker.collect_tithi_intervals(
                    jd_sr, jd_nsr
                ),
            },
            "Special_Yogas": self.special_yoga_calculator.calculate_special_yogas(
                date, jd_sr, jd_nsr, tithi["index"], vara["index"], tz
            ),
            "Bhadra": self.bhadra_calculator.find_bhadra_periods(
                jd_sr, jd_nsr, tithi["index"], tithi["paksha"]
            ),
        }

        ek_obs = self.ekadashi_parana_calculator.build_ekadashi_observance(
            tithi["index"],
            t_start_jd,
            t_end_jd,
            jd_sr,
            payload["Panchanga"]["Sunset"]["jd"],
            jd_nsr,
            tz,
            lat,
            lon,
            self.sun_service._to_julian_day(previous_sunrise.replace(microsecond=0)),
            hindu_m["Month_Amanta_En"],
            tithi["paksha"],
        )
        payload["Dharma_Sindhu"] = {
            key: value
            for key, value in {
                "Punya_Kaal": sankranti_info["punya_kaal"] if sankranti_info else None,
                "Ekadashi_Observance": ek_obs,
                "Shiva_Vaasa": self.vaasa_calculator.calculate_shiva_vaasa(
                    tithi["index"], t_end_jd, tz
                ),
                "Agni_Vaasa": self.vaasa_calculator.calculate_agni_vaasa(
                    tithi["index"], vara["index"], t_end_jd, tz
                ),
                "Yogini_Vaasa": self.vaasa_calculator.calculate_yogini_vaasa(
                    tithi["index"]
                ),
            }.items()
            if value is not None
        }

        payload["Tithi_Windows"] = [
            self._fmt_win(i, "tithi", tz)
            for i in self.interval_tracker.collect_tithi_intervals(jd_sr, jd_nsr)
        ]
        payload["Nakshatra_Windows"] = [
            self._fmt_win(i, "nakshatra", tz)
            for i in self.interval_tracker.collect_nakshatra_intervals(jd_sr, jd_nsr)
        ]
        payload["Nakshatra_Padas"] = [
            self._fmt_win(i, "pada", tz)
            for i in self.interval_tracker.collect_nakshatra_pada_intervals(
                jd_sr, jd_nsr
            )
        ]
        payload["Yoga_Windows"] = [
            self._fmt_win(i, "yoga", tz)
            for i in self.interval_tracker.collect_yoga_intervals(jd_sr, jd_nsr)
        ]
        payload["Karana_Windows"] = [
            self._fmt_win(i, "karana", tz)
            for i in self.interval_tracker.collect_karana_intervals(jd_sr, jd_nsr)
        ]

        # New calculations
        payload["Hora_Table"] = self.muhurta.calculate_hora_table(
            rel_sr, ss, nsr, v_idx
        )
        payload["Chogadiya_Table"] = self.muhurta.calculate_chogadiya_table(
            rel_sr, ss, nsr, v_idx
        )
        payload["Brahma_Muhurta"] = self.muhurta.calculate_brahma_muhurta(
            prev_sunset, rel_sr
        )
        daylight_fivefold = self.muhurta.calculate_daylight_fivefold_division(
            rel_sr, ss
        )
        nighttime_fivefold = self.muhurta.calculate_nighttime_fivefold_division(ss, nsr)
        ten_kala_division = self.muhurta.calculate_ten_kala_division(rel_sr, ss, nsr)
        payload["Daylight_Fivefold"] = daylight_fivefold
        payload["Nishita_Muhurta"] = self.muhurta.calculate_nishita_muhurta(ss, nsr)
        payload["Vijaya_Muhurta"] = self.muhurta.calculate_vijaya_muhurta(rel_sr, ss)
        payload["Godhuli_Muhurta"] = self.muhurta.calculate_godhuli_muhurta(ss, nsr)
        solar_transits = self.sun_service.get_solar_transits(birth_base)
        solar_transits_next = self.sun_service.get_solar_transits(next_b)
        twilight = self.sun_service.get_twilight_times(birth_base)
        hora = self.muhurta.calculate_hora(rel_sr, ss, nsr, calculation_at, v_idx)
        chogadiya = self.muhurta.calculate_chogadiya(
            rel_sr, ss, nsr, calculation_at, v_idx
        )
        payload["Ayanamsa_At"] = format_date_time(calculation_at)
        payload["Day_Types"] = {
            "civil_day_start": format_date_time(
                pytz.timezone(tz).localize(
                    datetime.datetime.combine(date, datetime.time.min)
                )
            ),
            "civil_day_end": format_date_time(
                pytz.timezone(tz).localize(
                    datetime.datetime.combine(
                        date + datetime.timedelta(days=1), datetime.time.min
                    )
                )
            ),
            "civil_day_length_seconds": 86400,
            "mean_solar_day_seconds": 86400,
            "apparent_solar_day_seconds": int(
                solar_transits_next["solar_noon"].timestamp()
            )
            - int(solar_transits["solar_noon"].timestamp()),
            "apparent_solar_noon": format_date_time(solar_transits["solar_noon"]),
            "solar_midnight": format_date_time(solar_transits["solar_midnight"]),
        }
        payload["Twilight"] = {
            k: {
                "dawn": format_date_time(v["dawn"]),
                "dusk": format_date_time(v["dusk"]),
            }
            for k, v in twilight.items()
        }
        payload["Festivals"] = []
        payload["Daily_Observances"] = self.festival_service.get_daily_observances(
            payload
        )
        payload["Panchak"] = self.panchak_calculator.calculate_panchak(
            jd_sr, jd_nsr, tz
        )
        payload["Disha_Shool"] = self.shoola_calculator.calculate_disha_shool(v_idx)
        payload["Rahu_Vaasa"] = self.vaasa_calculator.calculate_rahu_vaasa(v_idx)
        payload["Chandra_Vaasa"] = self.vaasa_calculator.calculate_chandra_vaasa(
            self.interval_tracker.collect_nakshatra_pada_intervals(jd_sr, jd_nsr),
            tz,
            curr_p["Moon"],
            jd_at,
        )
        shiva_sunrise = {
            **self.vaasa_calculator.calculate_shiva_vaasa(tithi["index"], t_end_jd, tz),
            "calculated_for": "sunrise",
            "sunrise_iso": format_date_time(rel_sr),
        }
        agni_sunrise = {
            **self.vaasa_calculator.calculate_agni_vaasa(
                tithi["index"], v_idx, t_end_jd, tz
            ),
            "calculated_for": "sunrise",
            "sunrise_iso": format_date_time(rel_sr),
        }
        yogini_sunrise = {
            **self.vaasa_calculator.calculate_yogini_vaasa(tithi["index"]),
            "calculated_for": "sunrise",
            "sunrise_iso": format_date_time(rel_sr),
        }
        payload["Shiva_Vaasa"] = {
            **self.vaasa_calculator.calculate_shiva_vaasa(
                curr_tithi["index"], curr_tithi_end_jd, tz
            ),
            "calculated_for": "input_now",
            "input_now_iso": format_date_time(calculation_at),
            "at_sunrise": shiva_sunrise,
        }
        payload["Agni_Vaasa"] = {
            **self.vaasa_calculator.calculate_agni_vaasa(
                curr_tithi["index"], v_idx, curr_tithi_end_jd, tz
            ),
            "calculated_for": "input_now",
            "input_now_iso": format_date_time(calculation_at),
            "at_sunrise": agni_sunrise,
        }
        payload["Yogini_Vaasa"] = {
            **self.vaasa_calculator.calculate_yogini_vaasa(curr_tithi["index"]),
            "calculated_for": "input_now",
            "input_now_iso": format_date_time(calculation_at),
            "at_sunrise": yogini_sunrise,
        }
        payload["Dharma_Sindhu"]["Shiva_Vaasa"] = payload["Shiva_Vaasa"]
        payload["Dharma_Sindhu"]["Agni_Vaasa"] = payload["Agni_Vaasa"]
        payload["Dharma_Sindhu"]["Yogini_Vaasa"] = payload["Yogini_Vaasa"]
        payload["Ekadashi_Observance"] = ek_obs
        payload["Hora"] = hora
        payload["Chogadiya"] = chogadiya
        payload["Chogadiya_Duration"] = {
            "day_each_seconds": (int(ss.timestamp()) - int(rel_sr.timestamp())) / 8.0,
            "night_each_seconds": (int(nsr.timestamp()) - int(ss.timestamp())) / 8.0,
        }
        payload["Hora_Full_Day"] = payload["Hora_Table"]
        payload["Chogadiya_Full_Day"] = payload["Chogadiya_Table"]
        payload["Muhurta_Full_Day"] = self.muhurta.calculate_muhurta_table(
            rel_sr, ss, nsr
        )
        payload["Rahu_Kaal_Gulika_Yamaganda"] = self.muhurta.calculate_bad_times(
            rel_sr, ss, v_idx
        )
        payload["Abhijit_Muhurta"] = self.muhurta.calculate_abhijit_muhurta(rel_sr, ss)
        payload["Prahara_Full_Day"] = self.muhurta.calculate_prahara(rel_sr, ss, nsr)
        payload["Daylight_Fivefold_Division"] = daylight_fivefold
        payload["Nighttime_Fivefold_Division"] = nighttime_fivefold
        payload["DayNight_Tenfold_Kala_Division"] = ten_kala_division
        payload["Dur_Muhurta_Full_Day"] = self.muhurta.calculate_dur_muhurta(
            rel_sr, ss, nsr, v_idx
        )
        sandhya = self.muhurta.calculate_sandhya(
            rel_sr, ss, nsr, solar_transits["solar_noon"]
        )
        payload["Sandhya"] = {
            "source": sandhya.get("source"),
            "calculation_basis": sandhya.get("calculation_basis"),
            "fixed_ghati_minutes": sandhya.get("fixed_ghati_minutes"),
            "dynamic_night_ghati_seconds": sandhya.get("dynamic_night_ghati_seconds"),
            "sandhya_ghatikas": sandhya.get("sandhya_ghatikas"),
            "pratah_sandhya": {
                **sandhya["pratah_sandhya"],
                "duration_human": format_duration(
                    sandhya["pratah_sandhya"]["duration_seconds"] / 60.0
                ),
            },
            "madhyahna_sandhya": {
                **sandhya["madhyahna_sandhya"],
                "duration_human": format_duration(
                    sandhya["madhyahna_sandhya"]["duration_seconds"] / 60.0
                ),
            },
            "sayahna_sandhya": {
                **sandhya["sayahna_sandhya"],
                "duration_human": format_duration(
                    sandhya["sayahna_sandhya"]["duration_seconds"] / 60.0
                ),
            },
        }
        payload["Gowri_Panchangam"] = self.muhurta.calculate_gowri_panchangam(
            rel_sr, ss, nsr, v_idx
        )
        payload["Kala_Vela"] = self.muhurta.calculate_kala_vela(rel_sr, ss, nsr, v_idx)
        varjyam_windows = self._calculate_nakshatra_period_windows_for_scope(
            "varjyam", jd_sr, jd_nsr, n_idx, n_start_jd, n_end_jd, tz
        )
        amrita_windows = self._calculate_nakshatra_period_windows_for_scope(
            "amrita_kaal", jd_sr, jd_nsr, n_idx, n_start_jd, n_end_jd, tz
        )
        payload["Varjyam"] = self._build_period_payload(varjyam_windows)
        payload["Amrita_Kaal"] = self._build_period_payload(amrita_windows)
        payload["Nakshatra_Tyajya"] = self._build_nakshatra_tyajya_payload(
            payload["Varjyam"]
        )
        payload["Pradosha_Kaal"] = self._calculate_pradosha_kaal(
            ss, payload["Panchanga"]["Sunset"]["jd"], nsr, jd_nsr, tz
        )
        payload["Lagna"] = self.muhurta.calculate_lagna(
            calculation_at, self.astronomy.get_ayanamsa(jd_at), lat, lon
        )
        sunrise_lagna = self.muhurta.calculate_lagna(
            rel_sr, self.astronomy.get_ayanamsa(jd_sr), lat, lon
        )
        payload["Lagna_Full_Day"] = self.muhurta.calculate_lagna_table(
            rel_sr, ss, nsr, self.astronomy.get_ayanamsa(jd_at), lat, lon
        )
        kala_engine = KalaNirnayaEngine(lat, lon)
        asc_lagna_num = int(payload["Lagna"]["sign_index"]) + 1
        sunrise_lagna_num = int(sunrise_lagna["sign_index"]) + 1
        panchaka_at_sunrise = {
            **self.panchanga.calculate_panchaka_rahita(
                int(tithi["index"]), v_idx + 1, n_idx + 1, sunrise_lagna_num
            ),
            "calculated_for": "sunrise",
            "sunrise_iso": format_date_time(rel_sr),
            "tithi": int(tithi["index"]),
            "tithi_name": Tithi(int(tithi["index"])).get_name(),
            "nakshatra": n_idx + 1,
            "nakshatra_name": Nakshatra(n_idx % 27).get_name(),
            "lagna": sunrise_lagna_num,
            "lagna_name": Rasi(int(sunrise_lagna["sign_index"])).get_name(),
        }
        panchaka_at_sunrise.pop("description", None)
        runtime_panchaka = ElectionalEvaluator.calculate_panchaka_dosha(
            int(curr_tithi["index"]),
            v_idx,
            int(curr_p["Moon"] // (360.0 / 27.0)) + 1,
            asc_lagna_num,
        )
        payload["Panchaka_Rahita"] = {
            **runtime_panchaka,
            "is_auspicious": not runtime_panchaka["has_dosha"],
            "calculated_for": "input_now",
            "input_now_iso": format_date_time(calculation_at),
            "at_sunrise": panchaka_at_sunrise,
        }

        tithi_intervals_for_panchaka = self.interval_tracker.collect_tithi_intervals(
            jd_sr, jd_nsr
        )
        nak_intervals_for_panchaka = self.interval_tracker.collect_nakshatra_intervals(
            jd_sr, jd_nsr
        )
        panchaka_rahita_table = self.muhurta.calculate_panchaka_rahita_table(
            rel_sr,
            ss,
            nsr,
            v_idx,
            payload["Lagna_Full_Day"],
            tithi_intervals_for_panchaka,
            nak_intervals_for_panchaka,
            tz,
        )
        payload["Panchaka_Rahita_Full_Day"] = panchaka_rahita_table
        payload["Panchak_Table"] = panchaka_rahita_table
        payload["panchak_table"] = panchaka_rahita_table
        payload["Vara_Tithi_Doshas"] = ElectionalEvaluator.calculate_vara_tithi_doshas(
            int(v_idx), int(curr_tithi["index"])
        )
        payload["Nitya_Yoga_Observations"] = (
            ElectionalEvaluator.calculate_nitya_yoga_observations(
                int(curr_yoga["index"]), str(curr_yoga["name"])
            )
        )
        payload["Day_Night_Measures"] = self._build_day_night_measures(rel_sr, ss, nsr)
        payload["Yatra_Screening"] = {
            "current_at_input_now": {
                **self.shoola_calculator.calculate_yatra_screening(
                    int(curr_tithi["index"]),
                    int(v_idx),
                    int(curr_p["Moon"] // (360.0 / 27.0)),
                    int(payload["Lagna"]["sign_index"]),
                ),
                "calculated_for": "input_now",
                "input_now_iso": format_date_time(calculation_at),
            },
            "at_sunrise": {
                **self.shoola_calculator.calculate_yatra_screening(
                    int(tithi["index"]),
                    int(v_idx),
                    int(n_idx),
                    int(sunrise_lagna["sign_index"]),
                ),
                "calculated_for": "sunrise",
                "sunrise_iso": format_date_time(rel_sr),
            },
        }
        current_tithi_analysis = self._build_tithi_observance_analysis(
            kala_engine,
            int(curr_tithi["index"]),
            curr_tithi_start_jd,
            curr_tithi_end_jd,
            jd_sr,
            jd_nsr,
            curr_tithi_start_jd,
            tz,
        )
        current_tithi_analysis["calculated_for"] = "input_now"
        current_tithi_analysis["input_now_iso"] = format_date_time(calculation_at)
        sunrise_tithi_analysis = self._build_tithi_observance_analysis(
            kala_engine,
            int(tithi["index"]),
            t_start_jd,
            t_end_jd,
            jd_sr,
            jd_nsr,
            t_start_jd,
            tz,
        )
        sunrise_tithi_analysis["calculated_for"] = "sunrise"
        sunrise_tithi_analysis["sunrise_iso"] = format_date_time(rel_sr)
        payload["Tithi_Observance_Analysis"] = {
            "rule_system": "smarta_udaya_tithi_structural_analysis",
            "is_festival_specific_engine": False,
            "festival_specific_override_required": True,
            "current_at_input_now": current_tithi_analysis,
            "at_sunrise": sunrise_tithi_analysis,
        }
        payload["Dharma_Sindhu"]["Tithi_Observance_Analysis"] = payload[
            "Tithi_Observance_Analysis"
        ]
        payload["Vrata_Parana"] = {
            "rule_system": "supported_non_ekadashi_vrata_parana_profiles",
            "is_complete_system": False,
            "supported_families": self._supported_vrata_parana_families(),
            "current_at_input_now": self._build_vrata_parana_profile(
                int(curr_tithi["index"]),
                str(curr_tithi.get("paksha") or ""),
                curr_tithi_start_jd,
                curr_tithi_end_jd,
                jd_sr,
                payload["Panchanga"]["Sunset"]["jd"],
                jd_nsr,
                self.sun_service._to_julian_day(moonrise) if moonrise else None,
                payload["Pradosha_Kaal"],
                payload["Nishita_Muhurta"],
                tz,
            ),
            "at_sunrise": self._build_vrata_parana_profile(
                int(tithi["index"]),
                str(tithi["paksha"]),
                t_start_jd,
                t_end_jd,
                jd_sr,
                payload["Panchanga"]["Sunset"]["jd"],
                jd_nsr,
                self.sun_service._to_julian_day(moonrise) if moonrise else None,
                payload["Pradosha_Kaal"],
                payload["Nishita_Muhurta"],
                tz,
            ),
        }
        fivefold_by_key = {
            "pratah": payload["Daylight_Fivefold"][0],
            "sangava": payload["Daylight_Fivefold"][1],
            "madhyahna": payload["Daylight_Fivefold"][2],
            "aparahna": payload["Daylight_Fivefold"][3],
            "sayahna": payload["Daylight_Fivefold"][4],
        }
        payload["Karmakala_Windows"] = {
            "sunrise": {
                "label": "Sunrise",
                "type": "instant",
                "time": format_time(rel_sr),
                "time_iso": format_date_time(rel_sr),
            },
            **fivefold_by_key,
            "pradosha": payload["Pradosha_Kaal"],
            "nishitha": payload["Nishita_Muhurta"],
            "brahma_muhurta": payload["Brahma_Muhurta"],
            "abhijit": payload["Abhijit_Muhurta"],
            "vijaya": payload["Vijaya_Muhurta"],
            "godhuli": payload["Godhuli_Muhurta"],
        }
        payload["Anandadi_Yoga"] = self.special_yoga_calculator.calculate_anandadi_yoga(
            jd_sr, jd_nsr, v_idx, tz, jd_at
        )
        payload["Amritadi_Yoga"] = self.special_yoga_calculator.calculate_amritadi_yoga(
            jd_sr, jd_nsr, v_idx, tz, jd_at
        )
        payload["Maitreya_Yoga"] = self.special_yoga_calculator.calculate_maitreya_yoga(
            jd_sr, jd_nsr, v_idx, payload["Lagna_Full_Day"], tz
        )
        payload["Gajachchhaya_Yoga"] = (
            self.special_yoga_calculator.calculate_gajachchhaya_yoga(
                jd_sr, jd_nsr, hindu_m, tz
            )
        )
        payload["Nakshatra_Shool"] = self.shoola_calculator.calculate_nakshatra_shool(
            self.interval_tracker.collect_nakshatra_intervals(jd_sr, jd_nsr), tz
        )
        payload["Chart_Auxiliary"] = {
            "Sun_Sign": Rasi(int(curr_p["Sun"] // 30.0)).get_name(),
            "Moon_Sign": Rasi(int(curr_p["Moon"] // 30.0)).get_name(),
        }
        payload["Mahadiksha_Guidance"] = self._build_mahadiksha_guidance(
            hindu_m, sun_sr
        )

        annotated = self._annotate(payload, rel_sr, tz)
        if cache_key is not None:
            if len(self.snapshot_cache) >= self.FESTIVAL_SNAPSHOT_CACHE_MAX:
                items = list(self.snapshot_cache.items())
                self.snapshot_cache = dict(
                    items[-self.FESTIVAL_SNAPSHOT_CACHE_TRIM_TO :]
                )
            self.snapshot_cache[cache_key] = annotated
        return annotated

    def _build_mahadiksha_guidance(
        self, hindu_month: dict[str, Any], sun_longitude: float
    ) -> dict[str, Any]:
        is_adhika_masa = bool(hindu_month.get("Is_Adhika", False))
        normalized = normalize(sun_longitude)
        ritu_index = int(math.floor(((normalized + 30.0) % 360.0) / 60.0))
        is_varsha_ritu = ritu_index == int(Ritu.Varsha)
        guidance = MahadikshaGuidance.evaluate(
            {
                "adhika_masa": is_adhika_masa,
                "varsha_ritu": is_varsha_ritu,
            }
        )
        name_map = {
            "ritual_guidance": "ritual guidance",
            "mahadiksha": "Mahadiksha",
            "guru_asta": "Jupiter combust",
            "shukra_asta": "Venus combust",
            "adhika_masa": "Adhika Masa",
            "varsha_ritu": "monsoon season",
            "eclipse_exception_for_eclipse_related_diksha": (
                "eclipse exception for eclipse-related diksha"
            ),
        }
        prohibitions = [
            {
                "key": key,
                "name": name_map.get(key, key),
                "active": key in guidance["blocking_conditions"],
            }
            for key in guidance["prohibitions"]
        ]
        exceptions = [
            {
                "key": key,
                "name": name_map.get(key, key),
            }
            for key in guidance["exceptions"]
        ]
        return {
            "type": guidance["type"],
            "type_name": name_map.get(str(guidance["type"]), str(guidance["type"])),
            "calendar_event": guidance["calendar_event"],
            "guidance_key": guidance["guidance_key"],
            "guidance_name": name_map.get(
                str(guidance["guidance_key"]), str(guidance["guidance_key"])
            ),
            "eligible": guidance["eligible"],
            "blocking_conditions": guidance["blocking_conditions"],
            "blocking_condition_names": [
                name_map.get(key, key) for key in guidance["blocking_conditions"]
            ],
            "prohibitions": prohibitions,
            "exceptions": exceptions,
            "exception_applied": guidance["exception_applied"],
            "context": {
                "adhika_masa": is_adhika_masa,
                "varsha_ritu": is_varsha_ritu,
            },
        }

    def _build_transitions(
        self,
        jd_s,
        jd_e,
        s_lon,
        m_lon,
        cs_lon,
        cm_lon,
        t_n,
        ct_n,
        n_idx,
        cn_idx,
        y_idx,
        cy_idx,
        k_idx,
        ck_idx,
        tz,
    ):
        return {
            "tithi": {
                "current": Tithi(ct_n).get_name(),
                "windows": [
                    self._fmt_win(i, "tithi", tz)
                    for i in self.interval_tracker.collect_tithi_intervals(jd_s, jd_e)
                ],
            },
            "nakshatra": {
                "current": Nakshatra(cn_idx % 27).get_name(),
                "windows": [
                    self._fmt_win(i, "nakshatra", tz)
                    for i in self.interval_tracker.collect_nakshatra_intervals(
                        jd_s, jd_e
                    )
                ],
                "padas": [
                    self._fmt_win(i, "pada", tz)
                    for i in self.interval_tracker.collect_nakshatra_pada_intervals(
                        jd_s, jd_e
                    )
                ],
            },
            "yoga": {
                "current": Yoga(cy_idx % 27).get_name(),
                "windows": [
                    self._fmt_win(i, "yoga", tz)
                    for i in self.interval_tracker.collect_yoga_intervals(jd_s, jd_e)
                ],
            },
            "karana": {
                # ck_idx is the karana number 1..60 of the lunar month.
                "current": (
                    STHIRA_KARANAS[ck_idx]
                    if ck_idx in STHIRA_KARANAS
                    else CHARA_KARANAS[(ck_idx - 2) % 7]
                ),
                "windows": [
                    self._fmt_win(i, "karana", tz)
                    for i in self.interval_tracker.collect_karana_intervals(jd_s, jd_e)
                ],
            },
            "moon_sign": {
                "current": Rasi(int(cm_lon // 30)).get_name(),
                "transitions": self.interval_tracker.collect_moon_sign_transitions(
                    jd_s, jd_e, tz
                ),
            },
            "sun_sign": {"current": Rasi(int(cs_lon // 30)).get_name()},
        }

    def get_festival_snapshot(
        self,
        date: datetime.date,
        lat: float,
        lon: float,
        tz: str,
        elev=0.0,
        calc_at=None,
        cal_type=None,
    ) -> dict[str, Any]:
        cal_type = cal_type or self.default_calendar_type()
        calc_key = calc_at.isoformat() if calc_at is not None else ""
        key = f"{date.isoformat()}|{lat}|{lon}|{tz}|{elev}|{cal_type}|{calc_key}"
        if key in self.festival_snapshot_cache:
            return self.festival_snapshot_cache[key]
        previous_snapshot_key = f"{(date - datetime.timedelta(days=1)).isoformat()}|{lat}|{lon}|{tz}|{elev}|{cal_type}|{calc_key}"
        previous_snapshot = self.festival_snapshot_cache.get(previous_snapshot_key)

        # Festival resolution needs sunrise Panchanga, lunar month context,
        # tithi/nakshatra boundaries, and sunset illumination. Building a full
        # daily payload here also calculates dozens of unrelated transit,
        # muhurta, and interval tables for every day in the year.
        birth = {
            "year": date.year,
            "month": date.month,
            "day": date.day,
            "hour": 0,
            "minute": 0,
            "second": 0,
            "timezone": tz,
            "latitude": lat,
            "longitude": lon,
            "elevation": elev,
        }
        sunrise, sunset = self.sun_service.get_sunrise_sunset(birth)
        next_date = date + datetime.timedelta(days=1)
        next_birth = {
            **birth,
            "year": next_date.year,
            "month": next_date.month,
            "day": next_date.day,
        }
        next_sunrise, _ = self.sun_service.get_sunrise_sunset(next_birth)
        previous_date = date - datetime.timedelta(days=1)
        previous_birth = {
            **birth,
            "year": previous_date.year,
            "month": previous_date.month,
            "day": previous_date.day,
        }
        previous_sunrise, previous_sunset = self.sun_service.get_sunrise_sunset(
            previous_birth
        )

        jd_sunrise = self.sun_service._to_julian_day(sunrise.replace(microsecond=0))
        jd_sunset = self.sun_service._to_julian_day(sunset.replace(microsecond=0))
        jd_next_sunrise = self.sun_service._to_julian_day(
            next_sunrise.replace(microsecond=0)
        )
        jd_previous_sunrise = self.sun_service._to_julian_day(
            previous_sunrise.replace(microsecond=0)
        )
        jd_previous_sunset = self.sun_service._to_julian_day(
            previous_sunset.replace(microsecond=0)
        )

        sunrise_birth = {
            **birth,
            "hour": sunrise.hour,
            "minute": sunrise.minute,
            "second": sunrise.second,
        }
        sun_moon = self.astronomy.get_planets(sunrise_birth)
        sun_lon, moon_lon = sun_moon["Sun"], sun_moon["Moon"]
        tithi = self.panchanga.calculate_tithi(sun_lon, moon_lon)
        moonrise, moonset = (None, None)
        if self._festival_snapshot_needs_moonrise(tithi["index"]):
            moonrise, moonset = self.sun_service.get_moonrise_moonset(birth)
        nak_name, nak_pada, nak_lord = self.panchanga.get_nakshatra_info(moon_lon)
        vara = self.panchanga.calculate_vara(sunrise_birth, self.sun_service)

        previous_context = (previous_snapshot or {}).get("Resolution_Context") or {}
        previous_tithi_index = int(previous_context.get("tithi_index_abs", 0) or 0)
        if (
            previous_tithi_index % 30 + 1 == tithi["index"]
            and previous_context.get("tithi_end_jd") is not None
        ):
            tithi_start_jd = float(previous_context["tithi_end_jd"])
        else:
            tithi_start_jd = self.transit_engine.find_angle_crossing(
                jd_sunrise,
                (tithi["index"] - 1) * 12.0,
                -1,
                self.transit_engine.get_moon_sun_angle,
            )
        tithi_end_jd = self.transit_engine.find_angle_crossing(
            jd_sunrise,
            tithi["index"] * 12.0,
            1,
            self.transit_engine.get_moon_sun_angle,
        )
        nak_idx = int(moon_lon // (360.0 / 27.0))
        previous_nakshatra_index = int(previous_context.get("nakshatra_index", 0) or 0)
        if (
            previous_nakshatra_index % 27 + 1 == nak_idx + 1
            and previous_context.get("nakshatra_end_jd") is not None
        ):
            nak_start_jd = float(previous_context["nakshatra_end_jd"])
        else:
            nak_start_jd = self.transit_engine.find_angle_crossing(
                jd_sunrise,
                nak_idx * (360.0 / 27.0),
                -1,
                self.transit_engine.get_moon_longitude,
            )
        nak_end_jd = self.transit_engine.find_angle_crossing(
            jd_sunrise,
            (nak_idx + 1) * (360.0 / 27.0),
            1,
            self.transit_engine.get_moon_longitude,
        )
        nakshatra_windows = [
            self._fmt_win(interval, "nakshatra", tz)
            for interval in self.interval_tracker.collect_nakshatra_intervals(
                jd_sunrise, jd_next_sunrise
            )
        ]
        # Ṣaṇṇavati membership consumes only Vyatipata and Vaidhriti windows;
        # the general collector solves every Yoga transition in the day.
        yoga_windows = []
        yoga_targets = {17, 27}
        yoga_segment = 360.0 / 27.0
        yoga_index = (
            int(
                normalize(self.transit_engine.get_sun_moon_sum(jd_sunrise + 1e-6))
                // yoga_segment
            )
            % 27
        ) + 1
        if yoga_index in yoga_targets:
            yoga_start_jd = self.transit_engine.find_angle_crossing(
                jd_sunrise,
                (yoga_index - 1) * yoga_segment,
                -1,
                self.transit_engine.get_sun_moon_sum,
            )
            yoga_end_jd = self.transit_engine.find_angle_crossing(
                jd_sunrise,
                yoga_index * yoga_segment,
                1,
                self.transit_engine.get_sun_moon_sum,
            )
            yoga_windows.append(
                {
                    "name": Yoga(yoga_index - 1).get_name(),
                    "type": "yoga",
                    "index": yoga_index,
                    "start_jd": yoga_start_jd,
                    "end_jd": yoga_end_jd,
                }
            )
        else:
            yoga_end_jd = self.transit_engine.find_angle_crossing(
                jd_sunrise,
                yoga_index * yoga_segment,
                1,
                self.transit_engine.get_sun_moon_sum,
            )
            next_yoga_index = (yoga_index % 27) + 1
            if next_yoga_index in yoga_targets and yoga_end_jd < jd_next_sunrise:
                next_yoga_end_jd = self.transit_engine.find_angle_crossing(
                    yoga_end_jd + 1e-6,
                    next_yoga_index * yoga_segment,
                    1,
                    self.transit_engine.get_sun_moon_sum,
                )
                yoga_windows.append(
                    {
                        "name": Yoga(next_yoga_index - 1).get_name(),
                        "type": "yoga",
                        "index": next_yoga_index,
                        "start_jd": yoga_end_jd,
                        "end_jd": next_yoga_end_jd,
                    }
                )

        hindu_month = next(
            (
                context
                for context in self._festival_month_contexts
                if context["Amanta_Start_JD"] <= jd_sunrise < context["Amanta_End_JD"]
            ),
            None,
        )
        if hindu_month is None:
            hindu_month = self.get_true_hindu_month(jd_sunrise)
            self._festival_month_contexts.append(hindu_month)
        era_years = self._resolve_era_years_for_hindu_month(hindu_month, tz)
        samvatsara = self.panchanga.build_samvatsara_calendar_fields(
            era_years["Vikram_Samvat"],
            era_years["Saka_Samvat"],
            era_years["Gujarati_Samvat"],
            date,
        )
        ayanamsa = self.astronomy.get_ayanamsa(jd_sunrise)
        sayana_sun_lon = normalize(sun_lon + ayanamsa)
        hindu_calendar = {
            **hindu_month,
            **era_years,
            **samvatsara,
            "Ritu": self.panchanga.get_ritu(sun_lon),
            "Ayana": self.panchanga.get_ayana(sun_lon),
            "Sayana_Ritu": self.panchanga.get_ritu(sayana_sun_lon),
            "Sayana_Ayana": self.panchanga.get_ayana(sayana_sun_lon),
            "Calendar_Type": str(cal_type).lower(),
        }

        sunset_planets = self.astronomy.get_planets(
            {
                **birth,
                "hour": sunset.hour,
                "minute": sunset.minute,
                "second": sunset.second,
            }
        )
        sunset_elongation = minimal_angular_separation(
            sunset_planets["Moon"], sunset_planets["Sun"]
        )
        previous_sunset_planets = self.astronomy.get_planets(
            {
                **previous_birth,
                "hour": previous_sunset.hour,
                "minute": previous_sunset.minute,
                "second": previous_sunset.second,
            }
        )
        previous_sunset_elongation = minimal_angular_separation(
            previous_sunset_planets["Moon"], previous_sunset_planets["Sun"]
        )
        sankranti = self._check_sankranti_detailed(
            date, tz, jd_sunrise, jd_sunset, lat, lon
        )
        ekadashi = self.ekadashi_parana_calculator.build_ekadashi_observance(
            tithi["index"],
            tithi_start_jd,
            tithi_end_jd,
            jd_sunrise,
            jd_sunset,
            jd_next_sunrise,
            tz,
            lat,
            lon,
            jd_previous_sunrise,
            hindu_month["Month_Amanta_En"],
            tithi["paksha"],
        )

        snap = {
            "Tithi": tithi,
            "Vara": vara,
            "Nakshatra": {"name": nak_name, "pada": nak_pada, "lord": nak_lord},
            "Sun_Sign_Index": int(sun_lon // 30.0) % 12,
            "Hindu_Calendar": hindu_calendar,
            "Sunrise": format_time(sunrise),
            "Sunset": format_time(sunset),
            "Moonrise": format_time(moonrise) if moonrise else None,
            "Moonset": format_time(moonset) if moonset else None,
            "Moonrise_JD": self.sun_service._to_julian_day(
                moonrise.replace(microsecond=0)
            )
            if moonrise
            else None,
            "Moonset_JD": self.sun_service._to_julian_day(
                moonset.replace(microsecond=0)
            )
            if moonset
            else None,
            "Nakshatra_Windows": nakshatra_windows,
            "Yoga_Windows": yoga_windows,
            "Ekadashi_Observance": ekadashi,
            "Resolution_Context": {
                "sunrise_jd": jd_sunrise,
                "previous_sunrise_jd": jd_previous_sunrise,
                "sunset_jd": jd_sunset,
                "next_sunrise_jd": jd_next_sunrise,
                "next_sunrise_iso": format_date_time(next_sunrise),
                "tithi_index_abs": tithi["index"],
                "tithi_index_phase": tithi["index"] - 15
                if tithi["index"] > 15
                else tithi["index"],
                "paksha": tithi["paksha"],
                "sun_longitude": sun_lon,
                "moon_longitude": moon_lon,
                "sunrise_iso": format_date_time(sunrise),
                "previous_sunrise_iso": format_date_time(previous_sunrise),
                "sunset_iso": format_date_time(sunset),
                "prev_tithi_end_jd": tithi_start_jd,
                "tithi_start_jd": tithi_start_jd,
                "tithi_end_jd": tithi_end_jd,
                "nakshatra_index": nak_idx + 1,
                "nakshatra_start_jd": nak_start_jd,
                "nakshatra_end_jd": nak_end_jd,
                "moonrise_jd": self.sun_service._to_julian_day(
                    moonrise.replace(microsecond=0)
                )
                if moonrise
                else None,
                "moonset_jd": self.sun_service._to_julian_day(
                    moonset.replace(microsecond=0)
                )
                if moonset
                else None,
                "moon_sun_elongation_at_sunset_degrees": sunset_elongation,
                "moon_illumination_at_sunset_percent": (
                    1.0 - math.cos(math.radians(sunset_elongation))
                )
                * 50.0,
                "previous_moon_sun_elongation_at_sunset_degrees": previous_sunset_elongation,
                "previous_moon_illumination_at_sunset_percent": (
                    1.0 - math.cos(math.radians(previous_sunset_elongation))
                )
                * 50.0,
                "previous_sunset_jd": jd_previous_sunset,
                "observer_latitude": lat,
                "observer_longitude": lon,
                "observer_elevation_m": elev,
                "observer_timezone": tz,
                "sankranti_rashi": sankranti["rashi"] if sankranti else None,
                "sankranti_jd": sankranti["jd"] if sankranti else None,
            },
        }
        if len(self.festival_snapshot_cache) >= self.FESTIVAL_SNAPSHOT_CACHE_MAX:
            items = list(self.festival_snapshot_cache.items())
            self.festival_snapshot_cache = dict(
                items[-self.FESTIVAL_SNAPSHOT_CACHE_TRIM_TO :]
            )
        self.festival_snapshot_cache[key] = snap
        return snap

    def _festival_snapshot_needs_moonrise(self, tithi_index: int) -> bool:
        # Crescent visibility and moonrise-vyapini vrata rules only inspect
        # moonrise/moonset near Amavasya or on tithis with moonrise rules.
        # Avoid a rise/set ephemeris search on the other ~300 yearly dates.
        chandra_window = {29, 30, 1, 2, 3}
        if tithi_index in chandra_window:
            return True
        if self._festival_moonrise_tithi_indices is None:
            target_tithis: set[int] = set()
            for rules in self.festival_service.expand_festival_rules().values():
                if str(rules.get("karmakala_type", "")).lower() != "moonrise":
                    continue
                raw_tithis = rules.get("tithi", [])
                raw_tithis = (
                    raw_tithis if isinstance(raw_tithis, list) else [raw_tithis]
                )
                for value in raw_tithis:
                    try:
                        target = int(value)
                    except (TypeError, ValueError):
                        continue
                    if 1 <= target <= 30:
                        paksha = str(
                            rules.get("paksha")
                            or rules.get("paksha_amanta")
                            or rules.get("paksha_purnimanta")
                            or "Both"
                        ).lower()
                        absolute_targets = (
                            {target}
                            if paksha == "shukla"
                            else {target + 15}
                            if paksha == "krishna"
                            else {target, target + 15}
                        )
                        # A neighboring sunrise tithi can still contain the
                        # required tithi at moonrise later that night.
                        for absolute_target in absolute_targets:
                            target_tithis.update(
                                {
                                    (absolute_target - 2) % 30 + 1,
                                    absolute_target,
                                    absolute_target % 30 + 1,
                                }
                            )
            self._festival_moonrise_tithi_indices = target_tithis
        return tithi_index in self._festival_moonrise_tithi_indices

    def get_festival_year_calendar(
        self,
        year: int,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calculation_at: datetime.datetime | None = None,
        calendar_type: str | None = None,
        selection: str = "all",
    ) -> dict[str, Any]:
        calendar_type = calendar_type or self.default_calendar_type()
        _cache_key = f"{year}|{lat}|{lon}|{tz}|{elevation}|{calendar_type}|{selection}"
        if _cache_key in self._festival_year_cache:
            return self._festival_year_cache[_cache_key]
        if selection == "festivals":
            all_key = f"{year}|{lat}|{lon}|{tz}|{elevation}|{calendar_type}|all"
            all_calendar = self._festival_year_cache.get(all_key)
            if all_calendar is not None:
                flat = [
                    entry
                    for entry in all_calendar["flat"]
                    if not bool(entry.get("festival", {}).get("fasting", False))
                ]
                by_date: dict[str, list[dict[str, Any]]] = {}
                for entry in flat:
                    by_date.setdefault(entry["date"], []).append(entry["festival"])
                for date_key, festivals in list(by_date.items()):
                    by_date[date_key] = self._sort_festival_entries_like_core(festivals)
                result = {
                    "festival_day_count": len(by_date),
                    "festival_entry_count": len(flat),
                    "by_date": dict(sorted(by_date.items())),
                    "flat": flat,
                }
                self._festival_year_cache[_cache_key] = result
                return result
        self.festival_service.calendar_type = str(calendar_type).lower()
        self.festival_service.timezone = tz
        festivals_by_date = {}
        flat = []
        start = datetime.date(year, 1, 1)
        end = datetime.date(year, 12, 31)
        range_start = start - datetime.timedelta(days=3)
        range_end = end + datetime.timedelta(days=3)

        # Pre-cache snapshots for the whole year plus buffers
        snaps = {}

        def get_snap(d):
            ds = d.isoformat()
            if ds not in snaps:
                snaps[ds] = self.get_festival_snapshot(
                    d, lat, lon, tz, elevation, calculation_at, calendar_type
                )
            return snaps[ds]

        day_count = (range_end - range_start).days + 1
        for i in range(day_count):
            d = range_start + datetime.timedelta(days=i)
            get_snap(d)

        for i in range(day_count):
            d = range_start + datetime.timedelta(days=i)

            yesterday = get_snap(d - datetime.timedelta(days=1))
            today = get_snap(d)
            tomorrow = get_snap(d + datetime.timedelta(days=1))

            res = self.festival_service.resolve_festivals_for_date(
                d,
                today,
                tomorrow,
                yesterday,
                fetch_historical=get_snap,
                selection=selection,
            )
            self._append_derived_vaishnava_observances(
                d, today, tomorrow, yesterday, res, selection
            )
            if res:
                for f in res:
                    date_key = self._festival_observance_date(f, d.isoformat())
                    festivals_by_date.setdefault(date_key, []).append(f)
                    flat.append({"date": date_key, "festival": f})
        self._append_relative_day_festivals(
            start, end, tz, festivals_by_date, flat, get_snap, selection
        )
        flat = self._suppress_weak_relative_day_children(flat, get_snap)
        flat = self._consolidate_adjacent_festivals_by_winning_score(flat, tz)
        flat = self._consolidate_yearly_single_observance_festivals(flat)
        if selection != "vrats":
            flat = self._suppress_adjacent_masik_shivaratri(flat)

        start_key = start.isoformat()
        end_key = end.isoformat()
        flat = [entry for entry in flat if start_key <= str(entry["date"]) <= end_key]
        festivals_by_date = {}
        for entry in flat:
            festivals_by_date.setdefault(entry["date"], []).append(entry["festival"])
        for date_key, festivals in list(festivals_by_date.items()):
            festivals_by_date[date_key] = self._sort_festival_entries_like_core(
                festivals
            )
        festivals_by_date = dict(sorted(festivals_by_date.items()))

        result = {
            "festival_day_count": len(festivals_by_date),
            "festival_entry_count": len(flat),
            "by_date": festivals_by_date,
            "flat": flat,
        }
        self._festival_year_cache[_cache_key] = result
        return result

    def _sort_festival_entries_like_core(self, festivals):
        precedence_pairs = [
            ("Swaminarayan Kurma Jayanti", "Chandra Darshana"),
            ("Swaminarayan Rathyatra", "Chandra Darshana"),
            ("Swaminarayan Rathyatra", "Darsha Amavasya"),
            ("Hindola Festival Begins", "Ishti"),
            ("Ramanand Swami Appearance Festival", "Kalashtami"),
            ("Ramanand Swami Appearance Festival", "Masik Krishna Janmashtami"),
            ("Nara-Narayan Arjun Janmotsav", "Samaveda Upakarma"),
            ("Nara-Narayan Arjun Janmotsav", "Chandra Darshana"),
            ("Samaveda Upakarma", "Chandra Darshana"),
        ]
        ordered = list(festivals)

        def name_of(item):
            return str(
                item.get("name_key")
                or item.get("name")
                or item.get("festival_name")
                or ""
            )

        changed = True
        while changed:
            changed = False
            names = [name_of(item) for item in ordered]
            for before, after in precedence_pairs:
                if before not in names or after not in names:
                    continue
                before_index = names.index(before)
                after_index = names.index(after)
                if before_index < after_index:
                    continue
                item = ordered.pop(before_index)
                ordered.insert(after_index, item)
                changed = True
                break
        return ordered

    def _festival_observance_date(self, festival, fallback):
        return str(festival.get("resolution", {}).get("observance_date") or fallback)

    def _append_derived_vaishnava_observances(
        self, date, today, tomorrow, yesterday, festivals, selection="all"
    ):
        yesterday = yesterday or {}
        today_vaishnava = (today.get("Ekadashi_Observance") or {}).get(
            "ekadashi_vaishnava"
        ) or {}
        yesterday_vaishnava = (yesterday.get("Ekadashi_Observance") or {}).get(
            "ekadashi_vaishnava"
        ) or {}

        if (
            today_vaishnava.get("fasting_day") == "Today"
            and yesterday_vaishnava.get("fasting_day") != "Tomorrow_Mahadvadashi"
        ):
            self._append_derived_festival(
                festivals,
                "ISKCON Ekadashi",
                {
                    "type": "derived_vaishnava_ekadashi",
                    "description": "Vaishnava / ISKCON Ekadashi fasting day resolved from sunrise and Arunodaya rules",
                    "deity": "Vishnu",
                    "fasting": True,
                    "regions": ["Pan-India"],
                    "aliases": ["Vaishnava Ekadashi"],
                },
                date.isoformat(),
                "vaishnava_ekadashi_today",
                selection,
            )

        if yesterday_vaishnava.get("fasting_day") == "Tomorrow_Mahadvadashi":
            reason = str(yesterday_vaishnava.get("status") or "Mahadvadashi")
            if reason == "Viddha":
                reason = "Viddha_Ekadashi"
            mahadwadashi = self._mahadwadashi_subtype_for_vaishnava_decision(
                yesterday_vaishnava
            )
            self._append_derived_festival(
                festivals,
                "ISKCON Ekadashi",
                {
                    "type": "derived_vaishnava_ekadashi",
                    "description": "Vaishnava / ISKCON Ekadashi fasting day resolved from sunrise and Arunodaya rules",
                    "deity": "Vishnu",
                    "fasting": True,
                    "regions": ["Pan-India"],
                    "aliases": ["Vaishnava Ekadashi"],
                },
                date.isoformat(),
                reason,
                selection,
            )
            self._append_derived_festival(
                festivals,
                "Mahadwadashi",
                {
                    "type": "derived_mahadvadashi",
                    "description": mahadwadashi["description"],
                    "deity": "Vishnu",
                    "fasting": True,
                    "regions": ["Pan-India"],
                    "aliases": mahadwadashi["aliases"],
                },
                date.isoformat(),
                reason,
                selection,
            )

        if (
            yesterday_vaishnava.get("fasting_day") == "Tomorrow"
            and yesterday_vaishnava.get("case_key")
            == "vaishnava_satsangijivan_ekadashi_vriddhi_second_day"
        ):
            self._append_derived_festival(
                festivals,
                "Mahadwadashi",
                {
                    "type": "derived_mahadvadashi",
                    "description": "Unmilini Mahadwadashi occurs when Ekadashi extends to a second sunrise and Dwadashi begins on the selected fasting day.",
                    "deity": "Vishnu",
                    "fasting": True,
                    "regions": ["Pan-India"],
                    "aliases": ["Unmilini Mahadwadashi", "Vaishnava Mahadwadashi"],
                },
                date.isoformat(),
                "Unmilini_Mahadwadashi",
                selection,
            )

        if (
            today_vaishnava.get("fasting_day") == "Today"
            and today_vaishnava.get("case_key")
            == "vaishnava_trisparsha_dwadashi_kshaya"
        ):
            self._append_derived_festival(
                festivals,
                "Mahadwadashi",
                {
                    "type": "derived_mahadvadashi",
                    "description": "Trisparsha Mahadwadashi occurs when Ekadashi, a lost Dwadashi and Trayodashi meet within the same sunrise-to-sunrise day.",
                    "deity": "Vishnu",
                    "fasting": True,
                    "regions": ["Pan-India"],
                    "aliases": ["Trisparsha Mahadwadashi", "Vaishnava Mahadwadashi"],
                },
                date.isoformat(),
                "Trisparsha_Mahadvadashi",
                selection,
            )

        if self._is_vijaya_mahadwadashi(today):
            self._append_derived_festival(
                festivals,
                "Mahadwadashi",
                {
                    "type": "derived_mahadvadashi",
                    "description": "Vijaya Mahadwadashi occurs when Shukla Dwadashi coincides with Shravana nakshatra.",
                    "deity": "Vishnu",
                    "fasting": True,
                    "regions": ["Pan-India"],
                    "aliases": ["Vijaya Mahadwadashi", "Vaishnava Mahadwadashi"],
                },
                date.isoformat(),
                "Vijaya_Mahadvadashi",
                selection,
            )

        if not any(
            str(f.get("name") or f.get("name_key") or "") == "ISKCON Ekadashi"
            for f in festivals
        ):
            for festival in festivals:
                raw_name = str(festival.get("name_key") or festival.get("name") or "")
                if raw_name in {"", "ISKCON Ekadashi", "Mahadwadashi"}:
                    continue
                if "Ekadashi" not in raw_name:
                    continue

                resolution = festival.get("resolution") or {}
                if str(resolution.get("observance_date") or "") != date.isoformat():
                    continue

                decision = resolution.get("decision") or {}
                ekadashi_selection = decision.get("ekadashi_selection") or {}
                fasting_day = str(ekadashi_selection.get("fasting_day") or "")
                winning_reason = str(
                    (festival.get("rules_applied") or {}).get("winning_reason_key")
                    or (festival.get("rules_applied") or {}).get("winning_reason")
                    or decision.get("winning_reason")
                    or ""
                )
                if fasting_day and not (
                    fasting_day == "Today" or fasting_day.startswith("Tomorrow")
                ):
                    continue

                observance_date = date.isoformat()
                reason = "vaishnava_ekadashi_from_named_ekadashi_selection"
                if winning_reason == "target_tithi_entry_before_madhyahna":
                    observance_date = (date + datetime.timedelta(days=1)).isoformat()
                    reason = "vaishnava_ekadashi_from_entry_day_named_ekadashi"
                elif not fasting_day:
                    reason = "vaishnava_ekadashi_from_named_ekadashi"

                self._append_derived_festival(
                    festivals,
                    "ISKCON Ekadashi",
                    {
                        "type": "derived_vaishnava_ekadashi",
                        "description": "Vaishnava / ISKCON Ekadashi fasting day resolved from sunrise and Arunodaya rules",
                        "deity": "Vishnu",
                        "fasting": True,
                        "regions": ["Pan-India"],
                        "aliases": ["Vaishnava Ekadashi"],
                    },
                    observance_date,
                    reason,
                    selection,
                )
                break

        is_adhika_today = bool(today.get("Hindu_Calendar", {}).get("Is_Adhika", False))
        is_adhika_yesterday = bool(
            yesterday.get("Hindu_Calendar", {}).get("Is_Adhika", False)
        )
        is_adhika_tomorrow = bool(
            tomorrow.get("Hindu_Calendar", {}).get("Is_Adhika", False)
        )

        if is_adhika_today and not is_adhika_yesterday:
            self._append_derived_festival(
                festivals,
                "Purushottam Maas Begins",
                {
                    "type": "derived_adhika_month_boundary",
                    "description": "Beginning of Purushottam Maas, the intercalary lunar month dedicated to Lord Vishnu",
                    "deity": "Vishnu",
                    "regions": ["Pan-India"],
                },
                date.isoformat(),
                "adhika_month_begin",
                selection,
            )

        if is_adhika_today and not is_adhika_tomorrow:
            self._append_derived_festival(
                festivals,
                "Purushottam Maas Ends",
                {
                    "type": "derived_adhika_month_boundary",
                    "description": "Conclusion of Purushottam Maas, the intercalary lunar month dedicated to Lord Vishnu",
                    "deity": "Vishnu",
                    "regions": ["Pan-India"],
                },
                date.isoformat(),
                "adhika_month_end",
                selection,
            )

    def _mahadwadashi_subtype_for_vaishnava_decision(self, decision):
        case_key = str(decision.get("case_key") or "")
        status = str(decision.get("status") or "")
        subtype_by_case = {
            "vaishnava_satsangijivan_dwadashi_vriddhi_mahadvadashi": "Vanjuli Mahadwadashi",
            "vaishnava_kshaya_mahadvadashi": "Unmilini Mahadwadashi",
            "vaishnava_unmillani_mahadvadashi": "Unmilini Mahadwadashi",
            "vaishnava_satsangijivan_ekadashi_vriddhi_dwadashi_kshaya": "Pakshavarddhini Mahadwadashi",
            "vaishnava_pakshavarddhini_mahadvadashi": "Pakshavarddhini Mahadwadashi",
            "vaishnava_satsangijivan_dashami_kshaya_mahadvadashi": "Vijaya Mahadwadashi",
            "vaishnava_dashami_55_ghati_vedha": "Trisparsha Mahadwadashi",
            "vaishnava_trisparsha_dwadashi_kshaya": "Trisparsha Mahadwadashi",
        }
        subtype_by_status = {
            "Dvadashi_Vriddhi_Mahadvadashi": "Vanjuli Mahadwadashi",
            "Kshaya_Ekadashi": "Unmilini Mahadwadashi",
            "Unmillani_Mahadvadashi": "Unmilini Mahadwadashi",
            "Vriddhi_Ekadashi_Dvadashi_Kshaya": "Pakshavarddhini Mahadwadashi",
            "Pakshavarddhini_Mahadvadashi": "Pakshavarddhini Mahadwadashi",
            "Dashami_Kshaya": "Vijaya Mahadwadashi",
            "Viddha_Ekadashi": "Trisparsha Mahadwadashi",
            "Trisparsha_Mahadvadashi": "Trisparsha Mahadwadashi",
        }
        subtype = subtype_by_case.get(case_key) or subtype_by_status.get(status)
        aliases = ["Vaishnava Mahadwadashi"]
        if subtype:
            aliases.insert(0, subtype)

        return {
            "aliases": aliases,
            "description": (
                f"{subtype} fasting day observed in the Vaishnava Ekadashi tradition"
                if subtype
                else "Mahadwadashi fasting day observed in the Vaishnava Ekadashi tradition"
            ),
        }

    def _is_vijaya_mahadwadashi(self, today):
        tithi_index = int(
            (today.get("Ekadashi_Observance") or {}).get(
                "phase_tithi_number", (today.get("Tithi") or {}).get("index", 0)
            )
            or 0
        )
        phase_tithi = ((tithi_index - 1) % 15) + 1
        paksha = str((today.get("Tithi") or {}).get("paksha") or "")
        nakshatra = str((today.get("Nakshatra") or {}).get("name") or "")

        return phase_tithi == 12 and paksha == "Shukla" and nakshatra == "Shravana"

    def _append_derived_festival(
        self, festivals, name, rules, observance_date, reason, selection="all"
    ):
        if not self.festival_service._should_include_festival_rules(rules, selection):
            return
        if any(str(f.get("name") or "") == name for f in festivals):
            return
        festival = self.festival_service.build_festival_payload(
            name,
            rules,
            {
                "festival_name": name,
                "standard_date": observance_date,
                "observance_date": observance_date,
                "observance_note": None,
                "decision": {
                    "winning_reason": reason,
                    "winning_score": 1000,
                },
            },
        )
        festivals.append(festival)

    def _append_relative_day_festivals(
        self, start, end, tz, festivals_by_date, flat, get_snap=None, selection="all"
    ):
        for fest_name, rules in self.festival_service.FESTIVALS.items():
            if str(rules.get("type", "")) != "day_after":
                continue
            if not self.festival_service._should_include_festival_rules(
                rules, selection
            ):
                continue
            parent = str(rules.get("parent_festival", ""))
            days_after = int(rules.get("days_after", 1))
            if not parent:
                continue
            scan_start = start
            scan_end = end
            parent_names = set(self.festival_service.parent_festival_name_set(parent))
            for offset in range((scan_end - scan_start).days + 1):
                relative_date = scan_start + datetime.timedelta(days=offset)
                parent_date = relative_date - datetime.timedelta(days=days_after)
                parent_found = False

                # Prefer already-resolved festival names (required for days_after==0
                # same-day linked parents such as Chandan Yatra Begins).
                observed_festivals = festivals_by_date.get(parent_date.isoformat(), [])
                for observed in list(observed_festivals):
                    raw_observed = str(
                        observed.get("resolution", {}).get("festival_name")
                        or observed.get("name_key")
                        or ""
                    )
                    display_observed = str(observed.get("name") or "")
                    aliases = {
                        str(a) for a in (observed.get("aliases") or []) if a is not None
                    }
                    if (
                        raw_observed in parent_names
                        or display_observed in parent_names
                        or aliases.intersection(parent_names)
                    ):
                        parent_date = datetime.date.fromisoformat(
                            str(
                                observed.get("resolution", {}).get("observance_date")
                                or observed.get("date")
                                or parent_date.isoformat()
                            )
                        )
                        parent_found = True
                        break

                if (
                    parent_found
                    and get_snap is not None
                    and self._previous_day_has_stronger_parent_resolution(
                        parent, parent_date, get_snap
                    )
                ):
                    parent_found = False

                if not parent_found and get_snap is not None:
                    # Use classical parent resolver + month gate (PHP parentObservanceMatchesDate).
                    # Do NOT fall back to bare tithi matching (that made Nand Mahotsav monthly).
                    parent_obs = self.festival_service.parent_observance_matches_date(
                        parent, parent_date, get_snap
                    )
                    parent_found = (
                        parent_obs == parent_date.isoformat()
                        or self.festival_service.snapshot_contains_festival_name(
                            get_snap(parent_date), parent
                        )
                    ) and not self._previous_day_has_stronger_parent_resolution(
                        parent, parent_date, get_snap
                    )

                if not parent_found:
                    continue
                if self._previous_day_has_stronger_parent_resolution(
                    parent, parent_date, get_snap
                ):
                    continue
                key = relative_date.isoformat()
                if any(
                    str(item.get("name_key") or item.get("name") or "") == fest_name
                    for item in festivals_by_date.get(key, [])
                ):
                    continue
                if days_after == 0:
                    note = f"Linked to {parent} on the same observance day."
                    winning_reason = "same_day_linked_parent_festival"
                else:
                    note = f"Observed {days_after} day(s) after {parent}"
                    winning_reason = "day_after_parent_festival"
                festival = self.festival_service.build_festival_payload(
                    fest_name,
                    rules,
                    {
                        "festival_name": fest_name,
                        "standard_date": key,
                        "observance_date": key,
                        "observance_note": note,
                        "decision": {
                            "winning_reason": winning_reason,
                            "parent_festival": parent,
                            "parent_observance_date": parent_date.isoformat(),
                            "days_after": days_after,
                            "winning_score": 1000,
                        },
                    },
                )
                festivals_by_date.setdefault(key, []).append(festival)
                flat.append({"date": key, "festival": festival})

    def _day_after_parent_matches(self, parent_name, parent_date, snapshot):
        parent_rules = self.festival_service.FESTIVALS.get(parent_name)
        if not parent_rules:
            parent_rules = self.festival_service.expand_festival_rules().get(
                parent_name
            )
        if not parent_rules or not snapshot:
            return False
        tithi = snapshot.get("Tithi") or {}
        absolute_tithi = int(tithi.get("index") or 0)
        if absolute_tithi <= 0:
            return False
        paksha = str(tithi.get("paksha") or "Shukla")
        relative_tithi = absolute_tithi - 15 if absolute_tithi > 15 else absolute_tithi
        tithi_for_matching = (
            relative_tithi if parent_rules.get("paksha") is not None else absolute_tithi
        )
        return self.festival_service.matches_festival_rules(
            parent_date, parent_rules, tithi_for_matching, paksha, snapshot
        )

    def _previous_day_has_stronger_parent_resolution(
        self, parent_name, candidate_date, get_snap
    ):
        parent_rules = self.festival_service.expand_festival_rules().get(parent_name)
        if not parent_rules or get_snap is None:
            return False
        if not (
            parent_rules.get("resolver") == "classical"
            or parent_rules.get("nakshatra_only")
        ):
            return False

        parent_snapshot = get_snap(candidate_date)
        parent_tomorrow = get_snap(candidate_date + datetime.timedelta(days=1))
        parent_yesterday_date = candidate_date - datetime.timedelta(days=1)
        parent_yesterday = get_snap(parent_yesterday_date)

        if parent_rules.get("resolver") == "classical":
            resolved = self.festival_service.rule_engine.resolve_major_festival(
                parent_name,
                parent_rules,
                candidate_date,
                parent_snapshot,
                parent_tomorrow,
                get_snap,
            )
            previous = self.festival_service.rule_engine.resolve_major_festival(
                parent_name,
                parent_rules,
                parent_yesterday_date,
                parent_yesterday,
                parent_snapshot,
                get_snap,
            )
        else:
            resolved = self.festival_service.rule_engine.resolve_nakshatra_festival(
                parent_name,
                parent_rules,
                candidate_date,
                parent_snapshot,
                parent_tomorrow,
            )
            previous = self.festival_service.rule_engine.resolve_nakshatra_festival(
                parent_name,
                parent_rules,
                parent_yesterday_date,
                parent_yesterday,
                parent_snapshot,
            )

        if (
            not isinstance(previous, dict)
            or previous.get("observance_date") != parent_yesterday_date.isoformat()
        ):
            return False

        current_reason = str(
            (resolved or {}).get("decision", {}).get("winning_reason_key")
            or (resolved or {}).get("decision", {}).get("winning_reason")
            or ""
        )
        previous_reason = str(
            previous.get("decision", {}).get("winning_reason_key")
            or previous.get("decision", {}).get("winning_reason")
            or ""
        )
        current_score = int(
            (resolved or {}).get("decision", {}).get("winning_score", -1)
        )
        previous_score = int(previous.get("decision", {}).get("winning_score", -1))

        if previous_score > current_score and previous_score >= 0:
            return True

        return current_reason in {
            "target_at_sunrise",
            "target tithi at sunrise",
        } and previous_reason in {
            "target_at_karmakala",
            "target tithi at karmakala",
            "target_covers_full_karmakala",
        }

    def _suppress_weak_relative_day_children(self, flat, get_snap):
        filtered = []
        for entry in flat:
            festival = entry.get("festival") or {}
            decision = (festival.get("resolution") or {}).get("decision") or {}
            parent = str(decision.get("parent_festival") or "")
            parent_observance = str(decision.get("parent_observance_date") or "")
            if parent and parent_observance:
                try:
                    parent_date = datetime.date.fromisoformat(parent_observance)
                except ValueError:
                    parent_date = None
                if (
                    parent_date is not None
                    and self._previous_day_has_stronger_parent_resolution(
                        parent, parent_date, get_snap
                    )
                ):
                    continue
            filtered.append(entry)
        return filtered

    def _consolidate_adjacent_festivals_by_winning_score(self, flat, tz):
        grouped = {}
        for idx, entry in enumerate(flat):
            name = str(
                entry["festival"].get("resolution", {}).get("festival_name_key")
                or entry["festival"].get("name_key")
                or entry["festival"].get("resolution", {}).get("festival_name")
                or entry["festival"].get("name")
                or entry["festival"].get("festival_name")
                or ""
            )
            if name:
                grouped.setdefault(name, []).append({"idx": idx, "entry": entry})
        remove = set()
        for items in grouped.values():
            items.sort(key=lambda x: x["entry"]["date"])
            clusters, current, prev = [], [], None
            for item in items:
                cur = datetime.date.fromisoformat(item["entry"]["date"])
                if prev is None or (cur - prev).days <= 1:
                    current.append(item)
                else:
                    clusters.append(current)
                    current = [item]
                prev = cur
            if current:
                clusters.append(current)
            for cluster in clusters:
                if len(cluster) <= 1:
                    continue
                best = None
                for cand in cluster:
                    festival = cand["entry"]["festival"]
                    rules = festival.get("rules_applied", {})
                    basis = festival.get("calculation_basis", {})
                    decision = festival.get("resolution", {}).get("decision", {}) or {}
                    score = int(
                        rules.get("winning_score", decision.get("winning_score", -1))
                        or -1
                    )
                    reason = str(
                        rules.get("winning_reason", decision.get("winning_reason", ""))
                        or ""
                    )
                    # Always prefer machine key (localized winning_reason is display text).
                    reason_key = str(
                        rules.get("winning_reason_key")
                        or decision.get("winning_reason_key")
                        or reason
                    )
                    date = cand["entry"]["date"]
                    pref = str(
                        rules.get(
                            "vriddhi_preference",
                            decision.get("vriddhi_preference", ""),
                        )
                        or ""
                    )
                    prefer_first = bool(
                        rules.get(
                            "prefer_first_karmakala",
                            decision.get("prefer_first_karmakala", False),
                        )
                    )
                    prefer_higher_tithi = bool(
                        basis.get("prefer_higher_tithi_option", False)
                    )
                    required_tithi = int(
                        festival.get("resolution", {}).get("required_tithi", 0)
                    )
                    if score < 0:
                        continue
                    candidate = {
                        "idx": cand["idx"],
                        "score": score,
                        "reason": reason,
                        "reason_key": reason_key,
                        "date": date,
                        "vriddhi_preference": pref,
                        "prefer_first_karmakala": prefer_first,
                        "prefer_higher_tithi_option": prefer_higher_tithi,
                        "required_tithi": required_tithi,
                    }
                    if best is None or self._is_stronger_festival_decision(
                        candidate, best
                    ):
                        best = candidate
                if best is None:
                    continue
                for cand in cluster:
                    if cand["idx"] != best["idx"]:
                        remove.add(cand["idx"])
        return [entry for idx, entry in enumerate(flat) if idx not in remove]

    def _consolidate_yearly_single_observance_festivals(self, flat):
        targets = set(self.YEARLY_SINGLE_OBSERVANCE_FESTIVALS)
        grouped = {}
        for idx, entry in enumerate(flat):
            name = str(
                entry["festival"].get("resolution", {}).get("festival_name_key")
                or entry["festival"].get("name_key")
                or entry["festival"].get("resolution", {}).get("festival_name")
                or entry["festival"].get("name")
                or entry["festival"].get("festival_name")
                or ""
            )
            if name in targets:
                group_key = f"{name}|{str(entry['date'])[:4]}"
                grouped.setdefault(group_key, []).append({"idx": idx, "entry": entry})
        remove = set()
        for items in grouped.values():
            if len(items) <= 1:
                continue

            def php_key(item):
                """Mirror PHP consolidateYearlySingleObservanceFestivals ranking."""
                festival = item["entry"]["festival"]
                decision = festival.get("resolution", {}).get("decision", {}) or {}
                rules = festival.get("rules_applied") or {}
                raw_score = rules.get("winning_score")
                if raw_score is None:
                    raw_score = decision.get("winning_score", -1)
                try:
                    score = int(raw_score)
                except (TypeError, ValueError):
                    score = -1
                reason = str(
                    rules.get("winning_reason") or decision.get("winning_reason") or ""
                )
                reason_l = reason.lower().replace(" ", "_")
                if reason == "target_at_karmakala" or "at_karmakala" in reason_l:
                    rank = 2
                elif (
                    reason == "target_during_observance"
                    or "during_observance" in reason_l
                ):
                    rank = 1
                else:
                    rank = 0
                # max(): higher score, higher rank, then earlier date (-ordinal).
                return (
                    score,
                    rank,
                    -datetime.date.fromisoformat(item["entry"]["date"]).toordinal(),
                )

            best = max(items, key=php_key)
            for item in items:
                if item["idx"] != best["idx"]:
                    remove.add(item["idx"])
        return [entry for idx, entry in enumerate(flat) if idx not in remove]

    def _suppress_adjacent_masik_shivaratri(self, flat):
        maha_dates = {
            datetime.date.fromisoformat(entry["date"])
            for entry in flat
            if str(
                entry["festival"].get("name_key") or entry["festival"].get("name") or ""
            )
            == "Maha Shivaratri"
        }
        if not maha_dates:
            return flat
        filtered = []
        for entry in flat:
            name = str(
                entry["festival"].get("name_key") or entry["festival"].get("name") or ""
            )
            date = datetime.date.fromisoformat(entry["date"])
            if name == "Masik Shivaratri" and any(
                abs((date - maha).days) <= 1 for maha in maha_dates
            ):
                continue
            filtered.append(entry)
        return filtered

    def _is_stronger_festival_decision(self, candidate, best):
        """Mirror PHP isStrongerFestivalDecision (incl. Sankashti earlier-day prefer)."""

        def rank(reason):
            reason = str(reason)
            return (
                3
                if reason.startswith("masik_janmashtami_")
                and "_no_nishitha_" not in reason
                else 1
                if reason.startswith("masik_janmashtami_no_nishitha_")
                else 2
                if reason == "target_at_karmakala"
                else 1
                if reason == "target_during_observance"
                else 0
            )

        if candidate.get("prefer_higher_tithi_option") or best.get(
            "prefer_higher_tithi_option"
        ):
            candidate_tithi = int(candidate.get("required_tithi", 0))
            best_tithi = int(best.get("required_tithi", 0))
            if candidate_tithi > 0 and best_tithi > 0 and candidate_tithi != best_tithi:
                return candidate_tithi > best_tithi
            if candidate_tithi > 0 and best_tithi > 0 and candidate_tithi == best_tithi:
                return candidate["date"] > best["date"]

        candidate_reason_key = str(candidate.get("reason_key", candidate["reason"]))
        best_reason_key = str(best.get("reason_key", best["reason"]))

        # Bahukala-purva: prefer_first_karmakala keeps earlier civil day.
        if candidate.get("prefer_first_karmakala") or best.get(
            "prefer_first_karmakala"
        ):
            return candidate["date"] < best["date"]

        # Sankashti / Vinayaki: same Chaturthi often resolves on Tritiya-yuta day
        # and again on the sunrise-host day (equal score). Keep earlier observance.
        def is_purva_chaturthi_family(r: str) -> bool:
            return r.startswith("sankashti_") or r.startswith("vinayaki_")

        if is_purva_chaturthi_family(
            candidate_reason_key
        ) and is_purva_chaturthi_family(best_reason_key):
            return candidate["date"] < best["date"]

        if candidate_reason_key.startswith(
            "chandra_darshana_"
        ) and best_reason_key.startswith("chandra_darshana_"):
            return candidate["date"] < best["date"]

        if (
            candidate_reason_key == "same_day_linked_parent_festival"
            and best_reason_key == "same_day_linked_parent_festival"
        ):
            return candidate["date"] < best["date"]

        if candidate["score"] != best["score"]:
            return candidate["score"] > best["score"]
        if rank(candidate["reason"]) != rank(best["reason"]):
            return rank(candidate["reason"]) > rank(best["reason"])
        if (
            candidate["vriddhi_preference"]
            and candidate["vriddhi_preference"] == best["vriddhi_preference"]
        ):
            if candidate["vriddhi_preference"] == "first":
                return candidate["date"] < best["date"]
            if candidate["vriddhi_preference"] == "last":
                return candidate["date"] > best["date"]
        return (
            candidate["vriddhi_preference"] == "" and candidate["date"] > best["date"]
        )

    def _get_month_calendar_snapshot(
        self,
        date: datetime.date,
        lat: float,
        lon: float,
        tz: str,
        elev: float,
        cal_type: str,
    ) -> dict[str, Any]:
        """Add month-display fields to the lightweight festival snapshot."""
        snap = dict(
            self.get_festival_snapshot(date, lat, lon, tz, elev, cal_type=cal_type)
        )
        context = snap["Resolution_Context"]
        jd_sunrise = float(context["sunrise_jd"])
        jd_next_sunrise = float(context["next_sunrise_jd"])
        sun_lon = float(context["sun_longitude"])
        moon_lon = float(context["moon_longitude"])

        karana_name, karana_index = self.panchanga.get_karana(sun_lon, moon_lon)
        moonrise, moonset = self.sun_service.get_moonrise_moonset(
            {
                "year": date.year,
                "month": date.month,
                "day": date.day,
                "hour": 0,
                "minute": 0,
                "second": 0,
                "timezone": tz,
                "latitude": lat,
                "longitude": lon,
                "elevation": elev,
            }
        )

        snap.update(
            {
                "Tithi_Windows": [
                    self._fmt_win(interval, "tithi", tz)
                    for interval in self.interval_tracker.collect_tithi_intervals(
                        jd_sunrise, jd_next_sunrise
                    )
                ],
                "Nakshatra_Padas": [
                    self._fmt_win(interval, "pada", tz)
                    for interval in self.interval_tracker.collect_nakshatra_pada_intervals(
                        jd_sunrise, jd_next_sunrise
                    )
                ],
                "Yoga": self.panchanga.calculate_yoga(sun_lon, moon_lon),
                "Yoga_Windows": [
                    self._fmt_win(interval, "yoga", tz)
                    for interval in self.interval_tracker.collect_yoga_intervals(
                        jd_sunrise, jd_next_sunrise
                    )
                ],
                "Karana": {"name": karana_name, "index": karana_index},
                "Karana_Windows": [
                    self._fmt_win(interval, "karana", tz)
                    for interval in self.interval_tracker.collect_karana_intervals(
                        jd_sunrise, jd_next_sunrise
                    )
                ],
                "Sun_Sign": Rasi(int(sun_lon // 30.0)).get_name(),
                "Moon_Sign": Rasi(int(moon_lon // 30.0)).get_name(),
                "Moon_Phase": self._build_moon_phase(sun_lon, moon_lon),
                "Moonrise": format_time(moonrise) if moonrise else None,
                "Moonset": format_time(moonset) if moonset else None,
                "Moonrise_Date": moonrise.date().isoformat() if moonrise else None,
                "Moonset_Date": moonset.date().isoformat() if moonset else None,
                "Moonrise_ISO": format_date_time(moonrise) if moonrise else None,
                "Moonset_ISO": format_date_time(moonset) if moonset else None,
                "Moonset_Day_Relation": self._moonset_day_relation(date, moonset),
                "Moonrise_JD": self.sun_service._to_julian_day(
                    moonrise.replace(microsecond=0)
                )
                if moonrise
                else None,
                "Moonset_JD": self.sun_service._to_julian_day(
                    moonset.replace(microsecond=0)
                )
                if moonset
                else None,
            }
        )
        return snap

    def get_month_calendar(
        self,
        year: int,
        month: int,
        lat: float,
        lon: float,
        tz: str,
        elev=0.0,
        cal_type=None,
    ) -> dict[str, Any]:
        cal_type = cal_type or self.default_calendar_type()
        import calendar as py_cal

        _, days = py_cal.monthrange(year, month)
        fest_cal = self.get_festival_year_calendar(
            year, lat, lon, tz, elev, calendar_type=cal_type
        )
        cal = {}
        for d in range(1, days + 1):
            dt = datetime.date(year, month, d)
            snap = self._get_month_calendar_snapshot(
                dt, lat, lon, tz, elev, str(cal_type)
            )
            key = dt.isoformat()
            sankranti = None
            if snap.get("Resolution_Context", {}).get("sankranti_rashi") is not None:
                sankranti = f"{Rasi(int(snap['Resolution_Context']['sankranti_rashi'])).get_name()} Sankranti"
            cal[key] = {
                "date": key,
                "day": d,
                "tithi": snap["Tithi"],
                "tithi_display": self._build_month_calendar_tithi_display(snap),
                "tithi_windows": snap["Tithi_Windows"],
                "nakshatra": snap["Nakshatra"],
                "nakshatra_windows": snap["Nakshatra_Windows"],
                "nakshatra_padas": snap["Nakshatra_Padas"],
                "yoga": snap["Yoga"],
                "yoga_windows": snap["Yoga_Windows"],
                "karana": snap["Karana"],
                "karana_windows": snap["Karana_Windows"],
                "vara": snap["Vara"],
                "sun_sign": snap["Sun_Sign"],
                "moon_sign": snap["Moon_Sign"],
                "moon_phase": snap.get("Moon_Phase"),
                "sunrise": snap["Sunrise"],
                "sunset": snap["Sunset"],
                "moonrise": snap["Moonrise"],
                "moonset": snap["Moonset"],
                "moonrise_date": snap["Moonrise_Date"],
                "moonset_date": snap["Moonset_Date"],
                "moonrise_iso": snap["Moonrise_ISO"],
                "moonset_iso": snap["Moonset_ISO"],
                "moonset_day_relation": snap["Moonset_Day_Relation"],
                "moon_visibility": {
                    "starts_at": snap["Moonrise"],
                    "starts_on": snap["Moonrise_Date"],
                    "starts_iso": snap["Moonrise_ISO"],
                    "ends_at": snap["Moonset"],
                    "ends_on": snap["Moonset_Date"],
                    "ends_iso": snap["Moonset_ISO"],
                    "ends_day_relation": snap["Moonset_Day_Relation"],
                },
                "hindu_calendar": self._month_hindu_calendar_payload(
                    snap["Hindu_Calendar"]
                ),
                "festivals": fest_cal["by_date"].get(key, []),
                "daily_observances": self.festival_service.get_daily_observances(snap),
                "sankranti": sankranti,
            }
        return cal

    def get_calendar_period_windows_range(
        self,
        from_year: int,
        from_month: int,
        to_year: int,
        to_month: int,
        lat: float,
        lon: float,
        tz: str,
        fields: list[str] | None = None,
        elevation: float = 0.0,
        cal_type: str | None = None,
    ) -> dict[str, list[dict[str, Any]]]:
        del lat, lon, elevation, cal_type
        import calendar as py_cal

        start = pytz.timezone(tz).localize(
            datetime.datetime(from_year, from_month, 1, 0, 0, 0)
        )
        last_day = py_cal.monthrange(to_year, to_month)[1]
        end_day = pytz.timezone(tz).localize(
            datetime.datetime(to_year, to_month, last_day, 0, 0, 0)
        )
        if end_day < start:
            raise ValueError("Month range end must not precede start.")

        end_exclusive = end_day + datetime.timedelta(days=1)
        start_jd = self.sun_service._to_julian_day(start)
        end_jd = self.sun_service._to_julian_day(end_exclusive)
        requested = self._normalize_calendar_period_fields(fields or [])

        amanta_windows = None
        result: dict[str, list[dict[str, Any]]] = {}
        for field in requested:
            if field == "ayana":
                windows = self._build_solar_longitude_period_windows(
                    start_jd, end_jd, tz, [90.0, 270.0], self.panchanga.get_ayana
                )
            elif field == "ritu":
                windows = self._build_solar_longitude_period_windows(
                    start_jd,
                    end_jd,
                    tz,
                    [30.0, 90.0, 150.0, 210.0, 270.0, 330.0],
                    self.panchanga.get_ritu,
                )
            elif field == "sayana_ayana":
                windows = self._build_solar_longitude_period_windows(
                    start_jd,
                    end_jd,
                    tz,
                    [90.0, 270.0],
                    self.panchanga.get_ayana,
                    tropical=True,
                )
            elif field == "sayana_ritu":
                windows = self._build_solar_longitude_period_windows(
                    start_jd,
                    end_jd,
                    tz,
                    [30.0, 90.0, 150.0, 210.0, 270.0, 330.0],
                    self.panchanga.get_ritu,
                    tropical=True,
                )
            elif field == "amanta_month":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = amanta_windows
            elif field == "purnimanta_month":
                windows = self._build_lunar_month_period_windows(
                    start_jd, end_jd, tz, 180.0, "Month_Purnimanta"
                )
            elif field == "vikram_samvat":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_chaitradi_vikram_samvat_windows(
                    start_jd, end_jd, tz, amanta_windows
                )
            elif field in ("saka_samvat", "shalivahana_saka_samvat"):
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_saka_samvat_period_windows(
                    start_jd, end_jd, tz, amanta_windows
                )
            elif field == "kali_samvat":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_kali_samvat_period_windows(
                    start_jd, end_jd, tz, amanta_windows
                )
            elif field == "samvatsara":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_samvatsara_name_period_windows(
                    start_jd, end_jd, tz, amanta_windows, "south"
                )
            elif field == "samvatsara_south":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_samvatsara_name_period_windows(
                    start_jd, end_jd, tz, amanta_windows, "south"
                )
            elif field == "samvatsara_north":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_samvatsara_name_period_windows(
                    start_jd, end_jd, tz, amanta_windows, "north"
                )
            elif field == "samvatsara_brihaspati":
                windows = self._build_civil_calendar_value_windows(
                    start.date(),
                    end_day.date(),
                    lambda current: self.panchanga.get_samvatsara_brihaspati(current),
                    tz,
                )
            elif field == "samvatsara_gujarati":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                year_windows = self._build_gujarati_samvat_windows(
                    start_jd, end_jd, tz, amanta_windows
                )
                windows = []
                for window in year_windows:
                    year = int(window["value"])
                    named = dict(window)
                    named["value"] = self.panchanga.get_samvatsara_gujarati(year)
                    named["era_year"] = year
                    windows.append(named)
                windows = self._merge_adjacent_period_windows(windows)
            elif field == "gujarati_samvat":
                if amanta_windows is None:
                    amanta_windows = self._build_lunar_month_period_windows(
                        start_jd, end_jd, tz, 0.0, "Month_Amanta"
                    )
                windows = self._build_gujarati_samvat_windows(
                    start_jd, end_jd, tz, amanta_windows
                )
            else:
                raise ValueError(f"Unknown calendar period field: {field}")

            result[f"{field}_windows"] = self._public_calendar_period_windows(windows)

        return result

    def _month_hindu_calendar_payload(self, calendar: dict[str, Any]) -> dict[str, Any]:
        """Month-cell Hindu calendar fields (parity with panchang-core month cells).

        Includes Amānta-resolved era years and Saṃvatsara labels so clients do not
        fall back to the civil April Gregorian approximation.
        """
        keys = [
            "Month_Amanta",
            "Month_Amanta_En",
            "Month_Purnimanta",
            "Month_Purnimanta_En",
            "Is_Adhika",
            "Is_Kshaya",
            "Is_Nija",
            "Amanta_Index",
            "Purnimanta_Index",
            "Calendar_Type",
            "Ayana",
            "Ritu",
            "Sayana_Ayana",
            "Sayana_Ritu",
            # Era years — Amānta / Chaitradi (not civil April).
            "Vikram_Samvat",
            "Saka_Samvat",
            "Kali_Samvat",
            "Gujarati_Samvat",
            # Regional Saṃvatsara names + Brihaspati model metadata.
            "Samvatsara",
            "Samvatsara_South",
            "Samvatsara_South_Prefix",
            "Samvatsara_North",
            "Samvatsara_Brihaspati",
            "Samvatsara_Brihaspati_Model",
            "Samvatsara_Brihaspati_Model_Status",
            "Samvatsara_North_Display",
            "Samvatsara_Gujarati",
        ]
        return {key: calendar.get(key) for key in keys}

    def _normalize_calendar_period_fields(self, fields: list[str]) -> list[str]:
        if not fields:
            fields = [
                "ayana",
                "ritu",
                "sayana_ayana",
                "sayana_ritu",
                "vikram_samvat",
                "gujarati_samvat",
                "saka_samvat",
                "kali_samvat",
                "samvatsara",
                "samvatsara_south",
                "samvatsara_north",
                "samvatsara_brihaspati",
                "samvatsara_gujarati",
                "amanta_month",
                "purnimanta_month",
            ]
        normalized: list[str] = []
        seen = set()
        aliases = {
            "sayana_ayana_windows": "sayana_ayana",
            "tropical_ayana": "sayana_ayana",
            "tropical_ayana_windows": "sayana_ayana",
            "sayana_ritu_windows": "sayana_ritu",
            "tropical_ritu": "sayana_ritu",
            "tropical_ritu_windows": "sayana_ritu",
            "samvatsara_south_windows": "samvatsara_south",
            "south_samvatsara": "samvatsara_south",
            "samvatsara_brihaspati_windows": "samvatsara_brihaspati",
            "brihaspati_samvatsara": "samvatsara_brihaspati",
            "mean_jovian_samvatsara": "samvatsara_brihaspati",
            "samvatsara_gujarati_windows": "samvatsara_gujarati",
            "gujarati_samvatsara": "samvatsara_gujarati",
            "shalivahana_saka_samvat": "shalivahana_saka_samvat",
            "shalivahana_saka_samvat_windows": "shalivahana_saka_samvat",
            "saka_samvat_windows": "saka_samvat",
        }
        for field in fields:
            key = aliases.get(str(field).strip().lower(), str(field).strip().lower())
            if key not in {
                "ayana",
                "ritu",
                "sayana_ayana",
                "sayana_ritu",
                "vikram_samvat",
                "gujarati_samvat",
                "saka_samvat",
                "shalivahana_saka_samvat",
                "kali_samvat",
                "samvatsara",
                "samvatsara_south",
                "samvatsara_north",
                "samvatsara_brihaspati",
                "samvatsara_gujarati",
                "amanta_month",
                "purnimanta_month",
            }:
                raise ValueError(f"Unknown calendar period field: {field}")
            if key not in seen:
                seen.add(key)
                normalized.append(key)
        return normalized

    def _build_solar_longitude_period_windows(
        self,
        start_jd: float,
        end_jd: float,
        tz: str,
        boundaries: list[float],
        name_resolver: Callable[[float], str],
        tropical: bool = False,
    ) -> list[dict[str, Any]]:
        boundaries = sorted(boundaries)
        lon_fn = (
            self.transit_engine.get_tropical_sun_longitude
            if tropical
            else self.transit_engine.get_sun_longitude
        )
        sample_jd = start_jd + 1e-7
        sun_lon = lon_fn(sample_jd)
        cursor = self.transit_engine.find_angle_crossing(
            start_jd,
            self._previous_solar_boundary(sun_lon, boundaries),
            -1,
            lon_fn,
        )
        windows: list[dict[str, Any]] = []
        while cursor < end_jd - 1e-8:
            sun_lon = lon_fn(cursor + 1e-7)
            target = self._next_solar_boundary(sun_lon, boundaries)
            next_jd = self.transit_engine.find_angle_crossing(
                cursor + 1e-5,
                target,
                1,
                lon_fn,
            )
            if next_jd > start_jd + 1e-8:
                windows.append(
                    self._period_window(name_resolver(sun_lon), cursor, next_jd, tz)
                )
            cursor = next_jd
        return self._merge_adjacent_period_windows(windows)

    def _next_solar_boundary(self, sun_lon: float, boundaries: list[float]) -> float:
        for boundary in boundaries:
            if boundary > sun_lon + 1e-8:
                return boundary
        return boundaries[0]

    def _previous_solar_boundary(
        self, sun_lon: float, boundaries: list[float]
    ) -> float:
        for boundary in reversed(boundaries):
            if boundary < sun_lon - 1e-8:
                return boundary
        return boundaries[-1]

    def _build_lunar_month_period_windows(
        self,
        start_jd: float,
        end_jd: float,
        tz: str,
        boundary_angle: float,
        month_key: str,
    ) -> list[dict[str, Any]]:
        period_start = self.transit_engine.find_angle_crossing(
            start_jd,
            boundary_angle,
            -1,
            self.transit_engine.get_moon_sun_angle,
        )
        windows: list[dict[str, Any]] = []
        while period_start < end_jd - 1e-8:
            period_end = self.transit_engine.find_angle_crossing(
                period_start + 1.0,
                boundary_angle,
                1,
                self.transit_engine.get_moon_sun_angle,
            )
            if period_end <= start_jd:
                period_start = period_end
                continue
            sample_jd = (
                period_end - 1e-5
                if month_key == "Month_Purnimanta"
                else (period_start + period_end) / 2.0
            )
            month = self.get_true_hindu_month(sample_jd)
            windows.append(
                {
                    **self._period_window(
                        str(month[month_key]), period_start, period_end, tz
                    ),
                    "index": month["Amanta_Index"]
                    if month_key == "Month_Amanta"
                    else month["Purnimanta_Index"],
                }
            )
            period_start = period_end
        return windows

    def _build_civil_calendar_value_windows(
        self,
        start_date: datetime.date,
        end_day: datetime.date,
        value_resolver: Callable[[datetime.date], Any],
        tz: str,
    ) -> list[dict[str, Any]]:
        window_start = start_date
        active_value = value_resolver(window_start)
        while True:
            previous_date = window_start - datetime.timedelta(days=1)
            if value_resolver(previous_date) != active_value:
                break
            window_start = previous_date
        windows: list[dict[str, Any]] = []
        current = window_start
        while True:
            next_date = current + datetime.timedelta(days=1)
            next_value = value_resolver(next_date)
            if next_value == active_value:
                current = next_date
                continue
            windows.append(
                self._civil_window(
                    str(active_value), active_value, window_start, current, tz
                )
            )
            if current >= end_day:
                break
            window_start = next_date
            current = next_date
            active_value = next_value
        return windows

    def _build_gujarati_samvat_windows(
        self,
        start_jd: float,
        end_jd: float,
        tz: str,
        amanta_windows: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        windows = [
            self._gujarati_samvat_window_from_amanta_window(window, tz)
            for window in amanta_windows
        ]
        windows = self._merge_adjacent_period_windows(windows)
        if not windows:
            return []
        while True:
            first = windows[0]
            previous_window = self._build_adjacent_amanta_month_window(
                float(first["start_jd"]), -1, tz
            )
            previous_gujarati = self._gujarati_samvat_window_from_amanta_window(
                previous_window, tz
            )
            if previous_gujarati["value"] != first["value"]:
                break
            first["start_jd"] = previous_gujarati["start_jd"]
            first["start_iso"] = previous_gujarati["start_iso"]
        while True:
            last = windows[-1]
            next_window = self._build_adjacent_amanta_month_window(
                float(last["end_jd"]), 1, tz
            )
            next_gujarati = self._gujarati_samvat_window_from_amanta_window(
                next_window, tz
            )
            if next_gujarati["value"] != last["value"]:
                break
            last["end_jd"] = next_gujarati["end_jd"]
            last["end_iso"] = next_gujarati["end_iso"]
        return windows

    def _gujarati_samvat_window_from_amanta_window(
        self, window: dict[str, Any], tz: str
    ) -> dict[str, Any]:
        start = self._parse_display_datetime(str(window["start_iso"]), tz)
        vikram = self.panchanga.resolve_chaitradi_vikram_samvat(
            start, int(window["index"])
        )
        value = self.panchanga.get_gujarati_samvat(vikram, int(window["index"]))
        return {
            "name": str(value),
            "value": value,
            "year": value,
            "era_year": value,
            "start_jd": float(window["start_jd"]),
            "end_jd": float(window["end_jd"]),
            "start_iso": window["start_iso"],
            "end_iso": window["end_iso"],
        }

    def _resolve_chaitradi_vikram_from_amanta_window(
        self, window: dict[str, Any], tz: str
    ) -> int:
        start = self._parse_display_datetime(str(window["start_iso"]), tz)
        return self.panchanga.resolve_chaitradi_vikram_samvat(
            start, int(window.get("index", 0))
        )

    def _resolve_era_years_for_hindu_month(
        self, hindu_m: dict[str, Any], tz: str
    ) -> dict[str, int]:
        start_jd = hindu_m.get("Amanta_Start_JD")
        if start_jd is None:
            raise RuntimeError(
                "Hindu month context is missing Amanta_Start_JD; cannot resolve Chaitradi era years."
            )
        month_start_local = self.sun_service._jd_to_datetime(float(start_jd), tz)
        return self.panchanga.resolve_era_years_from_amanta_context(
            month_start_local, int(hindu_m.get("Amanta_Index", 0))
        )

    def _build_chaitradi_vikram_samvat_windows(
        self, start_jd: float, end_jd: float, tz: str, amanta_windows: list
    ) -> list[dict[str, Any]]:
        windows = []
        for window in amanta_windows:
            vikram = self._resolve_chaitradi_vikram_from_amanta_window(window, tz)
            name = self.panchanga.get_samvatsara_north(vikram)
            windows.append(
                {
                    "name": name,
                    "value": vikram,
                    "year": vikram,
                    "era_year": vikram,
                    "start_jd": float(window["start_jd"]),
                    "end_jd": float(window["end_jd"]),
                    "start_iso": window["start_iso"],
                    "end_iso": window["end_iso"],
                }
            )
        windows = self._merge_adjacent_period_windows(windows)
        return self._expand_era_windows_to_range(windows, tz, "vikram")

    def _build_saka_samvat_period_windows(
        self, start_jd: float, end_jd: float, tz: str, amanta_windows: list
    ) -> list[dict[str, Any]]:
        windows = []
        for window in amanta_windows:
            vikram = self._resolve_chaitradi_vikram_from_amanta_window(window, tz)
            saka = vikram - 135
            name = self.panchanga.get_samvatsara_south(vikram)
            windows.append(
                {
                    "name": name,
                    "value": saka,
                    "year": saka,
                    "era_year": saka,
                    "start_jd": float(window["start_jd"]),
                    "end_jd": float(window["end_jd"]),
                    "start_iso": window["start_iso"],
                    "end_iso": window["end_iso"],
                }
            )
        windows = self._merge_adjacent_period_windows(windows)
        return self._expand_era_windows_to_range(windows, tz, "saka")

    def _build_kali_samvat_period_windows(
        self, start_jd: float, end_jd: float, tz: str, amanta_windows: list
    ) -> list[dict[str, Any]]:
        windows = []
        for window in amanta_windows:
            vikram = self._resolve_chaitradi_vikram_from_amanta_window(window, tz)
            kali = self.panchanga.get_kali_samvat(vikram)
            windows.append(
                {
                    "name": str(kali),
                    "value": kali,
                    "year": kali,
                    "era_year": kali,
                    "start_jd": float(window["start_jd"]),
                    "end_jd": float(window["end_jd"]),
                    "start_iso": window["start_iso"],
                    "end_iso": window["end_iso"],
                }
            )
        windows = self._merge_adjacent_period_windows(windows)
        return self._expand_era_windows_to_range(windows, tz, "kali")

    def _build_samvatsara_name_period_windows(
        self,
        start_jd: float,
        end_jd: float,
        tz: str,
        amanta_windows: list,
        which: str,
    ) -> list[dict[str, Any]]:
        windows = []
        for window in amanta_windows:
            vikram = self._resolve_chaitradi_vikram_from_amanta_window(window, tz)
            if which == "north":
                name = self.panchanga.get_samvatsara_north(vikram)
            else:
                name = self.panchanga.get_samvatsara_south(vikram)
            windows.append(
                {
                    "name": name,
                    "value": name,
                    "year": vikram - 135 if which != "north" else vikram,
                    "era_year": vikram - 135 if which != "north" else vikram,
                    "start_jd": float(window["start_jd"]),
                    "end_jd": float(window["end_jd"]),
                    "start_iso": window["start_iso"],
                    "end_iso": window["end_iso"],
                }
            )
        windows = self._merge_adjacent_period_windows(windows)
        return self._expand_era_windows_to_range(windows, tz, which)

    def _expand_era_windows_to_range(
        self, windows: list[dict[str, Any]], tz: str, kind: str
    ) -> list[dict[str, Any]]:
        """Expand first/last windows by adjacent Amānta months while value is unchanged."""
        if not windows:
            return []
        while True:
            first = windows[0]
            previous_window = self._build_adjacent_amanta_month_window(
                float(first["start_jd"]), -1, tz
            )
            if kind == "vikram":
                prev_val = self._resolve_chaitradi_vikram_from_amanta_window(
                    previous_window, tz
                )
            elif kind == "saka":
                prev_val = (
                    self._resolve_chaitradi_vikram_from_amanta_window(
                        previous_window, tz
                    )
                    - 135
                )
            elif kind == "kali":
                prev_val = self.panchanga.get_kali_samvat(
                    self._resolve_chaitradi_vikram_from_amanta_window(
                        previous_window, tz
                    )
                )
            elif kind == "north":
                prev_val = self.panchanga.get_samvatsara_north(
                    self._resolve_chaitradi_vikram_from_amanta_window(
                        previous_window, tz
                    )
                )
            else:
                prev_val = self.panchanga.get_samvatsara_south(
                    self._resolve_chaitradi_vikram_from_amanta_window(
                        previous_window, tz
                    )
                )
            if prev_val != first["value"]:
                break
            first["start_jd"] = previous_window["start_jd"]
            first["start_iso"] = previous_window["start_iso"]
        while True:
            last = windows[-1]
            next_window = self._build_adjacent_amanta_month_window(
                float(last["end_jd"]), 1, tz
            )
            if kind == "vikram":
                next_val = self._resolve_chaitradi_vikram_from_amanta_window(
                    next_window, tz
                )
            elif kind == "saka":
                next_val = (
                    self._resolve_chaitradi_vikram_from_amanta_window(next_window, tz)
                    - 135
                )
            elif kind == "kali":
                next_val = self.panchanga.get_kali_samvat(
                    self._resolve_chaitradi_vikram_from_amanta_window(next_window, tz)
                )
            elif kind == "north":
                next_val = self.panchanga.get_samvatsara_north(
                    self._resolve_chaitradi_vikram_from_amanta_window(next_window, tz)
                )
            else:
                next_val = self.panchanga.get_samvatsara_south(
                    self._resolve_chaitradi_vikram_from_amanta_window(next_window, tz)
                )
            if next_val != last["value"]:
                break
            last["end_jd"] = next_window["end_jd"]
            last["end_iso"] = next_window["end_iso"]
        return windows

    def _build_adjacent_amanta_month_window(
        self, boundary_jd: float, direction: int, tz: str
    ) -> dict[str, Any]:
        if direction not in (-1, 1):
            raise ValueError("Adjacent amanta month direction must be -1 or 1.")
        if direction == -1:
            start_jd = self.transit_engine.find_angle_crossing(
                boundary_jd - 1.0,
                0.0,
                -1,
                self.transit_engine.get_moon_sun_angle,
            )
            sample_jd = (start_jd + boundary_jd) / 2.0
            month = self.get_true_hindu_month(sample_jd)
            return {
                **self._period_window(
                    str(month["Month_Amanta"]), start_jd, boundary_jd, tz
                ),
                "index": month["Amanta_Index"],
            }
        end_jd = self.transit_engine.find_angle_crossing(
            boundary_jd + 1.0,
            0.0,
            1,
            self.transit_engine.get_moon_sun_angle,
        )
        sample_jd = (boundary_jd + end_jd) / 2.0
        month = self.get_true_hindu_month(sample_jd)
        return {
            **self._period_window(str(month["Month_Amanta"]), boundary_jd, end_jd, tz),
            "index": month["Amanta_Index"],
        }

    def _period_window(
        self, name: str, start_jd: float, end_jd: float, tz: str
    ) -> dict[str, Any]:
        return {
            "name": name,
            "value": name,
            "start_jd": start_jd,
            "end_jd": end_jd,
            "start_iso": format_date_time(
                self.sun_service._jd_to_datetime(start_jd, tz)
            ),
            "end_iso": format_date_time(self.sun_service._jd_to_datetime(end_jd, tz)),
        }

    def _civil_window(
        self,
        name: str,
        value: Any,
        start: datetime.date,
        end: datetime.date,
        tz: str,
    ) -> dict[str, Any]:
        tzinfo = pytz.timezone(tz)
        return {
            "name": name,
            "value": value,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "start_iso": format_date_time(
                tzinfo.localize(datetime.datetime.combine(start, datetime.time.min))
            ),
            "end_iso": format_date_time(
                tzinfo.localize(
                    datetime.datetime.combine(
                        end, datetime.time.max.replace(microsecond=0)
                    )
                )
            ),
        }

    def _public_calendar_period_windows(
        self, windows: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """Public period-window shape (panchang-core 11.0.0 parity)."""
        public: list[dict[str, Any]] = []
        for window in windows:
            item: dict[str, Any] = {
                "name": str(window["name"]),
                "start_iso": str(window["start_iso"]),
                "end_iso": str(window["end_iso"]),
            }
            if "year" in window and window["year"] is not None:
                item["year"] = int(window["year"])
            if "era_year" in window and window["era_year"] is not None:
                item["era_year"] = int(window["era_year"])
            if "index" in window:
                item["index"] = int(window["index"])
            for meta_key in (
                "brihaspati_model",
                "brihaspati_model_status",
                "brihaspati_model_family",
                "brihaspati_model_variant",
                "brihaspati_timing_basis",
                "assignment_rule",
            ):
                if meta_key in window and window[meta_key] is not None:
                    item[meta_key] = window[meta_key]
            public.append(item)
        return public

    def _merge_adjacent_period_windows(
        self, windows: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        merged: list[dict[str, Any]] = []
        for window in windows:
            if merged and merged[-1].get("value") == window.get("value"):
                merged[-1]["end_jd"] = window.get("end_jd", merged[-1].get("end_jd"))
                merged[-1]["end_iso"] = window["end_iso"]
                continue
            merged.append(dict(window))
        return merged

    def get_true_hindu_month(self, jd: float) -> dict[str, Any]:
        s_am = self.transit_engine.find_angle_crossing(
            jd, 0.0, -1, self.transit_engine.get_moon_sun_angle
        )
        e_am = self.transit_engine.find_angle_crossing(
            s_am + 1.0, 0.0, 1, self.transit_engine.get_moon_sun_angle
        )
        s_sig, e_sig = (
            int(self.transit_engine.get_sun_longitude(s_am) // 30.0) % 12,
            int(self.transit_engine.get_sun_longitude(e_am) // 30.0) % 12,
        )
        cross = (e_sig - s_sig + 12) % 12
        is_a, is_k = cross == 0, cross >= 2
        am_idx = e_sig
        if is_a:
            am_idx = (s_sig + 1) % 12
        elif is_k:
            am_idx = (s_sig + 1) % 12
        am_name = self.CORE_EN_MONTH_NAMES[am_idx]
        name = am_name + (" (Adhika)" if is_a else "")
        paksha = (
            "Shukla"
            if self.transit_engine.get_moon_sun_angle(jd) < 180.0
            else "Krishna"
        )
        p_idx = am_idx if paksha == "Shukla" else (am_idx + 1) % 12
        p_name = self.CORE_EN_MONTH_NAMES[p_idx] + (
            " (Adhika)" if is_a and paksha == "Shukla" else ""
        )
        am_en = self.CORE_EN_MONTH_NAMES[am_idx] + (" (Adhika)" if is_a else "")
        p_en = self.CORE_EN_MONTH_NAMES[p_idx] + (
            " (Adhika)" if is_a and paksha == "Shukla" else ""
        )
        return {
            "Month_Amanta": name,
            "Month_Amanta_En": am_en,
            "Month_Purnimanta": p_name,
            "Month_Purnimanta_En": p_en,
            "Amanta_Index": am_idx,
            "Purnimanta_Index": p_idx,
            "Is_Adhika": is_a,
            "Is_Kshaya": is_k,
            "Amanta_Start_JD": s_am,
            "Amanta_End_JD": e_am,
        }

    def _build_moon_phase(
        self, sun_longitude: float, moon_longitude: float
    ) -> dict[str, Any]:
        synodic_month_days = 29.530588861
        phase_angle = ((moon_longitude - sun_longitude) + 360.0) % 360.0
        illumination_fraction = (1.0 - math.cos(math.radians(phase_angle))) / 2.0
        illumination_percent = illumination_fraction * 100.0
        synodic_age_days = (phase_angle / 360.0) * synodic_month_days

        phase_key = "new_moon"
        visibility_key = "invisible_except_eclipse"
        illumination_band = "0%"
        if 22.5 <= phase_angle < 67.5:
            phase_key = "waxing_crescent"
            visibility_key = "late_morning_to_post_dusk"
            illumination_band = "1%-49%"
        elif 67.5 <= phase_angle < 112.5:
            phase_key = "first_quarter"
            visibility_key = "afternoon_and_early_night"
            illumination_band = "50%"
        elif 112.5 <= phase_angle < 157.5:
            phase_key = "waxing_gibbous"
            visibility_key = "late_afternoon_and_most_of_night"
            illumination_band = "51%-99%"
        elif 157.5 <= phase_angle < 202.5:
            phase_key = "full_moon"
            visibility_key = "sunset_to_sunrise"
            illumination_band = "100%"
        elif 202.5 <= phase_angle < 247.5:
            phase_key = "waning_gibbous"
            visibility_key = "most_of_night_and_early_morning"
            illumination_band = "99%-51%"
        elif 247.5 <= phase_angle < 292.5:
            phase_key = "last_quarter"
            visibility_key = "late_night_and_morning"
            illumination_band = "50%"
        elif 292.5 <= phase_angle < 337.5:
            phase_key = "waning_crescent"
            visibility_key = "pre_dawn_to_early_afternoon"
            illumination_band = "49%-1%"

        phase_names = {
            "new_moon": "New Moon",
            "waxing_crescent": "Waxing Crescent",
            "first_quarter": "First Quarter",
            "waxing_gibbous": "Waxing Gibbous",
            "full_moon": "Full Moon",
            "waning_gibbous": "Waning Gibbous",
            "last_quarter": "Last Quarter",
            "waning_crescent": "Waning Crescent",
        }
        visibility_names = {
            "invisible_except_eclipse": "Invisible (too close to Sun), except during a solar eclipse",
            "late_morning_to_post_dusk": "Late morning to post-dusk",
            "afternoon_and_early_night": "Afternoon and early night",
            "late_afternoon_and_most_of_night": "Late afternoon and most of night",
            "sunset_to_sunrise": "Sunset to sunrise",
            "most_of_night_and_early_morning": "Most of night and early morning",
            "late_night_and_morning": "Late night and morning",
            "pre_dawn_to_early_afternoon": "Pre-dawn to early afternoon",
        }

        return {
            "key": phase_key,
            "name": phase_names[phase_key],
            "visibility_key": visibility_key,
            "visibility": visibility_names[visibility_key],
            "illumination_band": illumination_band,
            "illumination_fraction": illumination_fraction,
            "illumination_percent": illumination_percent,
            "phase_angle_degrees": phase_angle,
            "synodic_age_days": synodic_age_days,
        }

    def _build_month_calendar_tithi_display(
        self, snapshot: dict[str, Any]
    ) -> dict[str, Any]:
        sunrise_jd = float(
            snapshot.get("Resolution_Context", {}).get("sunrise_jd", 0.0)
        )
        next_sunrise_jd = float(
            snapshot.get("Resolution_Context", {}).get("next_sunrise_jd", 0.0)
        )
        current = snapshot.get("Tithi", {})
        current_index = int(current.get("index", 0) or 0)
        indexes = [current_index] if current_index else []
        phase_indexes = (
            [current_index - 15 if current_index > 15 else current_index]
            if current_index
            else []
        )
        names = [str(current.get("name", ""))] if current_index else []
        kshaya_tithi = None

        for window in snapshot.get("Tithi_Windows", []) or []:
            window_index = int(window.get("index") or 0)
            if not window_index or window_index in indexes:
                continue
            start_jd = float(window.get("start_jd") or 0.0)
            end_jd = float(window.get("end_jd") or 0.0)
            if start_jd <= sunrise_jd:
                continue
            if end_jd < next_sunrise_jd:
                paksha = "Krishna" if window_index > 15 else "Shukla"
                phase_index = int(
                    window.get("phase_index") or (((window_index - 1) % 15) + 1)
                )
                indexes.append(window_index)
                phase_indexes.append(phase_index)
                names.append(str(window.get("name", "")))
                kshaya_tithi = {
                    "index": window_index,
                    "phase_index": phase_index,
                    "name": str(window.get("name", "")),
                    "paksha": paksha,
                    "paksha_name": "Dark Half (waning)"
                    if paksha == "Krishna"
                    else "Bright Half (waxing)",
                    "start_jd": start_jd,
                    "end_jd": end_jd,
                    "start_iso": window.get("start_iso"),
                    "end_iso": window.get("end_iso"),
                }

        return {
            "display": "/".join(str(index) for index in indexes),
            "indexes": indexes,
            "phase_indexes": phase_indexes,
            "names": names,
            "has_multiple_tithis": len(indexes) > 1,
            "has_kshaya_tithi": kshaya_tithi is not None,
            "kshaya_tithi": kshaya_tithi,
        }

    def get_daily_muhurta_evaluation(
        self, date, lat, lon, tz, current_at, elevation=0.0
    ) -> dict[str, Any]:
        snap = self.get_day_details(date, lat, lon, tz, elevation, current_at)
        tzinfo = pytz.timezone(tz)
        at = (
            current_at.astimezone(tzinfo)
            if current_at.tzinfo
            else tzinfo.localize(current_at)
        )
        sr_dt = self._parse_display_datetime(
            str(snap.get("sunrise_dt") or snap["Panchanga"]["Sunrise"]["iso"]), tz
        )
        ss_dt = (
            self._resolve_time_string_to_datetime(
                str(snap.get("Sunset") or ""), sr_dt, tz
            )
            or sr_dt
        )
        next_sunrise_iso = str(
            snap.get("Resolution_Context", {}).get("next_sunrise_iso")
            or snap.get("next_sunrise_iso")
            or ""
        )
        nsr_dt = (
            self._parse_display_datetime(next_sunrise_iso, tz)
            if next_sunrise_iso
            else sr_dt + datetime.timedelta(days=1)
        )
        midnight = sr_dt.replace(hour=0, minute=0, second=0, microsecond=0)
        sunrise = self._decimal_hours_from_base(sr_dt, midnight)
        sunset = self._decimal_hours_from_base(ss_dt, midnight)
        next_sunrise = self._decimal_hours_from_base(nsr_dt, midnight)
        curr_h = self._decimal_hours_from_base(at, midnight)

        current_birth = self._build_birth(at, lat, lon, tz, elevation)
        sun_moon = self.astronomy.get_planets(current_birth)
        moon_lon = float(sun_moon.get("Moon", 0.0))
        moon_sign_idx = int(math.floor(moon_lon / 30.0)) % 12
        nakshatra_idx_current = int(math.floor(moon_lon / (360.0 / 27.0))) % 27
        current_tithi = self.panchanga.calculate_tithi(
            float(sun_moon.get("Sun", 0.0)), moon_lon
        )
        current_asc = self.astronomy.get_ascendant(current_birth)

        tithi_number = max(1, int(current_tithi.get("index") or snap["Tithi"]["index"]))
        vara_number = (
            int(
                self.panchanga.calculate_vara(current_birth, self.sun_service).get(
                    "index", snap["Vara"]["index"]
                )
            )
            % 7
        )
        nakshatra_number = max(1, nakshatra_idx_current + 1)
        lagna_number = (int(math.floor(normalize(current_asc) / 30.0)) % 12) + 1
        is_krishna = (
            str(current_tithi.get("paksha") or snap["Tithi"]["paksha"]).lower()
            == "krishna"
        )
        results = {
            "panchaka_dosha": ElectionalEvaluator.calculate_panchaka_dosha(
                tithi_number, vara_number, nakshatra_number, lagna_number
            ),
            "dagdha_tithi": ElectionalEvaluator.calculate_dagdha_tithi(
                tithi_number, moon_sign_idx
            ),
            "dagdha_yoga": ElectionalEvaluator.calculate_dagdha_yoga(
                vara_number, tithi_number
            ),
            "bhadra": self._evaluate_current_bhadra(at, snap.get("Bhadra") or []),
            "rikta_tithi": ElectionalEvaluator.calculate_rikta_tithi(
                tithi_number, is_krishna
            ),
            "varjyam": self._evaluate_current_varjyam(
                at, snap.get("Varjyam") or {}, tz
            ),
            "amrita_kaal": self._evaluate_current_named_window(
                at,
                snap.get("Amrita_Kaal") or {},
                "amrita_kaal_start",
                "amrita_kaal_end",
                "Amrita Kaal",
                "Classical Panchanga Calculation Texts",
            ),
            "abhijit_cancellation": ElectionalEvaluator.calculate_abhijit_cancellation(
                sunrise, sunset, vara_number, curr_h
            ),
        }
        return {
            "title": "Complete Muhurta Evaluation - Centralized package output",
            "input_now": format_date_time(at),
            "date": date.isoformat() if hasattr(date, "isoformat") else str(date),
            "input_parameters": {
                "tithi_number": tithi_number,
                "tithi_name": Tithi(tithi_number).get_name(),
                "tithi_number_base": 1,
                "vara_number": vara_number,
                "vara_name": Vara(vara_number).get_name(),
                "vara_index_base": 0,
                "vara_sequence_number": vara_number + 1,
                "vara_sequence_number_base": 1,
                "nakshatra_number": nakshatra_number,
                "nakshatra_name": Nakshatra((nakshatra_number - 1) % 27).get_name(),
                "nakshatra_number_base": 1,
                "lagna_number": lagna_number,
                "lagna_name": Rasi((lagna_number - 1) % 12).get_name(),
                "lagna_number_base": 1,
                "moon_sign_idx": moon_sign_idx,
                "moon_sign_name": Rasi(moon_sign_idx).get_name(),
                "moon_sign_index_base": 0,
                "moon_sign_number": moon_sign_idx + 1,
                "moon_sign_number_base": 1,
                "is_krishna_paksha": is_krishna,
                "sunrise": snap["Sunrise"],
                "sunrise_iso": format_date_time(sr_dt),
                "sunrise_decimal_hours": sunrise,
                "sunset": snap["Sunset"],
                "sunset_iso": format_date_time(ss_dt),
                "sunset_decimal_hours": sunset,
                "next_sunrise": format_time(nsr_dt),
                "next_sunrise_iso": format_date_time(nsr_dt),
                "next_sunrise_decimal_hours": next_sunrise,
                "current_time": format_time(at),
                "current_time_iso": format_date_time(at),
                "current_time_decimal_hours": curr_h,
            },
            "evaluation_results": results,
            "rejection_report": ElectionalEvaluator.generate_rejection_report(results),
        }

    def _decimal_hours_from_base(
        self, dt: datetime.datetime, base: datetime.datetime
    ) -> float:
        return (int(dt.timestamp()) - int(base.timestamp())) / 3600.0

    def _parse_display_datetime(self, value: str, tz: str) -> datetime.datetime:
        value = str(value or "").strip()
        tzinfo = pytz.timezone(tz)
        if not value:
            from astrology.runtime_clock import run_now_utc

            return run_now_utc().astimezone(tzinfo)
        try:
            dt = datetime.datetime.strptime(value, "%d/%m/%Y %I:%M:%S %p")
            return tzinfo.localize(dt)
        except ValueError:
            pass
        try:
            dt = datetime.datetime.fromisoformat(value)
            return dt.astimezone(tzinfo) if dt.tzinfo else tzinfo.localize(dt)
        except ValueError:
            dt = datetime.datetime.strptime(value, "%d/%m/%Y %H:%M:%S")
            return tzinfo.localize(dt)

    def _resolve_time_string_to_datetime(
        self,
        time_string: str,
        sunrise: datetime.datetime,
        tz: str,
        base_time: datetime.datetime | None = None,
    ) -> datetime.datetime | None:
        value = str(time_string or "").strip()
        if not value:
            return None
        try:
            parsed_time = datetime.datetime.strptime(value, "%I:%M:%S %p").time()
        except ValueError:
            try:
                parsed_time = datetime.datetime.strptime(value, "%H:%M:%S").time()
            except ValueError:
                return self._parse_display_datetime(value, tz)
        base = base_time or sunrise
        dt = base.replace(
            hour=parsed_time.hour,
            minute=parsed_time.minute,
            second=parsed_time.second,
            microsecond=0,
        )
        if dt < sunrise - datetime.timedelta(minutes=1):
            dt += datetime.timedelta(days=1)
        return dt

    def _evaluate_current_bhadra(
        self, at: datetime.datetime, bhadra_periods: list[dict[str, Any]]
    ) -> dict[str, Any]:
        active = None
        active_part = None
        for period in bhadra_periods:
            if not isinstance(period, dict):
                continue
            p_start = self._parse_optional_dt(
                period.get("start_time_iso"), at.tzinfo.zone
            )
            p_end = self._parse_optional_dt(period.get("end_time_iso"), at.tzinfo.zone)
            if not p_start or not p_end or at < p_start or at >= p_end:
                continue
            active = period
            for part_key in ["mukha", "madhya", "puchha"]:
                part = (period.get("parts") or {}).get(part_key) or {}
                part_start = self._parse_optional_dt(
                    part.get("start_time_iso"), at.tzinfo.zone
                )
                part_end = self._parse_optional_dt(
                    part.get("end_time_iso"), at.tzinfo.zone
                )
                if part_start and part_end and at >= part_start and at < part_end:
                    active_part = part_key
                    break
            break
        has_dosha = active_part in ["mukha", "madhya"]
        severity = (
            "critical"
            if active_part == "mukha"
            else ("high" if active_part == "madhya" else "none")
        )
        return {
            "source": "Muhurta Martanda / Bhadra (Vishti Karana) window from Panchang day calculation",
            "is_active": active is not None,
            "active_part": active_part,
            "active_period": active,
            "has_dosha": has_dosha,
            "severity": severity,
            "is_auspicious": not has_dosha,
            "description": (
                "Bhadra (Vishti Karana) is not active at the evaluation time."
                if active is None
                else (
                    "Bhadra is active in a blocked portion now."
                    if has_dosha
                    else "Only Bhadra Puchha is active now; this portion is relatively safe."
                )
            ),
        }

    def _evaluate_current_varjyam(
        self, at: datetime.datetime, varjyam: dict[str, Any], tz: str
    ) -> dict[str, Any]:
        windows = varjyam.get("windows") if isinstance(varjyam, dict) else []
        if not windows and varjyam:
            windows = [varjyam]
        windows = windows or []
        active_window = None
        for window in windows:
            if not isinstance(window, dict):
                continue
            if "window_start_jd" in window and "window_end_jd" in window:
                start = self.sun_service._jd_to_datetime(
                    float(window["window_start_jd"]), tz
                )
                end = self.sun_service._jd_to_datetime(
                    float(window["window_end_jd"]), tz
                )
                window.setdefault("window_start_iso", format_date_time(start))
                window.setdefault("window_end_iso", format_date_time(end))
            else:
                start = self._resolve_named_window_boundary(window, "varjyam_start", tz)
                end = self._resolve_named_window_boundary(window, "varjyam_end", tz)
            if start and end and at >= start and at < end:
                active_window = window
                break
        is_active = active_window is not None
        return {
            "source": "Varjyam (Tyajyam) window from Panchang day calculation",
            "is_active": is_active,
            "is_available": bool(windows),
            "period_is_auspicious": False,
            "is_current_time_safe": not is_active,
            "is_currently_blocking": is_active,
            "has_dosha": is_active,
            "active_window": active_window,
            "window_count": len(windows),
            "severity": "high" if is_active else "none",
            "is_auspicious": False,
            "description": "Varjyam is active and should be avoided."
            if is_active
            else "Varjyam is not active at the evaluation time.",
        }

    def _evaluate_current_named_window(
        self,
        at: datetime.datetime,
        window: dict[str, Any],
        start_key: str,
        end_key: str,
        label: str,
        source: str,
    ) -> dict[str, Any]:
        start = self._resolve_named_window_boundary(window, start_key, at.tzinfo.zone)
        end = self._resolve_named_window_boundary(window, end_key, at.tzinfo.zone)
        if not start or not end:
            return {
                "source": source,
                "label": label,
                "is_active": False,
                "is_available": False,
                "period_is_auspicious": True,
                "is_currently_auspicious": False,
                "is_auspicious": False,
                "description": f"{label} Window is not available.",
            }
        is_active = at >= start and at < end
        return {
            "source": source,
            "label": label,
            "is_active": is_active,
            "is_available": True,
            "period_is_auspicious": True,
            "is_currently_auspicious": is_active,
            "is_auspicious": True,
            "window": {
                "start_iso": format_date_time(start),
                "end_iso": format_date_time(end),
            },
            "description": f"{label} Window is active."
            if is_active
            else f"{label} Window is not active at the evaluation time.",
        }

    def _resolve_named_window_boundary(
        self, window: dict[str, Any], key: str, tz: str
    ) -> datetime.datetime | None:
        iso_key = key + "_iso"
        if isinstance(window.get(iso_key), str) and window.get(iso_key):
            return self._parse_display_datetime(window[iso_key], tz)
        if isinstance(window.get(key), str) and window.get(key):
            return self._parse_display_datetime(window[key], tz)
        jd_key = "window_start_jd" if key.endswith("start") else "window_end_jd"
        if jd_key in window:
            return self.sun_service._jd_to_datetime(float(window[jd_key]), tz)
        return None

    def _calculate_pradosha_kaal(
        self,
        sunset: datetime.datetime,
        jd_sunset: float,
        next_sunrise: datetime.datetime,
        jd_next_sunrise: float,
        tz: str,
    ) -> dict[str, Any]:
        night_duration_jd = jd_next_sunrise - jd_sunset
        night_muhurta_jd = night_duration_jd / 15.0
        pradosha_end_jd = jd_sunset + (3.0 * night_muhurta_jd)
        trayodashi_overlaps: list[dict[str, Any]] = []
        cursor = jd_sunset + 1e-7

        for _ in range(6):
            if cursor >= pradosha_end_jd:
                break
            interval = self._get_tithi_interval_at_jd(cursor)
            tithi_index = int(interval["index"])
            tithi_phase = tithi_index - 15 if tithi_index > 15 else tithi_index
            overlap_start_jd = max(float(interval["start_jd"]), jd_sunset)
            overlap_end_jd = min(float(interval["end_jd"]), pradosha_end_jd)
            if tithi_phase == 13 and overlap_end_jd > overlap_start_jd:
                trayodashi_overlaps.append(
                    {
                        "start_jd": overlap_start_jd,
                        "end_jd": overlap_end_jd,
                        "start": format_date_time(
                            self.sun_service._jd_to_datetime(overlap_start_jd, tz)
                        ),
                        "end": format_date_time(
                            self.sun_service._jd_to_datetime(overlap_end_jd, tz)
                        ),
                        "duration_minutes": (overlap_end_jd - overlap_start_jd)
                        * 1440.0,
                    }
                )
            next_cursor = max(float(interval["end_jd"]) + 1e-6, cursor + 1e-5)
            if next_cursor <= cursor:
                break
            cursor = next_cursor

        trayodashi_duration = sum(
            row["duration_minutes"] for row in trayodashi_overlaps
        )
        has_trayodashi_overlap = bool(trayodashi_overlaps)
        base_pradosha_duration = (pradosha_end_jd - jd_sunset) * 1440.0
        effective_start_jd = min(
            (row["start_jd"] for row in trayodashi_overlaps), default=jd_sunset
        )
        effective_end_jd = max(
            (row["end_jd"] for row in trayodashi_overlaps), default=pradosha_end_jd
        )
        effective_duration = (effective_end_jd - effective_start_jd) * 1440.0

        base_end = self.sun_service._jd_to_datetime(pradosha_end_jd, tz)
        effective_start = self.sun_service._jd_to_datetime(effective_start_jd, tz)
        effective_end = self.sun_service._jd_to_datetime(effective_end_jd, tz)
        sunset_display_iso = format_date_time(sunset)

        return {
            "pradosha_start": format_time(effective_start),
            "pradosha_end": format_time(effective_end),
            "pradosha_start_iso": format_date_time(effective_start),
            "pradosha_end_iso": format_date_time(effective_end),
            "sunset": format_time(sunset),
            "sunset_iso": sunset_display_iso,
            "duration_minutes": effective_duration,
            "base_pradosha_start": format_time(sunset),
            "base_pradosha_end": format_time(base_end),
            "base_pradosha_start_iso": format_date_time(sunset),
            "base_pradosha_end_iso": format_date_time(base_end),
            "base_duration_minutes": base_pradosha_duration,
            "duration_muhurtas": 3.0,
            "night_muhurta_minutes": night_muhurta_jd * 1440.0,
            "night_duration_minutes": night_duration_jd * 1440.0,
            "calculation_basis": "dynamic_ratrimana_3_muhurta_from_local_sunset",
            "is_trayodashi": has_trayodashi_overlap,
            "is_auspicious": has_trayodashi_overlap,
            "trayodashi_overlap_minutes": trayodashi_duration,
            "trayodashi_overlaps": trayodashi_overlaps,
            "significance": "Trayodashi overlaps Pradosha Kaal; this is Pradosh-observance eligible."
            if has_trayodashi_overlap
            else "No Trayodashi overlap in Pradosha Kaal for this day.",
        }

    def _get_tithi_interval_at_jd(self, jd: float) -> dict[str, Any]:
        angle = normalize(self.transit_engine.get_moon_sun_angle(jd))
        tithi_index = Tithi.from_angle(angle).value
        start_jd = self.transit_engine.find_angle_crossing(
            jd, (tithi_index - 1) * 12.0, -1, self.transit_engine.get_moon_sun_angle
        )
        end_jd = self.transit_engine.find_angle_crossing(
            jd, tithi_index * 12.0, 1, self.transit_engine.get_moon_sun_angle
        )
        return {"index": tithi_index, "start_jd": start_jd, "end_jd": end_jd}

    def _parse_optional_dt(self, value: Any, tz: str) -> datetime.datetime | None:
        if not value:
            return None
        return self._parse_display_datetime(str(value), tz)

    def _units(self):
        return {
            "Ayanamsa_Degree": "degree",
            "Ayanamsa_JD": "julian_day",
            "sun_sunrise_lon": "degree",
            "moon_sunrise_lon": "degree",
            "Hora.hora_duration_seconds": "second",
            "Hora.hora_duration_minutes": "minute",
            "Chogadiya.division_duration_minutes": "minute",
            "Rahu_Kaal_Gulika_Yamaganda.Rahu_Kaal.duration_min": "minute",
            "Rahu_Kaal_Gulika_Yamaganda.Gulika.duration_min": "minute",
            "Rahu_Kaal_Gulika_Yamaganda.Yamaganda.duration_min": "minute",
            "Abhijit_Muhurta.muhurta_duration_minutes": "minute",
            "Day_Types.civil_day_length_seconds": "second",
            "Day_Types.mean_solar_day_seconds": "second",
            "Day_Types.apparent_solar_day_seconds": "second",
            "Dharma_Sindhu.Punya_Kaal.duration_minutes": "minute",
            "Dharma_Sindhu.Punya_Kaal.duration_ghatikas": "ghatika",
            "Dharma_Sindhu.Punya_Kaal.sankranti_jd": "julian_day",
            "Dharma_Sindhu.Punya_Kaal.punya_kaal_start_jd": "julian_day",
            "Dharma_Sindhu.Punya_Kaal.punya_kaal_end_jd": "julian_day",
            "Prahara.duration_seconds": "second",
            "Prahara.duration_hours": "hour",
            "Daylight_Fivefold_Division.duration_seconds": "second",
            "Daylight_Fivefold_Division.duration_hours": "hour",
            "Brahma_Muhurta.duration_minutes": "minute",
            "Brahma_Muhurta.duration_seconds": "second",
            "Dur_Muhurta.duration_seconds": "second",
            "Nishita_Muhurta.muhurta_duration_seconds": "second",
            "Nishita_Muhurta.muhurta_duration_minutes": "minute",
            "Vijaya_Muhurta.muhurta_duration_seconds": "second",
            "Vijaya_Muhurta.muhurta_duration_minutes": "minute",
            "Godhuli_Muhurta.duration_seconds": "second",
            "Godhuli_Muhurta.duration_minutes": "minute",
            "Sandhya.Pratah_Sandhya.duration_seconds": "second",
            "Sandhya.Pratah_Sandhya.duration_minutes": "minute",
            "Sandhya.Madhyahna_Sandhya.duration_seconds": "second",
            "Sandhya.Madhyahna_Sandhya.duration_minutes": "minute",
            "Sandhya.Sayahna_Sandhya.duration_seconds": "second",
            "Sandhya.Sayahna_Sandhya.duration_minutes": "minute",
            "Gowri_Panchangam.division_duration_seconds": "second",
            "Gowri_Panchangam.division_duration_minutes": "minute",
            "Kala_Vela.division_duration_seconds": "second",
            "Kala_Vela.division_duration_minutes": "minute",
            "Varjyam.duration_minutes": "minute",
            "Amrita_Kaal.duration_minutes": "minute",
            "Pradosha_Kaal.duration_minutes": "minute",
            "Lagna.lagna_longitude_nirayana": "degree",
            "Lagna.lagna_longitude_sayana": "degree",
            "Lagna.degree_in_sign": "degree",
            "Lagna.ayanamsa_applied": "degree",
        }

    def _calculate_nakshatra_period_windows_for_scope(
        self,
        period_type: str,
        jd_start: float,
        jd_end: float,
        nak_idx: int,
        nak_start_jd: float,
        nak_end_jd: float,
        tz: str,
    ) -> list[dict[str, Any]]:
        windows: list[dict[str, Any]] = []
        span = 360.0 / 27.0
        current_idx = nak_idx
        current_start = nak_start_jd
        current_end = nak_end_jd
        for _ in range(4):
            if current_start >= jd_end:
                break
            windows.extend(
                self.muhurta.calculate_nakshatra_period_windows(
                    period_type,
                    current_idx,
                    current_start,
                    current_end,
                    tz,
                    jd_start,
                    jd_end,
                )
            )
            current_idx = (current_idx + 1) % 27
            current_start = current_end
            target = ((current_idx + 1) % 27) * span
            current_end = self.transit_engine.find_angle_crossing(
                current_start + 1e-6, target, 1, self.transit_engine.get_moon_longitude
            )
            if current_end <= current_start:
                break
        return sorted(windows, key=lambda item: item["window_start_jd"])

    def _build_day_night_measures(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
    ) -> dict[str, Any]:
        day_seconds = int(sunset.timestamp()) - int(sunrise.timestamp())
        night_seconds = int(next_sunrise.timestamp()) - int(sunset.timestamp())
        return {
            "dinamana": self._build_traditional_duration_payload(day_seconds),
            "ratrimana": self._build_traditional_duration_payload(night_seconds),
        }

    def _build_tithi_observance_analysis(
        self,
        kala_engine: KalaNirnayaEngine,
        tithi_number: int,
        tithi_start_jd: float,
        tithi_end_jd: float,
        sunrise_jd: float,
        next_sunrise_jd: float,
        prev_tithi_end_jd: float,
        tz: str,
    ) -> dict[str, Any]:
        analysis = kala_engine.generate_kala_nirnaya_report(
            tithi_number,
            tithi_start_jd,
            tithi_end_jd,
            prev_tithi_end_jd,
            sunrise_jd,
            sunrise_jd,
            next_sunrise_jd,
        )["viddha_tithi_analysis"]
        phase_tithi_number = ((tithi_number - 1) % 15) + 1
        phase_tithi_name = self._phase_tithi_display_name(phase_tithi_number)
        tithi_at_sunrise_today = tithi_start_jd <= sunrise_jd < tithi_end_jd
        tithi_at_sunrise_tomorrow = tithi_start_jd <= next_sunrise_jd < tithi_end_jd
        previous_tithi_pierces_today_sunrise = prev_tithi_end_jd > sunrise_jd
        return {
            "tithi_number": tithi_number,
            "tithi_name": phase_tithi_name,
            "tithi_start_jd": tithi_start_jd,
            "tithi_end_jd": tithi_end_jd,
            "status": analysis.get("status"),
            "observance_day_jd": float(analysis["observance_jd"]),
            "analysis_scope": "structural_sunrise_tithi_state",
            "festival_specific_override_required": True,
            "status_label": analysis.get("status"),
            "phase_tithi_number": phase_tithi_number,
            "phase_tithi_name": phase_tithi_name,
            "full_tithi_name": Tithi(tithi_number).get_name(),
            "tithi_start_iso": format_date_time(
                self.sun_service._jd_to_datetime(tithi_start_jd, tz)
            ),
            "tithi_end_iso": format_date_time(
                self.sun_service._jd_to_datetime(tithi_end_jd, tz)
            ),
            "previous_tithi_end_jd": prev_tithi_end_jd,
            "previous_tithi_end_iso": format_date_time(
                self.sun_service._jd_to_datetime(prev_tithi_end_jd, tz)
            ),
            "observance_day_iso": format_date_time(
                self.sun_service._jd_to_datetime(float(analysis["observance_jd"]), tz)
            ),
            "tithi_at_sunrise_today": tithi_at_sunrise_today,
            "tithi_at_sunrise_tomorrow": tithi_at_sunrise_tomorrow,
            "previous_tithi_pierces_today_sunrise": previous_tithi_pierces_today_sunrise,
            "is_tithi_vriddhi": tithi_at_sunrise_today and tithi_at_sunrise_tomorrow,
            "is_tithi_kshaya": (not tithi_at_sunrise_today)
            and (not tithi_at_sunrise_tomorrow),
        }

    def _build_nakshatra_tyajya_payload(
        self, varjyam: dict[str, Any]
    ) -> dict[str, Any]:
        return {
            **varjyam,
            "rule_system": "nakshatra_thyajyam_equals_varjyam",
            "is_equivalent_to_varjyam": True,
            "source": "Varjyam (Tyajyam) window from Panchang day calculation",
        }

    def _supported_vrata_parana_families(self) -> list[dict[str, Any]]:
        return [
            {
                "family_key": "sankashti_chaturthi",
                "family_name": "Sankashti Chaturthi",
                "phase_tithi_number": 4,
                "paksha": "Krishna",
                "paksha_label": Paksha.Krishna.get_name(),
                "observance_rule": "moonrise_with_krishna_chaturthi",
                "parana_policy": "break_after_moonrise",
            },
            {
                "family_key": "pradosha_vrata",
                "family_name": "Pradosh Vrat",
                "phase_tithi_number": 13,
                "paksha": "Any",
                "paksha_label": "Any",
                "observance_rule": "trayodashi_during_pradosha",
                "parana_policy": "break_after_pradosha_puja",
            },
            {
                "family_key": "masik_shivaratri",
                "family_name": "Masik Shivaratri",
                "phase_tithi_number": 14,
                "paksha": "Krishna",
                "paksha_label": Paksha.Krishna.get_name(),
                "observance_rule": "krishna_chaturdashi_during_nishita",
                "parana_policy": "break_after_next_sunrise_before_tithi_end",
            },
            {
                "family_key": "skanda_shashthi",
                "family_name": "Skanda Sashti",
                "phase_tithi_number": 6,
                "paksha": "Shukla",
                "paksha_label": Paksha.Shukla.get_name(),
                "observance_rule": "shashthi_at_sunrise_or_panchami_shashthi_conjugation_before_sunset",
                "parana_policy": "break_after_sunset_puja",
            },
        ]

    def _build_vrata_parana_profile(
        self,
        tithi_number: int,
        paksha: str,
        tithi_start_jd: float,
        tithi_end_jd: float,
        sunrise_jd: float,
        sunset_jd: float,
        next_sunrise_jd: float,
        moonrise_jd: float | None,
        pradosha_kaal: dict[str, Any],
        nishita_muhurta: dict[str, Any],
        tz: str,
    ) -> dict[str, Any] | None:
        phase_tithi_number = ((tithi_number - 1) % 15) + 1
        effective_paksha = paksha or "Any"
        pradosha_start_jd = (
            self._to_julian_day_from_iso(pradosha_kaal.get("pradosha_start_iso"), tz)
            if pradosha_kaal.get("pradosha_start_iso")
            else None
        )
        pradosha_end_jd = (
            self._to_julian_day_from_iso(pradosha_kaal.get("pradosha_end_iso"), tz)
            if pradosha_kaal.get("pradosha_end_iso")
            else None
        )
        nishita_start_jd = (
            self._to_julian_day_from_iso(nishita_muhurta.get("nishita_start_iso"), tz)
            if nishita_muhurta.get("nishita_start_iso")
            else None
        )
        nishita_end_jd = (
            self._to_julian_day_from_iso(nishita_muhurta.get("nishita_end_iso"), tz)
            if nishita_muhurta.get("nishita_end_iso")
            else None
        )

        for family in self._supported_vrata_parana_families():
            if family["phase_tithi_number"] != phase_tithi_number:
                continue
            if family["paksha"] != "Any" and family["paksha"] != effective_paksha:
                continue
            profile = {
                **family,
                "tithi_name": Tithi(tithi_number).get_name(),
                "tithi_start_iso": format_date_time(
                    self.sun_service._jd_to_datetime(tithi_start_jd, tz)
                ),
                "tithi_end_iso": format_date_time(
                    self.sun_service._jd_to_datetime(tithi_end_jd, tz)
                ),
                "sunrise_iso": format_date_time(
                    self.sun_service._jd_to_datetime(sunrise_jd, tz)
                ),
                "sunset_iso": format_date_time(
                    self.sun_service._jd_to_datetime(sunset_jd, tz)
                ),
                "next_sunrise_iso": format_date_time(
                    self.sun_service._jd_to_datetime(next_sunrise_jd, tz)
                ),
            }
            if family["family_key"] == "sankashti_chaturthi":
                if moonrise_jd is None or not (
                    tithi_start_jd <= moonrise_jd < tithi_end_jd
                ):
                    continue
                profile["observance_checkpoint_iso"] = format_date_time(
                    self.sun_service._jd_to_datetime(moonrise_jd, tz)
                )
                profile["parana_after_jd"] = moonrise_jd
                profile["parana_after_iso"] = format_date_time(
                    self.sun_service._jd_to_datetime(moonrise_jd, tz)
                )
                profile["parana_basis"] = "moonrise"
                profile["parana_basis_label"] = "moonrise"
                return profile
            if family["family_key"] == "pradosha_vrata":
                if pradosha_start_jd is None or pradosha_end_jd is None:
                    continue
                overlap_start_jd = max(tithi_start_jd, pradosha_start_jd)
                overlap_end_jd = min(tithi_end_jd, pradosha_end_jd)
                if overlap_end_jd <= overlap_start_jd:
                    continue
                profile["observance_window"] = {
                    "start_iso": format_date_time(
                        self.sun_service._jd_to_datetime(overlap_start_jd, tz)
                    ),
                    "end_iso": format_date_time(
                        self.sun_service._jd_to_datetime(overlap_end_jd, tz)
                    ),
                }
                profile["parana_after_jd"] = overlap_end_jd
                profile["parana_after_iso"] = format_date_time(
                    self.sun_service._jd_to_datetime(overlap_end_jd, tz)
                )
                profile["parana_basis"] = "pradosha_end"
                profile["parana_basis_label"] = "pradosha_end"
                return profile
            if family["family_key"] == "masik_shivaratri":
                if nishita_start_jd is None or nishita_end_jd is None:
                    continue
                overlap_start_jd = max(tithi_start_jd, nishita_start_jd)
                overlap_end_jd = min(tithi_end_jd, nishita_end_jd)
                if overlap_end_jd <= overlap_start_jd:
                    continue
                profile["observance_window"] = {
                    "start_iso": format_date_time(
                        self.sun_service._jd_to_datetime(overlap_start_jd, tz)
                    ),
                    "end_iso": format_date_time(
                        self.sun_service._jd_to_datetime(overlap_end_jd, tz)
                    ),
                }
                profile["parana_after_jd"] = next_sunrise_jd
                profile["parana_after_iso"] = format_date_time(
                    self.sun_service._jd_to_datetime(next_sunrise_jd, tz)
                )
                profile["parana_window_end_jd"] = (
                    tithi_end_jd if tithi_end_jd > next_sunrise_jd else None
                )
                profile["parana_window_end_iso"] = (
                    format_date_time(self.sun_service._jd_to_datetime(tithi_end_jd, tz))
                    if tithi_end_jd > next_sunrise_jd
                    else None
                )
                profile["parana_basis"] = "next_sunrise_before_tithi_end"
                profile["parana_basis_label"] = "next_sunrise_before_tithi_end"
                return profile
            if family["family_key"] == "skanda_shashthi":
                tithi_at_sunrise = tithi_start_jd <= sunrise_jd < tithi_end_jd
                tithi_begins_before_sunset = (
                    tithi_start_jd > sunrise_jd and tithi_start_jd < sunset_jd
                )
                if not tithi_at_sunrise and not tithi_begins_before_sunset:
                    continue
                checkpoint_jd = sunrise_jd if tithi_at_sunrise else tithi_start_jd
                profile["observance_checkpoint_iso"] = format_date_time(
                    self.sun_service._jd_to_datetime(checkpoint_jd, tz)
                )
                profile["parana_after_jd"] = sunset_jd
                profile["parana_after_iso"] = format_date_time(
                    self.sun_service._jd_to_datetime(sunset_jd, tz)
                )
                profile["parana_basis"] = "sunset_after_shashthi_observance"
                profile["parana_basis_label"] = "sunset"
                return profile
        return None

    def _build_traditional_duration_payload(self, seconds: float) -> dict[str, Any]:
        minutes = seconds / 60.0
        ghati = int(minutes // KalaNirnayaEngine.GHATI_IN_MINUTES)
        remaining_minutes = minutes - (ghati * KalaNirnayaEngine.GHATI_IN_MINUTES)
        pala = remaining_minutes * (60.0 / KalaNirnayaEngine.PALA_IN_SECONDS)
        return {
            "seconds": int(seconds),
            "minutes": minutes,
            "hours": seconds / 3600.0,
            "ghati": ghati,
            "pala": pala,
        }

    def _phase_tithi_display_name(self, phase_tithi_number: int) -> str:
        names = {
            1: "First Lunar Day",
            2: "Second Lunar Day",
            3: "Third Lunar Day",
            4: "Fourth Lunar Day",
            5: "Fifth Lunar Day",
            6: "Sixth Lunar Day",
            7: "Seventh Lunar Day",
            8: "Eighth Lunar Day",
            9: "Ninth Lunar Day",
            10: "Tenth Lunar Day",
            11: "Eleventh Lunar Day",
            12: "Twelfth Lunar Day",
            13: "Thirteenth Lunar Day",
            14: "Fourteenth Lunar Day",
            15: "Purnima/Amavasya",
        }
        return names[phase_tithi_number]

    def _build_period_payload(self, windows: list[dict[str, Any]]) -> dict[str, Any]:
        if not windows:
            return {"is_available": False, "window_count": 0, "windows": []}
        return {
            **windows[0],
            "is_available": True,
            "window_count": len(windows),
            "windows": windows,
        }

    def _ishtkaal(self, sr, now, ss=None, next_sr=None):
        if ss is not None:
            if now <= ss:
                dinamana = (ss - sr).total_seconds()
                elapsed = (now - sr).total_seconds()
                total_30 = 30.0 * (elapsed / dinamana) if dinamana > 0 else 0.0
            else:
                nsr = (
                    next_sr
                    if next_sr is not None
                    else (sr + datetime.timedelta(days=1))
                )
                ratrimana = (nsr - ss).total_seconds()
                elapsed = (now - ss).total_seconds()
                total_30 = (
                    30.0 + 30.0 * (elapsed / ratrimana) if ratrimana > 0 else 30.0
                )
        else:
            dinamana = 12 * 3600.0
            elapsed = (now - sr).total_seconds()
            total_30 = 30.0 * (elapsed / dinamana)

        nsr = next_sr if next_sr is not None else (sr + datetime.timedelta(days=1))
        ahoratri = (nsr - sr).total_seconds()
        elapsed_ahoratri = (now - sr).total_seconds()
        total_60 = 60.0 * (elapsed_ahoratri / ahoratri) if ahoratri > 0 else 0.0

        def extract_parts(tot):
            norm = tot % 60.0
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

        p30 = extract_parts(total_30)
        p60 = extract_parts(total_60)
        return {
            "formatted": p30["formatted"],
            "ishtkaal_30": p30["formatted"],
            "ishtkaal_30_parts": {
                "ghati": p30["ghati"],
                "pala": p30["pala"],
                "vipala": p30["vipala"],
            },
            "ishtkaal_60": p60["formatted"],
            "ishtkaal_60_parts": {
                "ghati": p60["ghati"],
                "pala": p60["pala"],
                "vipala": p60["vipala"],
            },
        }

    def _annotate(self, payload, sr, tz):
        """Mirror PHP annotateTimeOnlyFieldsWithDateTime / resolveTimeStringToDateTime."""

        def resolve_time_string(value: str, last_resolved):
            raw = value.strip().rstrip("*")
            # 12h clock
            m12 = re.match(r"^(\d{1,2}):(\d{2})(?::(\d{2}))?\s*(AM|PM)$", raw, re.I)
            if m12:
                h = int(m12.group(1)) % 12
                if m12.group(4).upper() == "PM":
                    h += 12
                minute = int(m12.group(2))
                second = int(m12.group(3) or 0)
                hour_part = h
                total_seconds = None
            else:
                m24 = re.match(r"^(\d{1,2}):(\d{2})(?::(\d{2}))?$", raw)
                if not m24:
                    return None
                hour_part = int(m24.group(1))
                minute = int(m24.group(2))
                second = int(m24.group(3) or 0)
                # Hours can exceed 23 for Bhadra offsets (e.g. 26:05:44).
                if hour_part >= 24:
                    total_seconds = hour_part * 3600 + minute * 60 + second
                else:
                    total_seconds = None

            # PHP nests start fresh lastResolvedDt=null per object, then bases on sunrise.
            reference = last_resolved if last_resolved is not None else sr
            if total_seconds is not None:
                base_midnight = sr.replace(hour=0, minute=0, second=0, microsecond=0)
                dt = base_midnight + datetime.timedelta(seconds=total_seconds)
            else:
                dt = sr.replace(
                    hour=hour_part, minute=minute, second=second, microsecond=0
                )

            if last_resolved is not None:
                if dt < last_resolved:
                    dt += datetime.timedelta(days=1)
            else:
                if dt < sr - datetime.timedelta(minutes=1):
                    dt += datetime.timedelta(days=1)
            return dt

        def walk(node):
            if isinstance(node, dict):
                # Each object resets lastResolvedDt (PHP annotate behavior).
                local_last = None
                for k, v in list(node.items()):
                    if isinstance(v, dict):
                        walk(v)
                        continue
                    if isinstance(v, list):
                        for item in v:
                            walk(item)
                        continue
                    if not isinstance(v, str):
                        continue
                    iso_key = f"{k}_iso"
                    if iso_key in node and isinstance(node[iso_key], str):
                        try:
                            parsed = datetime.datetime.strptime(
                                node[iso_key], "%d/%m/%Y %I:%M:%S %p"
                            )
                            if sr.tzinfo is not None and parsed.tzinfo is None:
                                parsed = sr.tzinfo.localize(parsed)
                            local_last = parsed
                        except ValueError:
                            pass
                        continue
                    if "/" in v or "-" in v or "," in v:
                        continue
                    if not re.match(
                        r"^\d{1,2}:\d{2}(:\d{2})?(\s?(AM|PM))?$", v.strip(), re.I
                    ):
                        continue
                    dt = resolve_time_string(v, local_last)
                    if dt is not None:
                        node[iso_key] = format_date_time(dt)
                        local_last = dt
            elif isinstance(node, list):
                for i in node:
                    walk(i)

        walk(payload)
        return payload

    def _fmt_win(self, i, t, tz):
        name = i.get("name", "")
        if t == "pada":
            name = f"{i['nakshatra']} Pada {i['pada']}"
        index = None
        phase_index = None

        def first_present(*keys):
            for key in keys:
                if key in i and i.get(key) is not None:
                    return i.get(key)
            return None

        if t == "tithi":
            value = first_present("index", "tithi")
            index = int(value) if value is not None else None
            if index is not None:
                phase_index = int(i.get("phase_index") or (((index - 1) % 15) + 1))
        elif t == "nakshatra":
            value = first_present("index", "nakshatra_index")
            index = int(value) if value is not None else None
        elif t == "yoga":
            value = first_present("index", "yoga_index")
            index = int(value) if value is not None else None
        elif t == "karana":
            value = first_present("index", "karana_index")
            index = int(value) if value is not None else None
        return {
            "name": name,
            "type": t,
            "index": index,
            "phase_index": phase_index,
            "start_jd": i["start_jd"],
            "end_jd": i["end_jd"],
            "start_iso": format_date_time(
                self.sun_service._jd_to_datetime(i["start_jd"], tz)
            ),
            "end_iso": format_date_time(
                self.sun_service._jd_to_datetime(i["end_jd"], tz)
            ),
        }

    def _check_sankranti_detailed(self, date, tz, sr_jd, ss_jd, lat, lon):
        c_s = pytz.timezone(tz).localize(
            datetime.datetime.combine(date, datetime.time.min)
        )
        jd1, jd2 = (
            self.sun_service._to_julian_day(c_s),
            self.sun_service._to_julian_day(c_s + datetime.timedelta(days=1)),
        )
        s1, s2 = (
            int(self.transit_engine.get_sun_longitude(jd1) // 30.0) % 12,
            int(self.transit_engine.get_sun_longitude(jd2) // 30.0) % 12,
        )
        if s1 != s2:
            s_jd = self.transit_engine.find_angle_crossing(
                jd1, s2 * 30.0, 1, self.transit_engine.get_sun_longitude
            )
            from astrology.utils import calculate_punya_kaal

            pk = calculate_punya_kaal(
                [
                    "Mesha",
                    "Vrishabha",
                    "Mithuna",
                    "Karka",
                    "Simha",
                    "Kanya",
                    "Tula",
                    "Vrischika",
                    "Dhanu",
                    "Makara",
                    "Kumbha",
                    "Meena",
                ][s2],
                s_jd,
                sr_jd,
                ss_jd,
            )
            return {"rashi": s2, "jd": s_jd, "punya_kaal": pk}
        return None

    def _to_julian_day_from_iso(self, value: str, tz: str) -> float:
        dt = datetime.datetime.strptime(value, "%d/%m/%Y %I:%M:%S %p")
        localized = pytz.timezone(tz).localize(dt)
        return self.sun_service._to_julian_day(localized)

    def _moonset_day_relation(self, date, moonset):
        if moonset is None:
            return None
        return "same_day" if moonset.date() == date else "next_day"

    def _build_birth(self, dt, lat, lon, tz, elev) -> dict[str, Any]:
        return {
            "year": dt.year,
            "month": dt.month,
            "day": dt.day,
            "hour": dt.hour,
            "minute": dt.minute,
            "second": dt.second,
            "timezone": tz,
            "latitude": lat,
            "longitude": lon,
            "elevation": elev,
        }
