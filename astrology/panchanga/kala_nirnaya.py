from typing import Any, Optional


class KalaNirnayaEngine:
    """
    Kala Nirnaya Engine - Time Determination for Hindu Festivals.
    Ported 1:1 from PHP panchang-core.
    """

    GHATI_IN_MINUTES = 24.0
    PALA_IN_SECONDS = 24.0
    GHATIKA_PER_DAY = 60.0
    ARUNODAYA_GHATIKAS = 4.0
    ARUNODAYA_MINUTES = 96.0
    ARUNODAYA_MIN_GHATIKAS = 4.0
    ARUNODAYA_MAX_GHATIKAS = 5.0
    DASHAMI_VEDHA_THRESHOLD_GHATIKAS_FROM_PREVIOUS_SUNRISE = 55.0
    DASHAMI_VEDHA_THRESHOLD_MINUTES_FROM_PREVIOUS_SUNRISE = 1320.0

    SANKRANTI_PUNYA_KAAL = {
        "Makara": {"before": 16, "after": 16, "type": "Maha_Punya_Kaal"},
        "Karka": {"before": 16, "after": 16, "type": "Maha_Punya_Kaal"},
        "Mesha": {"before": 10, "after": 10, "type": "Punya_Kaal"},
        "Tula": {"before": 10, "after": 10, "type": "Punya_Kaal"},
        "Vrishabha": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Mithuna": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Simha": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Kanya": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Vrischika": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Dhanu": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Kumbha": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
        "Meena": {"before": 7, "after": 7, "type": "Sadharana_Punya_Kaal"},
    }

    TITHI_NAMES = [
        "Prathama",
        "Dvitiya",
        "Tritiya",
        "Chaturthi",
        "Panchami",
        "Shashthi",
        "Saptami",
        "Ashtami",
        "Navami",
        "Dashami",
        "Ekadashi",
        "Dwadashi",
        "Trayodashi",
        "Chaturdashi",
        "Purnima/Amavasya",
    ]

    def __init__(self, latitude: float, longitude: float):
        self.latitude = latitude
        self.longitude = longitude

    def generate_kala_nirnaya_report(
        self,
        tithi_number: int,
        tithi_start_jd: float,
        tithi_end_jd: float,
        prev_tithi_end_jd: float,
        sunrise_jd: float,
        sunset_jd: float,
        next_sunrise_jd: float,
        previous_sunrise_jd: float | None = None,
        dvadashi_end_jd: float | None = None,
        third_sunrise_jd: float | None = None,
        dashami_start_jd: float | None = None,
        following_paksha_end_vriddhi: bool | None = None,
    ) -> dict[str, Any]:
        viddha = self.determine_viddha_tithi(
            tithi_number,
            tithi_start_jd,
            tithi_end_jd,
            sunrise_jd,
            next_sunrise_jd,
            prev_tithi_end_jd,
        )

        ek_sm, ek_va = None, None
        if ((tithi_number - 1) % 15) + 1 == 11:
            dashami_end_jd = prev_tithi_end_jd
            dvadashi_start_jd = tithi_end_jd
            ek_sm = self.determine_ekadashi(
                tithi_start_jd,
                tithi_end_jd,
                dashami_end_jd,
                dvadashi_start_jd,
                sunrise_jd,
                next_sunrise_jd,
                "Smarta",
                previous_sunrise_jd,
                self.ARUNODAYA_GHATIKAS,
                sunset_jd,
                dvadashi_end_jd,
                third_sunrise_jd,
                dashami_start_jd,
                following_paksha_end_vriddhi,
            )
            ek_va = self.determine_ekadashi(
                tithi_start_jd,
                tithi_end_jd,
                dashami_end_jd,
                dvadashi_start_jd,
                sunrise_jd,
                next_sunrise_jd,
                "Vaishnava",
                previous_sunrise_jd,
                self.ARUNODAYA_GHATIKAS,
                sunset_jd,
                dvadashi_end_jd,
                third_sunrise_jd,
                dashami_start_jd,
                following_paksha_end_vriddhi,
            )

        return {
            "viddha_tithi_analysis": viddha,
            "ekadashi_smarta": ek_sm,
            "ekadashi_vaishnava": ek_va,
            "observer_location": {
                "latitude": self.latitude,
                "longitude": self.longitude,
            },
        }

    def determine_viddha_tithi(
        self,
        tithi_number: int,
        tithi_start_jd: float,
        tithi_end_jd: float,
        sunrise_day1_jd: float,
        sunrise_day2_jd: float,
        prev_tithi_end_jd: float,
    ) -> dict[str, Any]:
        result = {
            "tithi_number": tithi_number,
            "tithi_name": self.TITHI_NAMES[(tithi_number - 1) % 15],
            "tithi_start_jd": tithi_start_jd,
            "tithi_end_jd": tithi_end_jd,
            "status": "",
            "observance_day_jd": 0.0,
            "observance_jd": 0.0,
        }

        tithi_at_sunrise_day1 = (tithi_start_jd <= sunrise_day1_jd) and (
            tithi_end_jd > sunrise_day1_jd
        )
        tithi_at_sunrise_day2 = (tithi_start_jd <= sunrise_day2_jd) and (
            tithi_end_jd > sunrise_day2_jd
        )
        prev_tithi_pierces_day1 = prev_tithi_end_jd > sunrise_day1_jd

        if tithi_at_sunrise_day1 and not prev_tithi_pierces_day1:
            result["status"] = "Shuddha"
            result["observance_day_jd"] = sunrise_day1_jd
            result["observance_jd"] = sunrise_day1_jd
        elif tithi_at_sunrise_day1:
            result["status"] = "Viddha"
            result["observance_day_jd"] = (
                sunrise_day2_jd if tithi_at_sunrise_day2 else sunrise_day1_jd
            )
            result["observance_jd"] = result["observance_day_jd"]
        elif tithi_at_sunrise_day2:
            result["status"] = "Shuddha"
            result["observance_day_jd"] = sunrise_day2_jd
            result["observance_jd"] = sunrise_day2_jd
        else:
            result["status"] = "Kshaya"
            result["observance_day_jd"] = sunrise_day2_jd
            result["observance_jd"] = sunrise_day2_jd

        return result

    def determine_ekadashi(
        self,
        ekadashi_start_jd: float,
        ekadashi_end_jd: float,
        dashami_end_jd: float,
        dvadashi_start_jd: float,
        sunrise_jd: float,
        next_sunrise_jd: float,
        tradition: str = "Vaishnava",
        previous_sunrise_jd: float | None = None,
        arunodaya_ghatikas: float = ARUNODAYA_GHATIKAS,
        sunset_jd: float | None = None,
        dvadashi_end_jd: float | None = None,
        third_sunrise_jd: float | None = None,
        dashami_start_jd: float | None = None,
        following_paksha_end_vriddhi: bool | None = None,
    ) -> dict[str, Any]:
        arunodaya_ghatikas = max(
            self.ARUNODAYA_MIN_GHATIKAS,
            min(self.ARUNODAYA_MAX_GHATIKAS, arunodaya_ghatikas),
        )
        night_ghati_jd = self._night_ghati_jd(sunrise_jd, next_sunrise_jd, sunset_jd)
        arunodaya_jd = sunrise_jd - (arunodaya_ghatikas * night_ghati_jd)
        arunodaya_minutes = (sunrise_jd - arunodaya_jd) * 1440.0
        dashami_vedha_threshold_jd = sunrise_jd - (
            (
                self.GHATIKA_PER_DAY
                - self.DASHAMI_VEDHA_THRESHOLD_GHATIKAS_FROM_PREVIOUS_SUNRISE
            )
            * night_ghati_jd
        )

        result = {
            "tradition": tradition,
            "ekadashi_start_jd": ekadashi_start_jd,
            "ekadashi_end_jd": ekadashi_end_jd,
            "dashami_end_jd": dashami_end_jd,
            "sunrise_jd": sunrise_jd,
            "arunodaya_jd": arunodaya_jd,
            "arunodaya_ghatikas": arunodaya_ghatikas,
            "arunodaya_minutes": arunodaya_minutes,
            "arunodaya_basis": "dynamic_ratrimana_ghati_before_local_sunrise",
            "night_ghati_minutes": night_ghati_jd * 1440.0,
            "dashami_vedha_threshold_jd": dashami_vedha_threshold_jd,
            "dashami_vedha_threshold_ghatikas_from_previous_sunrise": self.DASHAMI_VEDHA_THRESHOLD_GHATIKAS_FROM_PREVIOUS_SUNRISE,
            "dashami_vedha_threshold_basis": "dynamic_ratrimana_5_ghati_before_local_sunrise",
            "status": "",
            "fasting_day": "",
        }

        ekadashi_at_sunrise = (ekadashi_start_jd <= sunrise_jd) and (
            ekadashi_end_jd > sunrise_jd
        )
        ekadashi_at_next_sunrise = (ekadashi_start_jd <= next_sunrise_jd) and (
            ekadashi_end_jd > next_sunrise_jd
        )
        ekadashi_at_previous_sunrise = (
            previous_sunrise_jd is not None
            and ekadashi_start_jd <= previous_sunrise_jd
            and ekadashi_end_jd > previous_sunrise_jd
        )
        dashami_at_sunrise = dashami_end_jd > sunrise_jd
        dashami_at_arunodaya = dashami_end_jd > arunodaya_jd
        dashami_at_previous_sunrise = (
            dashami_start_jd is not None
            and previous_sunrise_jd is not None
            and dashami_start_jd <= previous_sunrise_jd
            and dashami_end_jd > previous_sunrise_jd
        )
        dashami_kshaya = (
            dashami_start_jd is not None
            and previous_sunrise_jd is not None
            and not dashami_at_previous_sunrise
            and not dashami_at_sunrise
        )
        ekadashi_vriddhi = ekadashi_at_sunrise and ekadashi_at_next_sunrise
        ekadashi_kshaya = (not ekadashi_at_sunrise) and (not ekadashi_at_next_sunrise)
        if third_sunrise_jd is None:
            third_sunrise_jd = next_sunrise_jd + max(0.0, next_sunrise_jd - sunrise_jd)
        dvadashi_at_next_sunrise = (
            dvadashi_end_jd is not None
            and dvadashi_start_jd <= next_sunrise_jd
            and dvadashi_end_jd > next_sunrise_jd
        )
        dvadashi_at_third_sunrise = (
            dvadashi_end_jd is not None
            and dvadashi_start_jd <= third_sunrise_jd
            and dvadashi_end_jd > third_sunrise_jd
        )
        dvadashi_vriddhi = dvadashi_at_next_sunrise and dvadashi_at_third_sunrise
        dvadashi_kshaya = (
            dvadashi_end_jd is not None
            and not dvadashi_at_next_sunrise
            and not dvadashi_at_third_sunrise
        )

        result["ekadashi_at_sunrise"] = ekadashi_at_sunrise
        result["ekadashi_at_next_sunrise"] = ekadashi_at_next_sunrise
        result["ekadashi_at_previous_sunrise"] = ekadashi_at_previous_sunrise
        result["dashami_at_sunrise"] = dashami_at_sunrise
        result["dashami_at_arunodaya"] = dashami_at_arunodaya
        result["dashami_start_jd"] = dashami_start_jd
        result["dashami_at_previous_sunrise"] = dashami_at_previous_sunrise
        result["is_dashami_kshaya"] = dashami_kshaya
        result["is_ekadashi_vriddhi"] = ekadashi_vriddhi
        result["is_ekadashi_kshaya"] = ekadashi_kshaya
        result["dvadashi_end_jd"] = dvadashi_end_jd
        result["third_sunrise_jd"] = third_sunrise_jd
        result["dvadashi_at_next_sunrise"] = dvadashi_at_next_sunrise
        result["dvadashi_at_third_sunrise"] = dvadashi_at_third_sunrise
        result["is_dvadashi_vriddhi"] = dvadashi_vriddhi
        result["is_dvadashi_kshaya"] = dvadashi_kshaya
        result["is_following_paksha_end_vriddhi"] = bool(following_paksha_end_vriddhi)

        if tradition == "Vaishnava":
            dashami_pierces_nirnay_vedha = dashami_end_jd > dashami_vedha_threshold_jd
            result["dashami_pierces_nirnay_vedha"] = dashami_pierces_nirnay_vedha
            if ekadashi_at_previous_sunrise and ekadashi_at_sunrise:
                result["status"] = "Vriddhi_Ekadashi"
                result["case_key"] = (
                    "vaishnava_satsangijivan_ekadashi_vriddhi_second_day"
                )
                result["fasting_day"] = "Today"
            elif ekadashi_vriddhi and dvadashi_kshaya:
                result["status"] = "Vriddhi_Ekadashi_Dvadashi_Kshaya"
                result["case_key"] = (
                    "vaishnava_satsangijivan_ekadashi_vriddhi_dwadashi_kshaya"
                )
                result["fasting_day"] = "Tomorrow"
            elif ekadashi_vriddhi:
                result["status"] = "Vriddhi_Ekadashi"
                result["case_key"] = (
                    "vaishnava_satsangijivan_ekadashi_vriddhi_second_day"
                )
                result["fasting_day"] = "Tomorrow"
            elif following_paksha_end_vriddhi:
                result["status"] = "Pakshavarddhini_Mahadvadashi"
                result["case_key"] = "vaishnava_pakshavarddhini_mahadvadashi"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
            elif dashami_pierces_nirnay_vedha:
                result["status"] = "Viddha_Ekadashi"
                result["case_key"] = "vaishnava_dashami_55_ghati_vedha"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
            elif dvadashi_kshaya:
                result["status"] = "Trisparsha_Mahadvadashi"
                result["case_key"] = "vaishnava_trisparsha_dwadashi_kshaya"
                result["fasting_day"] = "Today"
            elif dashami_kshaya:
                result["status"] = "Dashami_Kshaya"
                result["case_key"] = (
                    "vaishnava_satsangijivan_dashami_kshaya_mahadvadashi"
                )
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
            elif ekadashi_kshaya:
                result["status"] = "Kshaya_Ekadashi"
                result["case_key"] = "vaishnava_kshaya_mahadvadashi"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
            elif dvadashi_vriddhi:
                result["status"] = "Dvadashi_Vriddhi_Mahadvadashi"
                result["case_key"] = (
                    "vaishnava_satsangijivan_dwadashi_vriddhi_mahadvadashi"
                )
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
                result["capable_devotee_fast_option"] = "Today_And_Tomorrow"
                result["primary_fast_day"] = "Tomorrow_Mahadvadashi"
            elif ekadashi_at_sunrise and not dashami_pierces_nirnay_vedha:
                result["status"] = "Shuddha_Ekadashi"
                result["case_key"] = "vaishnava_shuddha_clean"
                result["fasting_day"] = "Today"
            elif ekadashi_at_next_sunrise:
                result["status"] = "Ekadashi_Next_Day"
                result["case_key"] = "vaishnava_ekadashi_next_sunrise"
                result["fasting_day"] = "Tomorrow"
            else:
                result["status"] = "Unmillani_Mahadvadashi"
                result["case_key"] = "vaishnava_unmillani_mahadvadashi"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
        elif tradition == "Smarta":
            if ekadashi_vriddhi and not dashami_at_sunrise:
                result["status"] = "Vriddhi_Ekadashi"
                result["case_key"] = "smarta_vriddhi_first_day"
                result["fasting_day"] = "Today"
            elif ekadashi_at_sunrise and not dashami_at_sunrise:
                result["status"] = "Shuddha_Ekadashi"
                result["case_key"] = (
                    "smarta_shuddha_arunodaya_dashami_tolerated"
                    if dashami_at_arunodaya
                    else "smarta_shuddha_clean"
                )
                result["fasting_day"] = "Today"
            elif ekadashi_at_sunrise:
                result["status"] = "Viddha_Ekadashi"
                result["case_key"] = "smarta_dashami_at_sunrise_rejected"
                result["fasting_day"] = "Tomorrow"
            else:
                result["status"] = "Ekadashi_Next_Day"
                result["case_key"] = (
                    "smarta_kshaya_next_day"
                    if ekadashi_kshaya
                    else "smarta_ekadashi_next_sunrise"
                )
                result["fasting_day"] = "Tomorrow"

        return result

    def calculate_punya_kaal(
        self,
        sankranti_name: str,
        sankranti_jd: float,
        sunrise_jd: float,
        sunset_jd: float,
        next_sunrise_jd: float,
        previous_sunset_jd: float | None = None,
    ) -> dict[str, Any]:
        if sankranti_name not in self.SANKRANTI_PUNYA_KAAL:
            return {"error": f"Unknown Sankranti: {sankranti_name}"}

        config = self.SANKRANTI_PUNYA_KAAL[sankranti_name]
        ghati_before = config["before"]
        ghati_after = config["after"]
        is_daytime = (sankranti_jd >= sunrise_jd) and (sankranti_jd <= sunset_jd)
        day_ghati_jd = max(0.0, sunset_jd - sunrise_jd) / 30.0
        previous_night_ghati_jd = (
            (sunrise_jd - previous_sunset_jd) / 30.0
            if previous_sunset_jd is not None and sunrise_jd > previous_sunset_jd
            else max(0.0, next_sunrise_jd - sunset_jd) / 30.0
        )
        current_night_ghati_jd = max(0.0, next_sunrise_jd - sunset_jd) / 30.0
        before_ghati_jd = (
            day_ghati_jd
            if is_daytime
            else (
                previous_night_ghati_jd
                if sankranti_jd < sunrise_jd
                else current_night_ghati_jd
            )
        )
        after_ghati_jd = (
            day_ghati_jd
            if is_daytime
            else (day_ghati_jd if sankranti_jd < sunrise_jd else current_night_ghati_jd)
        )

        punya_start = sankranti_jd - (ghati_before * before_ghati_jd)
        punya_end = sankranti_jd + (ghati_after * after_ghati_jd)

        if not is_daytime:
            if sankranti_jd < sunrise_jd:
                punya_end = sunrise_jd + (ghati_after * after_ghati_jd)
            else:
                punya_end = next_sunrise_jd + (ghati_after * day_ghati_jd)

        total_minutes = (punya_end - punya_start) * 1440.0
        duration_ghatis = (
            ghati_before + (ghati_after * (after_ghati_jd / before_ghati_jd))
            if before_ghati_jd > 0.0
            else 0.0
        )

        return {
            "sankranti_name": sankranti_name,
            "sankranti_jd": sankranti_jd,
            "punya_kaal_type": config["type"],
            "punya_kaal_start_jd": punya_start,
            "punya_kaal_end_jd": punya_end,
            "duration_ghatikas": duration_ghatis,
            "duration_minutes": total_minutes,
            "dynamic_before_ghati_minutes": before_ghati_jd * 1440.0,
            "dynamic_after_ghati_minutes": after_ghati_jd * 1440.0,
            "ghati_basis": (
                "dynamic_dinamana_30_ghati_day"
                if is_daytime
                else "dynamic_segmental_ghati_by_day_night"
            ),
            "is_daytime_sankranti": is_daytime,
            "ghati_pala_duration": self._minutes_to_ghati_pala(
                total_minutes, before_ghati_jd * 1440.0
            ),
        }

    def _minutes_to_ghati_pala(
        self, minutes: float, ghati_minutes: float = GHATI_IN_MINUTES
    ) -> dict[str, Any]:
        normalized_ghati_minutes = (
            ghati_minutes if ghati_minutes > 0.0 else self.GHATI_IN_MINUTES
        )
        ghati = int(minutes // normalized_ghati_minutes)
        remaining = minutes - (ghati * normalized_ghati_minutes)
        pala = remaining * (60.0 / normalized_ghati_minutes)
        return {
            "ghati": ghati,
            "pala": pala,
            "total_minutes": minutes,
            "ghati_minutes": normalized_ghati_minutes,
            "basis": (
                "dynamic_segmental_ghati"
                if ghati_minutes > 0.0
                and abs(ghati_minutes - self.GHATI_IN_MINUTES) > 1e-9
                else "fixed_elapsed_time_unit"
            ),
        }

    def _night_ghati_jd(
        self, sunrise_jd: float, next_sunrise_jd: float, sunset_jd: float | None
    ) -> float:
        night_duration_jd = (
            next_sunrise_jd - sunset_jd
            if sunset_jd is not None and next_sunrise_jd > sunset_jd
            else max(0.0, next_sunrise_jd - sunrise_jd)
        )
        return night_duration_jd / 30.0
