from typing import Any, Optional

from astrology.core import format_date_time
from astrology.panchanga.kala_nirnaya import KalaNirnayaEngine
from astronomy.interval_tracker import IntervalTracker
from astronomy.sun_service import SunService
from astronomy.transit import TransitEngine


class EkadashiParanaCalculator:
    """
    Ekadashi Parana Calculator - Handles fasting observance logic.
    Ported from current panchang-core.
    """

    NIRNAY_PARANA_RESTRICTED_NAKSHATRA_PADAS = {
        "Anuradha": [1],
        "Shravana": [2, 3],
        "Revati": [4],
    }

    def __init__(self, transit_engine: TransitEngine, sun_service: SunService):
        self.transit_engine = transit_engine
        self.sun_service = sun_service
        self.interval_tracker = IntervalTracker(transit_engine, sun_service)

    def build_ekadashi_observance(
        self,
        tithi_number: int,
        tithi_start_jd: float,
        tithi_end_jd: float,
        sunrise_jd: float,
        sunset_jd: float,
        next_sunrise_jd: float,
        tz: str,
        lat: float,
        lon: float,
        previous_sunrise_jd: float | None = None,
        month_amanta: str | None = None,
        paksha: str | None = None,
    ) -> dict[str, Any] | None:
        phase_tithi = ((tithi_number - 1) % 15) + 1
        if phase_tithi not in (11, 12):
            return None

        dvadashi_end_jd = None
        third_sunrise_jd = None
        dashami_start_jd = None
        following_paksha_end_vriddhi = None
        if phase_tithi == 11:
            dashami_start_angle = (tithi_number - 2) * 12.0
            dashami_start_jd = self.transit_engine.find_angle_crossing(
                tithi_start_jd - 1.2,
                dashami_start_angle,
                1,
                self.transit_engine.get_moon_sun_angle,
            )
            dvadashi_end_angle = (tithi_number + 1) * 12.0
            dvadashi_end_jd = self.transit_engine.find_angle_crossing(
                tithi_end_jd + 0.000001,
                dvadashi_end_angle,
                1,
                self.transit_engine.get_moon_sun_angle,
            )
            third_sunrise_jd = self._calculate_sunrise_for_jd_date(
                next_sunrise_jd + 1.0, tz, lat, lon
            )
            following_paksha_end_vriddhi = self._following_paksha_end_tithi_has_vriddhi(
                tithi_number, tithi_end_jd, sunrise_jd, tz, lat, lon
            )

        kala_engine = KalaNirnayaEngine(lat, lon)
        report = kala_engine.generate_kala_nirnaya_report(
            tithi_number,
            tithi_start_jd,
            tithi_end_jd,
            tithi_start_jd,
            sunrise_jd,
            sunset_jd,
            next_sunrise_jd,
            previous_sunrise_jd,
            dvadashi_end_jd,
            third_sunrise_jd,
            dashami_start_jd,
            following_paksha_end_vriddhi,
        )

        payload: dict[str, Any] = {
            "phase_tithi_number": phase_tithi,
            "phase_tithi_name": "Ekadashi" if phase_tithi == 11 else "Dwadashi",
            "phase_tithi_name_key": "Ekadashi" if phase_tithi == 11 else "Dwadashi",
            "viddha_tithi_analysis": report.get("viddha_tithi_analysis"),
            "ekadashi_smarta": report.get("ekadashi_smarta"),
            "ekadashi_vaishnava": report.get("ekadashi_vaishnava"),
        }

        if phase_tithi == 11:
            parana_day_sunset_jd = self._calculate_sunset_for_jd_date(
                next_sunrise_jd, tz, lat, lon
            )
            payload["parana"] = self.build_parana_payload(
                tithi_end_jd,
                dvadashi_end_jd,
                next_sunrise_jd,
                tz,
                True,
                month_amanta,
                paksha,
                parana_day_sunset_jd,
            )
        else:
            payload["parana"] = self.build_parana_payload(
                tithi_start_jd,
                tithi_end_jd,
                sunrise_jd,
                tz,
                False,
                month_amanta,
                paksha,
                sunset_jd,
            )

        return self._localize_ekadashi_observance_payload(payload)

    def build_parana_payload(
        self,
        dvadashi_start_jd: float,
        dvadashi_end_jd: float,
        sunrise_jd: float,
        tz: str,
        starts_tomorrow: bool,
        month_amanta: str | None = None,
        paksha: str | None = None,
        parana_day_sunset_jd: float | None = None,
    ) -> dict[str, Any]:
        hari_vasara_end_jd = dvadashi_start_jd + (
            (dvadashi_end_jd - dvadashi_start_jd) / 4.0
        )
        raw_parana_start_jd = max(sunrise_jd, hari_vasara_end_jd)
        day_duration_jd = (
            parana_day_sunset_jd - sunrise_jd
            if parana_day_sunset_jd is not None and parana_day_sunset_jd > sunrise_jd
            else 0.5
        )
        dynamic_ghati_minutes = (day_duration_jd * 1440.0) / 30.0
        dvadashi_duration_ghatikas = (
            ((dvadashi_end_jd - dvadashi_start_jd) * 1440.0) / dynamic_ghati_minutes
            if dynamic_ghati_minutes > 0.0
            else 0.0
        )
        short_dvadashi_rule = self._short_dvadashi_rule(
            dvadashi_duration_ghatikas, sunrise_jd, dvadashi_end_jd
        )
        restricted_windows = self._collect_parana_restricted_windows(
            raw_parana_start_jd, dvadashi_end_jd, tz, month_amanta, paksha
        )
        daytime_preference_rule = self._build_daytime_preference_rule(
            sunrise_jd,
            dvadashi_end_jd,
            raw_parana_start_jd,
            dvadashi_end_jd,
            day_duration_jd,
        )
        restricted_windows, allowed_windows = self._resolve_parana_windows(
            raw_parana_start_jd,
            dvadashi_end_jd,
            restricted_windows,
            daytime_preference_rule["preferred_end_jd"],
            tz,
        )
        parana_basis = self._classify_parana_basis(
            self._active_restricted_nakshatra_padas(month_amanta, paksha),
            restricted_windows,
        )
        preferred_windows = self._apply_preferred_window_cap(
            allowed_windows,
            daytime_preference_rule["preferred_end_jd"],
            tz,
        )
        first_allowed = allowed_windows[0] if allowed_windows else None
        last_allowed = allowed_windows[-1] if allowed_windows else None
        first_preferred = preferred_windows[0] if preferred_windows else None
        last_preferred = preferred_windows[-1] if preferred_windows else None

        return {
            "hari_vasara_start": self._format_dt(dvadashi_start_jd, tz),
            "hari_vasara_end": self._format_dt(hari_vasara_end_jd, tz),
            "hari_vasara_start_jd": dvadashi_start_jd,
            "hari_vasara_end_jd": hari_vasara_end_jd,
            "hari_vasara_classification_key": parana_basis["basis_key"],
            "hari_vasara_classification": parana_basis["basis_label"],
            "has_nakshatra_restrictions": parana_basis["has_nakshatra_restrictions"],
            "parana_day": "Next Day" if starts_tomorrow else "Today",
            "parana_day_key": "next_day" if starts_tomorrow else "today",
            "parana_available": bool(allowed_windows),
            "parana_start": self._format_dt(first_allowed["start_jd"], tz)
            if first_allowed
            else None,
            "parana_end": self._format_dt(last_allowed["end_jd"], tz)
            if last_allowed
            else None,
            "parana_start_jd": first_allowed["start_jd"] if first_allowed else None,
            "parana_end_jd": last_allowed["end_jd"] if last_allowed else None,
            "raw_parana_start_jd": raw_parana_start_jd,
            "raw_parana_end_jd": dvadashi_end_jd,
            "dvadashi_duration_ghatikas": dvadashi_duration_ghatikas,
            "dynamic_ghati_minutes": dynamic_ghati_minutes,
            "ghati_basis": "dynamic_dinamana_30_ghati_day",
            "parana_day_dinamana_minutes": day_duration_jd * 1440.0,
            "short_dvadashi_rule": short_dvadashi_rule,
            "symbolic_water_parana_allowed": short_dvadashi_rule[
                "symbolic_water_parana_allowed"
            ],
            "daytime_preference_rule": daytime_preference_rule,
            "preferred_parana_start": self._format_dt(first_preferred["start_jd"], tz)
            if first_preferred
            else None,
            "preferred_parana_end": self._format_dt(last_preferred["end_jd"], tz)
            if last_preferred
            else None,
            "preferred_parana_start_jd": first_preferred["start_jd"]
            if first_preferred
            else None,
            "preferred_parana_end_jd": last_preferred["end_jd"]
            if last_preferred
            else None,
            "nirnay_restricted_nakshatra_padas": self.NIRNAY_PARANA_RESTRICTED_NAKSHATRA_PADAS,
            "nirnay_restricted_nakshatra_scope": self._restricted_nakshatra_scope(
                month_amanta, paksha
            ),
            "restricted_windows": restricted_windows,
            "parana_windows": allowed_windows,
            "preferred_parana_windows": preferred_windows,
        }

    def _collect_parana_restricted_windows(
        self,
        start_jd: float,
        end_jd: float,
        tz: str,
        month_amanta: str | None,
        paksha: str | None,
    ) -> list[dict[str, Any]]:
        if end_jd <= start_jd:
            return []

        active = self._active_restricted_nakshatra_padas(month_amanta, paksha)
        if not active:
            return []

        blocked: list[dict[str, Any]] = []
        for interval in self.interval_tracker.collect_nakshatra_pada_intervals(
            start_jd, end_jd
        ):
            nakshatra = str(interval.get("nakshatra") or "")
            pada = int(interval.get("pada") or 0)
            if pada not in active.get(nakshatra, []):
                continue
            restricted_start_jd = max(start_jd, float(interval["start_jd"]))
            restricted_end_jd = min(end_jd, float(interval["end_jd"]))
            if restricted_end_jd <= restricted_start_jd:
                continue
            blocked.append(
                {
                    "nakshatra": nakshatra,
                    "pada": pada,
                    "start_jd": restricted_start_jd,
                    "end_jd": restricted_end_jd,
                    "start": self._format_dt(restricted_start_jd, tz),
                    "end": self._format_dt(restricted_end_jd, tz),
                }
            )
        return blocked

    def _filter_restricted_windows_at_parana_start(
        self,
        parana_start_jd: float,
        restricted_windows: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        for window in restricted_windows:
            if (
                float(window["start_jd"]) <= parana_start_jd
                and float(window["end_jd"]) > parana_start_jd
            ):
                return [window]
        return []

    def _resolve_parana_windows(
        self,
        raw_parana_start_jd: float,
        raw_parana_end_jd: float,
        restricted_windows: list[dict[str, Any]],
        preferred_end_jd: float | None,
        tz: str,
    ) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        active_windows = self._filter_restricted_windows_at_parana_start(
            raw_parana_start_jd, restricted_windows
        )
        window_start_jd = raw_parana_start_jd
        if active_windows:
            window_start_jd = max(window_start_jd, float(active_windows[0]["end_jd"]))

        window_end_jd = (
            min(raw_parana_end_jd, preferred_end_jd)
            if preferred_end_jd is not None
            else raw_parana_end_jd
        )

        if window_start_jd >= window_end_jd:
            if window_start_jd < raw_parana_end_jd:
                window_end_jd = raw_parana_end_jd
            else:
                window_start_jd = raw_parana_start_jd
                window_end_jd = raw_parana_end_jd
                active_windows = []

        allowed_windows = (
            [self._build_parana_window(window_start_jd, window_end_jd, tz)]
            if window_end_jd > window_start_jd
            else []
        )
        return active_windows, allowed_windows

    def _active_restricted_nakshatra_padas(
        self, month_amanta: str | None, paksha: str | None
    ) -> dict[str, list[int]]:
        if month_amanta is None or paksha is None:
            return self.NIRNAY_PARANA_RESTRICTED_NAKSHATRA_PADAS
        if paksha != "Shukla":
            return {}

        normalized = self._normalize_month_name(month_amanta)
        if normalized == "ashadha":
            return {"Anuradha": [1]}
        if normalized in ("bhadrapada", "bhadarva"):
            return {"Shravana": [2, 3]}
        if normalized in ("kartika", "kartik"):
            return {"Revati": [4]}
        return {}

    def _restricted_nakshatra_scope(
        self, month_amanta: str | None, paksha: str | None
    ) -> dict[str, Any]:
        return {
            "profile": "global_nirnay_fallback"
            if month_amanta is None or paksha is None
            else "gujarati_month_paksha_specific",
            "month_amanta": month_amanta,
            "paksha": paksha,
        }

    def _classify_parana_basis(
        self,
        active_restrictions: dict[str, list[int]],
        restricted_windows: list[dict[str, Any]],
    ) -> dict[str, Any]:
        has_restrictions = bool(active_restrictions) and bool(restricted_windows)
        return {
            "basis_key": "harivasara_nakshatra_restricted"
            if has_restrictions
            else "tithyavasara",
            "basis_label": "Harivasara" if has_restrictions else "Tithyavasara",
            "has_nakshatra_restrictions": has_restrictions,
        }

    def _short_dvadashi_rule(
        self,
        dvadashi_duration_ghatikas: float,
        sunrise_jd: float,
        dvadashi_end_jd: float,
    ) -> dict[str, Any]:
        if dvadashi_duration_ghatikas <= 1.0:
            category = "ati_alpa_dvadashi"
        elif dvadashi_duration_ghatikas < 6.0:
            category = "short_dvadashi"
        else:
            category = "normal_dvadashi"
        return {
            "category": category,
            "must_break_before_dvadashi_end": dvadashi_end_jd > sunrise_jd,
            "symbolic_water_parana_allowed": category == "ati_alpa_dvadashi",
        }

    def _build_daytime_preference_rule(
        self,
        sunrise_jd: float,
        dvadashi_end_jd: float,
        raw_parana_start_jd: float,
        first_allowed_end_jd: float | None,
        day_duration_jd: float,
    ) -> dict[str, Any]:
        madhyahna_jd = sunrise_jd + (day_duration_jd / 2.0)
        dynamic_ghati_minutes = (day_duration_jd * 1440.0) / 30.0
        preferred_end_jd = sunrise_jd + (day_duration_jd / 5.0)
        applies = (
            dvadashi_end_jd > madhyahna_jd and preferred_end_jd > raw_parana_start_jd
        )
        if first_allowed_end_jd is not None:
            applies = applies and first_allowed_end_jd > raw_parana_start_jd
        return {
            "rule_key": "pratah_kala_first_six_ghatis"
            if applies
            else "standard_dvadashi_parana",
            "applies": applies,
            "preferred_end_jd": preferred_end_jd if applies else None,
            "preferred_duration_ghatikas": 6.0 if applies else None,
            "dynamic_ghati_minutes": dynamic_ghati_minutes if applies else None,
            "madhyahna_basis": "dynamic_dinamana_midpoint",
            "preferred_duration_basis": "dynamic_dinamana_30_ghati_day",
        }

    def _calculate_sunset_for_jd_date(
        self, jd: float, tz: str, lat: float, lon: float
    ) -> float:
        date = self.sun_service._jd_to_datetime(jd, tz)
        _, sunset = self.sun_service.get_sunrise_sunset(
            {
                "year": date.year,
                "month": date.month,
                "day": date.day,
                "hour": 12,
                "minute": 0,
                "second": 0,
                "latitude": lat,
                "longitude": lon,
                "timezone": tz,
                "elevation": 0.0,
            }
        )
        return self.sun_service.to_julian_day(sunset)

    def _calculate_sunrise_for_jd_date(
        self, jd: float, tz: str, lat: float, lon: float
    ) -> float:
        date = self.sun_service._jd_to_datetime(jd, tz)
        sunrise, _ = self.sun_service.get_sunrise_sunset(
            {
                "year": date.year,
                "month": date.month,
                "day": date.day,
                "hour": 12,
                "minute": 0,
                "second": 0,
                "latitude": lat,
                "longitude": lon,
                "timezone": tz,
                "elevation": 0.0,
            }
        )
        return self.sun_service.to_julian_day(sunrise)

    def _following_paksha_end_tithi_has_vriddhi(
        self,
        ekadashi_tithi_number: int,
        search_from_jd: float,
        sunrise_jd: float,
        tz: str,
        lat: float,
        lon: float,
    ) -> bool:
        paksha_end_tithi_number = 15 if ekadashi_tithi_number <= 15 else 30
        paksha_end_start_angle = (paksha_end_tithi_number - 1) * 12.0
        paksha_end_end_angle = paksha_end_tithi_number * 12.0

        paksha_end_start_jd = self.transit_engine.find_angle_crossing(
            search_from_jd + 0.000001,
            paksha_end_start_angle,
            1,
            self.transit_engine.get_moon_sun_angle,
        )
        paksha_end_end_jd = self.transit_engine.find_angle_crossing(
            paksha_end_start_jd + 0.000001,
            paksha_end_end_angle,
            1,
            self.transit_engine.get_moon_sun_angle,
        )

        sunrises_in_paksha_end = 0
        for day_offset in range(1, 8):
            future_sunrise_jd = self._calculate_sunrise_for_jd_date(
                sunrise_jd + day_offset, tz, lat, lon
            )
            if paksha_end_start_jd <= future_sunrise_jd < paksha_end_end_jd:
                sunrises_in_paksha_end += 1

        return sunrises_in_paksha_end >= 2

    def _normalize_month_name(self, month: str) -> str:
        clean = []
        for char in month.strip():
            if char in "()":
                continue
            clean.append(char)
        normalized = (
            "".join(clean)
            .replace("Ā", "A")
            .replace("ā", "a")
            .replace("Ś", "Sh")
            .replace("ś", "sh")
            .replace("Ṣ", "Sh")
            .replace("ṣ", "sh")
        )
        normalized_month = "".join(ch for ch in normalized if ch.isalpha()).lower()
        return {
            "ashwin": "ashvina",
            "ashwina": "ashvina",
        }.get(normalized_month, normalized_month)

    def _subtract_restricted_windows(
        self,
        start_jd: float,
        end_jd: float,
        restricted_windows: list[dict[str, Any]],
        tz: str,
    ) -> list[dict[str, Any]]:
        if end_jd <= start_jd:
            return []
        allowed: list[dict[str, Any]] = []
        cursor = start_jd
        for window in restricted_windows:
            blocked_start = max(start_jd, float(window["start_jd"]))
            blocked_end = min(end_jd, float(window["end_jd"]))
            if blocked_start > cursor:
                allowed.append(self._build_parana_window(cursor, blocked_start, tz))
            cursor = max(cursor, blocked_end)
        if cursor < end_jd:
            allowed.append(self._build_parana_window(cursor, end_jd, tz))
        return allowed

    def _build_parana_window(
        self, start_jd: float, end_jd: float, tz: str
    ) -> dict[str, Any]:
        return {
            "start_jd": start_jd,
            "end_jd": end_jd,
            "start": self._format_dt(start_jd, tz),
            "end": self._format_dt(end_jd, tz),
        }

    def _apply_preferred_window_cap(
        self,
        allowed_windows: list[dict[str, Any]],
        preferred_end_jd: float | None,
        tz: str,
    ) -> list[dict[str, Any]]:
        if preferred_end_jd is None:
            return []
        preferred: list[dict[str, Any]] = []
        for window in allowed_windows:
            start_jd = float(window["start_jd"])
            end_jd = min(float(window["end_jd"]), preferred_end_jd)
            if end_jd <= start_jd:
                continue
            preferred.append(self._build_parana_window(start_jd, end_jd, tz))
        return preferred

    def _localize_ekadashi_observance_payload(
        self, payload: dict[str, Any]
    ) -> dict[str, Any]:
        analysis = payload.get("viddha_tithi_analysis")
        if isinstance(analysis, dict):
            analysis["status_label"] = analysis.get("status")
            analysis["tithi_name_label"] = analysis.get("tithi_name")

        for key in ("ekadashi_smarta", "ekadashi_vaishnava"):
            record = payload.get(key)
            if not isinstance(record, dict):
                continue
            record["tradition_label"] = record.get("tradition")
            record["status_label"] = record.get("status")
            record["fasting_day_label"] = record.get("fasting_day")

        parana = payload.get("parana")
        if isinstance(parana, dict):
            parana["hari_vasara_classification_label"] = parana.get(
                "hari_vasara_classification"
            )
            daytime_rule = parana.get("daytime_preference_rule")
            if isinstance(daytime_rule, dict):
                daytime_rule["rule_label"] = daytime_rule.get("rule_key")
        return payload

    def _format_dt(self, jd: float, tz: str) -> str:
        return format_date_time(self.sun_service._jd_to_datetime(jd, tz))
