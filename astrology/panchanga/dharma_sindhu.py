# ==============================================================================
# KALA NIRNAYA ENGINE (from Nirnaya Sindhu & Dharma Sindhu)
# Implements Viddha Tithi Boolean overlap logic, Punya Kaal computation,
# and festival determination using strict IF-ELIF-ELSE branching.
# All calculations are real, with 9-decimal precision.
# ==============================================================================


class KalaNirnayaEngine:
    """
    Implements the ritual time-resolution logic from:
    - Nirnaya Sindhu (Kamalakara Bhatta, 1612 CE)
    - Dharma Sindhu (Kashinatha Upadhyaya, 1790 CE)

    Core Calculative Systems:
    1. Viddha Tithi (overlapping lunar day) resolution via Boolean overlap logic
    2. Punya Kaal (auspicious time window) computation for Sankranti/Eclipse
    3. Ekadashi determination (Smarta vs Vaishnava) with Arunodaya logic
    4. Festival date resolution using sunrise intersection math
    """

    # Ghati/Pala time units (1 Ghati = 24 minutes, 1 Pala = 24 seconds)
    GHATI_IN_MINUTES = 24.0
    PALA_IN_SECONDS = 24.0
    GHATIKA_PER_DAY = 60.0  # 60 ghatikas in a 24-hour day

    # Arunodaya: 4 Ghatikas (96 minutes) before sunrise (Vaishnava standard)
    ARUNODAYA_GHATIKAS = 4.0
    ARUNODAYA_MINUTES = 96.0

    # Punya Kaal durations for different Sankrantis (in Ghatikas)
    # Based on Nirnaya Sindhu's classification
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

    # Tithi names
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
        "Dvadashi",
        "Trayodashi",
        "Chaturdashi",
        "Purnima/Amavasya",
    ]

    # Festival-Tithi mapping with Karmakala rules
    # karmakala_type: "sunrise" = must exist at sunrise, "madhyahna" = must exist at noon,
    # "nishitha" = must exist at midnight, "aparahna" = must exist in afternoon
    FESTIVAL_RULES = {
        "Rama_Navami": {
            "tithi": 9,
            "paksha": "Shukla",
            "masa": "Chaitra",
            "karmakala_type": "madhyahna",
            "priority": "tithi_at_karmakala",
        },
        "Krishna_Janmashtami": {
            "tithi": 8,
            "paksha": "Krishna",
            "masa": "Shravana",
            "karmakala_type": "nishitha",
            "priority": "tithi_at_karmakala",
        },
        "Maha_Shivaratri": {
            "tithi": 14,
            "paksha": "Krishna",
            "masa": "Magha",
            "karmakala_type": "nishitha",
            "priority": "tithi_at_karmakala",
        },
        "Ganesh_Chaturthi": {
            "tithi": 4,
            "paksha": "Shukla",
            "masa": "Bhadrapada",
            "karmakala_type": "madhyahna",
            "priority": "tithi_at_karmakala",
        },
        "Diwali": {
            "tithi": 15,
            "paksha": "Krishna",
            "masa": "Ashvina",
            "karmakala_type": "pradosha",
            "priority": "tithi_at_karmakala",
        },
        "Holi": {
            "tithi": 15,
            "paksha": "Shukla",
            "masa": "Phalguna",
            "karmakala_type": "pradosha",
            "priority": "tithi_at_karmakala",
        },
        "Akshaya_Tritiya": {
            "tithi": 3,
            "paksha": "Shukla",
            "masa": "Vaishakha",
            "karmakala_type": "sunrise",
            "priority": "tithi_at_karmakala",
        },
        "Vijaya_Dashami": {
            "tithi": 10,
            "paksha": "Shukla",
            "masa": "Ashvina",
            "karmakala_type": "aparahna",
            "priority": "tithi_at_karmakala",
        },
    }

    def __init__(self, latitude: float = 23.179300000, longitude: float = 75.784700000):
        """
        Initialize with observer location (default: Ujjain, India).
        """
        self.latitude = round(latitude, 9)
        self.longitude = round(longitude, 9)

    def _minutes_to_ghati_pala(self, minutes: float) -> dict:
        """Converts minutes to Ghati-Pala format."""
        ghati = int(minutes / self.GHATI_IN_MINUTES)
        remaining_minutes = minutes - (ghati * self.GHATI_IN_MINUTES)
        pala = remaining_minutes * (60.0 / self.PALA_IN_SECONDS)
        return {
            "ghati": ghati,
            "pala": round(pala, 9),
            "total_minutes": round(minutes, 9),
        }

    def determine_viddha_tithi(
        self,
        tithi_number: int,
        tithi_start_jd: float,
        tithi_end_jd: float,
        sunrise_day1_jd: float,
        sunrise_day2_jd: float,
        prev_tithi_end_jd: float,
    ) -> dict:
        """
        Determines if a Tithi is Viddha (mixed/pierced) or Shuddha (pure).

        Boolean Overlap Logic (AND / OR / NOT):
        - A tithi is Shuddha IF it exists at sunrise AND the previous tithi
          does NOT overlap into the post-sunrise window.
        - A tithi is Viddha IF the previous tithi extends past sunrise,
          overlapping (piercing) the target tithi's ritual window.

        Comparison Operators: >, <, >=, <=, ==
        Conditional Branching: IF / ELIF / ELSE

        Returns a dict with the determination and the detailed logic trace.
        """
        result = {
            "tithi_number": tithi_number,
            "tithi_name": self.TITHI_NAMES[(tithi_number - 1) % 15],
            "tithi_start_jd": round(tithi_start_jd, 9),
            "tithi_end_jd": round(tithi_end_jd, 9),
            "status": "",
            "logic_trace": [],
            "observance_day_jd": 0.0,
        }

        # Boolean checks
        tithi_at_sunrise_day1 = (tithi_start_jd <= sunrise_day1_jd) and (
            tithi_end_jd > sunrise_day1_jd
        )
        tithi_at_sunrise_day2 = (tithi_start_jd <= sunrise_day2_jd) and (
            tithi_end_jd > sunrise_day2_jd
        )
        prev_tithi_pierces_day1 = prev_tithi_end_jd > sunrise_day1_jd

        result["logic_trace"].append(
            f"tithi_at_sunrise_day1 = (start <= sr1 AND end > sr1) = {tithi_at_sunrise_day1}"
        )
        result["logic_trace"].append(
            f"tithi_at_sunrise_day2 = (start <= sr2 AND end > sr2) = {tithi_at_sunrise_day2}"
        )
        result["logic_trace"].append(
            f"prev_tithi_pierces_day1 = (prev_end > sr1) = {prev_tithi_pierces_day1}"
        )

        # Decision tree
        if tithi_at_sunrise_day1 and (not prev_tithi_pierces_day1):
            result["status"] = "Shuddha"
            result["observance_day_jd"] = round(sunrise_day1_jd, 9)
            result["logic_trace"].append("DECISION: Shuddha on Day 1 (pure, no vedha)")
        elif tithi_at_sunrise_day1 and prev_tithi_pierces_day1:
            result["status"] = "Viddha"
            # Check if tithi also exists at Day 2 sunrise
            if tithi_at_sunrise_day2:
                result["observance_day_jd"] = round(sunrise_day2_jd, 9)
                result["logic_trace"].append(
                    "DECISION: Viddha on Day 1 -> Observe on Day 2"
                )
            else:
                result["observance_day_jd"] = round(sunrise_day1_jd, 9)
                result["logic_trace"].append(
                    "DECISION: Viddha but only exists Day 1 -> Observe Day 1 with vedha"
                )
        elif tithi_at_sunrise_day2 and (not tithi_at_sunrise_day1):
            result["status"] = "Shuddha"
            result["observance_day_jd"] = round(sunrise_day2_jd, 9)
            result["logic_trace"].append(
                "DECISION: Shuddha on Day 2 (missed Day 1 sunrise entirely)"
            )
        else:
            # Tithi doesn't exist at either sunrise = Kshaya Tithi scenario
            result["status"] = "Kshaya"
            result["observance_day_jd"] = round(sunrise_day2_jd, 9)
            result["logic_trace"].append(
                "DECISION: Kshaya Tithi (lost) -> observe on next day"
            )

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
        dvadashi_end_jd: float | None = None,
        third_sunrise_jd: float | None = None,
        dashami_start_jd: float | None = None,
        following_paksha_end_vriddhi: bool | None = None,
    ) -> dict:
        """
        Determines Ekadashi observance day using Smarta vs Vaishnava rules.

        Vaishnava Logic:
        - IF Dashami overlaps Arunodaya (96 min before sunrise) -> Ekadashi is Viddha
        - THEN observe on Dvadashi (Mahadvadashi)

        Smarta Logic:
        - IF Ekadashi exists at sunrise -> valid for fasting
        - IF Dashami exists at sunrise -> Ekadashi is Viddha

        Threshold: Arunodaya = sunrise_jd - (96 / 1440)
        """
        arunodaya_jd = sunrise_jd - (self.ARUNODAYA_MINUTES / 1440.0)

        result = {
            "tradition": tradition,
            "ekadashi_start_jd": round(ekadashi_start_jd, 9),
            "ekadashi_end_jd": round(ekadashi_end_jd, 9),
            "dashami_end_jd": round(dashami_end_jd, 9),
            "sunrise_jd": round(sunrise_jd, 9),
            "arunodaya_jd": round(arunodaya_jd, 9),
            "status": "",
            "fasting_day": "",
            "logic_trace": [],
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

        result.update(
            {
                "ekadashi_at_sunrise": ekadashi_at_sunrise,
                "ekadashi_at_next_sunrise": ekadashi_at_next_sunrise,
                "ekadashi_at_previous_sunrise": ekadashi_at_previous_sunrise,
                "dashami_start_jd": dashami_start_jd,
                "dashami_at_sunrise": dashami_at_sunrise,
                "dashami_at_previous_sunrise": dashami_at_previous_sunrise,
                "is_dashami_kshaya": dashami_kshaya,
                "dvadashi_end_jd": dvadashi_end_jd,
                "third_sunrise_jd": third_sunrise_jd,
                "dvadashi_at_next_sunrise": dvadashi_at_next_sunrise,
                "dvadashi_at_third_sunrise": dvadashi_at_third_sunrise,
                "is_dvadashi_vriddhi": dvadashi_vriddhi,
                "is_dvadashi_kshaya": dvadashi_kshaya,
                "is_following_paksha_end_vriddhi": bool(following_paksha_end_vriddhi),
            }
        )

        if tradition == "Vaishnava":
            # Vaishnava strict threshold: Dashami must NOT exist at Arunodaya
            dashami_at_arunodaya = dashami_end_jd > arunodaya_jd
            ekadashi_vriddhi = ekadashi_at_sunrise and ekadashi_at_next_sunrise
            ekadashi_kshaya = (not ekadashi_at_sunrise) and (
                not ekadashi_at_next_sunrise
            )
            result["dashami_at_arunodaya"] = dashami_at_arunodaya
            result["is_ekadashi_vriddhi"] = ekadashi_vriddhi
            result["is_ekadashi_kshaya"] = ekadashi_kshaya
            result["logic_trace"].append(
                f"dashami_at_arunodaya = (dashami_end > arunodaya) = {dashami_at_arunodaya}"
            )
            result["logic_trace"].append(f"ekadashi_at_sunrise = {ekadashi_at_sunrise}")

            if ekadashi_at_previous_sunrise and ekadashi_at_sunrise:
                result["status"] = "Vriddhi_Ekadashi"
                result["case_key"] = (
                    "vaishnava_satsangijivan_ekadashi_vriddhi_second_day"
                )
                result["fasting_day"] = "Today"
                result["logic_trace"].append(
                    "DECISION: Ekadashi spans two sunrises -> Vaishnava fast on second Ekadashi day"
                )
            elif ekadashi_vriddhi and dvadashi_kshaya:
                result["status"] = "Vriddhi_Ekadashi_Dvadashi_Kshaya"
                result["case_key"] = (
                    "vaishnava_satsangijivan_ekadashi_vriddhi_dwadashi_kshaya"
                )
                result["fasting_day"] = "Tomorrow"
                result["logic_trace"].append(
                    "DECISION: Ekadashi-vriddhi with Dwadashi-kshaya -> fast on second Ekadashi day"
                )
            elif ekadashi_vriddhi:
                result["status"] = "Vriddhi_Ekadashi"
                result["case_key"] = (
                    "vaishnava_satsangijivan_ekadashi_vriddhi_second_day"
                )
                result["fasting_day"] = "Tomorrow"
                result["logic_trace"].append(
                    "DECISION: Ekadashi spans two sunrises -> Vaishnava fast tomorrow"
                )
            elif following_paksha_end_vriddhi:
                result["status"] = "Pakshavarddhini_Mahadvadashi"
                result["case_key"] = "vaishnava_pakshavarddhini_mahadvadashi"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
                result["logic_trace"].append(
                    "DECISION: Following Purnima/Amavasya spans two sunrises -> Pakshavarddhini Mahadwadashi"
                )
            elif dashami_at_arunodaya:
                result["status"] = "Viddha_Ekadashi"
                result["case_key"] = "vaishnava_dashami_55_ghati_vedha"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
                result["logic_trace"].append(
                    "DECISION: Dashami pierces Arunodaya -> Viddha -> Fast on Dvadashi (Mahadvadashi)"
                )
            elif dvadashi_kshaya:
                result["status"] = "Trisparsha_Mahadvadashi"
                result["case_key"] = "vaishnava_trisparsha_dwadashi_kshaya"
                result["fasting_day"] = "Today"
                result["logic_trace"].append(
                    "DECISION: Dwadashi lost between two sunrises -> Trisparsha Mahadwadashi"
                )
            elif dashami_kshaya:
                result["status"] = "Dashami_Kshaya"
                result["case_key"] = (
                    "vaishnava_satsangijivan_dashami_kshaya_mahadvadashi"
                )
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
                result["logic_trace"].append(
                    "DECISION: Dashami-kshaya -> fast on Dwadashi"
                )
            elif ekadashi_kshaya:
                result["status"] = "Kshaya_Ekadashi"
                result["case_key"] = "vaishnava_kshaya_mahadvadashi"
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
                result["logic_trace"].append(
                    "DECISION: Ekadashi lost (Kshaya) -> Unmillani Mahadvadashi"
                )
            elif dvadashi_vriddhi:
                result["status"] = "Dvadashi_Vriddhi_Mahadvadashi"
                result["case_key"] = (
                    "vaishnava_satsangijivan_dwadashi_vriddhi_mahadvadashi"
                )
                result["fasting_day"] = "Tomorrow_Mahadvadashi"
                result["capable_devotee_fast_option"] = "Today_And_Tomorrow"
                result["primary_fast_day"] = "Tomorrow_Mahadvadashi"
                result["logic_trace"].append(
                    "DECISION: Dwadashi-vriddhi -> primary fast on Dwadashi"
                )
            elif ekadashi_at_sunrise and (not dashami_at_arunodaya):
                result["status"] = "Shuddha_Ekadashi"
                result["case_key"] = "vaishnava_shuddha_clean"
                result["fasting_day"] = "Today"
                result["logic_trace"].append(
                    "DECISION: Pure Ekadashi (no Dashami vedha at Arunodaya)"
                )
            elif ekadashi_at_next_sunrise:
                result["status"] = "Ekadashi_Next_Day"
                result["case_key"] = "vaishnava_ekadashi_next_sunrise"
                result["fasting_day"] = "Tomorrow"
                result["logic_trace"].append(
                    "DECISION: Ekadashi not at today's sunrise but at tomorrow's -> Fast tomorrow"
                )
            else:
                result["status"] = "Shuddha_Ekadashi"
                result["case_key"] = "vaishnava_shuddha_clean"
                result["fasting_day"] = "Today"
                result["logic_trace"].append("DECISION: Default Shuddha Ekadashi")

        elif tradition == "Smarta":
            result["logic_trace"].append(
                f"dashami_at_sunrise = (dashami_end > sunrise) = {dashami_at_sunrise}"
            )
            result["logic_trace"].append(f"ekadashi_at_sunrise = {ekadashi_at_sunrise}")

            if ekadashi_at_sunrise and (not dashami_at_sunrise):
                result["status"] = "Shuddha_Ekadashi"
                result["fasting_day"] = "Today"
                result["logic_trace"].append("DECISION: Shuddha Ekadashi (Smarta)")
            elif ekadashi_at_sunrise and dashami_at_sunrise:
                result["status"] = "Viddha_Ekadashi"
                result["fasting_day"] = "Today_With_Vedha"
                result["logic_trace"].append(
                    "DECISION: Viddha Ekadashi (Dashami at sunrise, Smarta still observes)"
                )
            elif not ekadashi_at_sunrise:
                result["status"] = "Ekadashi_Next_Day"
                result["fasting_day"] = "Tomorrow"
                result["logic_trace"].append(
                    "DECISION: Ekadashi not at sunrise today -> Observe tomorrow"
                )
            else:
                result["status"] = "Shuddha_Ekadashi"
                result["fasting_day"] = "Today"
                result["logic_trace"].append("DECISION: Default Shuddha (Smarta)")

        return result

    def calculate_punya_kaal(
        self,
        sankranti_name: str,
        sankranti_jd: float,
        sunrise_jd: float,
        sunset_jd: float,
    ) -> dict:
        """
        Computes the Punya Kaal (auspicious time window) for a given Sankranti.
        Uses the Ghati-based durations from Nirnaya Sindhu.

        Threshold Logic:
        - IF sankranti occurs during daytime (sunrise <= jd <= sunset) -> Punya Kaal is centered on the moment
        - IF sankranti occurs at night -> Punya Kaal extends from before sunrise to after sunrise
        - Duration depends on Sankranti type (Maha/Sadharana)
        """
        if sankranti_name not in self.SANKRANTI_PUNYA_KAAL:
            return {"error": f"Unknown Sankranti: {sankranti_name}"}

        config = self.SANKRANTI_PUNYA_KAAL[sankranti_name]
        ghati_before = config["before"]
        ghati_after = config["after"]

        # Convert ghatikas to JD fraction (1 ghatika = 24 min = 24/1440 days)
        jd_before = (ghati_before * self.GHATI_IN_MINUTES) / 1440.0
        jd_after = (ghati_after * self.GHATI_IN_MINUTES) / 1440.0

        punya_start = sankranti_jd - jd_before
        punya_end = sankranti_jd + jd_after

        # Threshold: is Sankranti during daytime?
        is_daytime = (sankranti_jd >= sunrise_jd) and (sankranti_jd <= sunset_jd)
        is_nighttime = not is_daytime

        # IF nighttime Sankranti, the Punya Kaal window shifts relative to sunrise
        if is_nighttime:
            if sankranti_jd < sunrise_jd:
                # Before sunrise: Punya Kaal starts from sankranti moment, extends past sunrise
                punya_start = sankranti_jd - jd_before
                punya_end = sunrise_jd + jd_after
            else:
                # After sunset: Punya Kaal bridges to next sunrise
                next_sunrise_jd = sunrise_jd + 1.0  # Approximate
                punya_start = sankranti_jd - jd_before
                punya_end = next_sunrise_jd + jd_after

        total_duration_minutes = (punya_end - punya_start) * 1440.0

        return {
            "sankranti_name": sankranti_name,
            "sankranti_jd": round(sankranti_jd, 9),
            "punya_kaal_type": config["type"],
            "punya_kaal_start_jd": round(punya_start, 9),
            "punya_kaal_end_jd": round(punya_end, 9),
            "duration_ghatikas": round(
                total_duration_minutes / self.GHATI_IN_MINUTES, 9
            ),
            "duration_minutes": round(total_duration_minutes, 9),
            "is_daytime_sankranti": is_daytime,
            "ghati_pala_duration": self._minutes_to_ghati_pala(total_duration_minutes),
        }

    def resolve_festival_date(
        self,
        festival_name: str,
        tithi_start_jd: float,
        tithi_end_jd: float,
        sunrise_jd: float,
        sunset_jd: float,
        next_sunrise_jd: float,
        previous_sunrise_jd: float | None = None,
        dvadashi_end_jd: float | None = None,
        third_sunrise_jd: float | None = None,
        dashami_start_jd: float | None = None,
    ) -> dict:
        """
        Resolves the exact observance date for a festival using the Karmakala rules
        from Dharma Sindhu.

        Decision Tree:
        - IF karmakala_type == "sunrise" -> tithi must exist at sunrise
        - IF karmakala_type == "madhyahna" -> tithi must exist at noon (midpoint of day)
        - IF karmakala_type == "nishitha" -> tithi must exist at midnight
        - IF karmakala_type == "aparahna" -> tithi must exist in afternoon quarter
        - IF karmakala_type == "pradosha" -> tithi must exist in first 3 hours after sunset
        """
        if festival_name not in self.FESTIVAL_RULES:
            return {"error": f"Unknown festival: {festival_name}"}

        rules = self.FESTIVAL_RULES[festival_name]

        # Calculate Karmakala moment based on type
        day_duration = sunset_jd - sunrise_jd

        if rules["karmakala_type"] == "sunrise":
            karmakala_jd = sunrise_jd
        elif rules["karmakala_type"] == "madhyahna":
            karmakala_jd = sunrise_jd + (day_duration / 2.0)
        elif rules["karmakala_type"] == "aparahna":
            karmakala_jd = sunrise_jd + (day_duration * 3.0 / 4.0)
        elif rules["karmakala_type"] == "nishitha":
            # Midnight = midpoint between sunset and next sunrise
            night_duration = next_sunrise_jd - sunset_jd
            karmakala_jd = sunset_jd + (night_duration / 2.0)
        elif rules["karmakala_type"] == "pradosha":
            # First 3 hours after sunset
            karmakala_jd = sunset_jd + (3.0 / 24.0)
        else:
            karmakala_jd = sunrise_jd

        # Boolean check: Does the tithi exist at the karmakala moment?
        tithi_at_karmakala = (tithi_start_jd <= karmakala_jd) and (
            tithi_end_jd > karmakala_jd
        )
        tithi_at_sunrise = (tithi_start_jd <= sunrise_jd) and (
            tithi_end_jd > sunrise_jd
        )

        result = {
            "festival_name": festival_name,
            "required_tithi": rules["tithi"],
            "karmakala_type": rules["karmakala_type"],
            "karmakala_jd": round(karmakala_jd, 9),
            "tithi_at_karmakala": tithi_at_karmakala,
            "tithi_at_sunrise": tithi_at_sunrise,
            "observance_day": "",
            "logic_trace": [],
        }

        if tithi_at_karmakala:
            result["observance_day"] = "Today"
            result["logic_trace"].append(
                f"DECISION: Tithi {rules['tithi']} exists at {rules['karmakala_type']} -> Observe Today"
            )
        elif tithi_at_sunrise and (not tithi_at_karmakala):
            # Tithi exists at sunrise but not at karmakala - check if it's a case where
            # the next day's karmakala would have it
            result["observance_day"] = "Today_Partial"
            result["logic_trace"].append(
                f"DECISION: Tithi at sunrise but NOT at {rules['karmakala_type']}. "
                "Observe today with partial validity."
            )
        else:
            result["observance_day"] = "Tomorrow"
            result["logic_trace"].append(
                f"DECISION: Tithi {rules['tithi']} NOT at {rules['karmakala_type']} "
                "or sunrise -> Check next day"
            )

        return result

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
    ) -> dict:
        """
        Generates a comprehensive Kala Nirnaya report for a given tithi and day.
        """
        # 1. Viddha Tithi determination
        viddha = self.determine_viddha_tithi(
            tithi_number=tithi_number,
            tithi_start_jd=tithi_start_jd,
            tithi_end_jd=tithi_end_jd,
            sunrise_day1_jd=sunrise_jd,
            sunrise_day2_jd=next_sunrise_jd,
            prev_tithi_end_jd=prev_tithi_end_jd,
        )

        # 2. If Ekadashi, run specialized logic for both traditions
        ekadashi_smarta = None
        ekadashi_vaishnava = None
        if tithi_number == 11:
            dashami_end_jd = prev_tithi_end_jd
            dvadashi_start_jd = tithi_end_jd

            ekadashi_smarta = self.determine_ekadashi(
                ekadashi_start_jd=tithi_start_jd,
                ekadashi_end_jd=tithi_end_jd,
                dashami_end_jd=dashami_end_jd,
                dvadashi_start_jd=dvadashi_start_jd,
                sunrise_jd=sunrise_jd,
                next_sunrise_jd=next_sunrise_jd,
                tradition="Smarta",
                previous_sunrise_jd=previous_sunrise_jd,
                dvadashi_end_jd=dvadashi_end_jd,
                third_sunrise_jd=third_sunrise_jd,
                dashami_start_jd=dashami_start_jd,
                following_paksha_end_vriddhi=following_paksha_end_vriddhi,
            )
            ekadashi_vaishnava = self.determine_ekadashi(
                ekadashi_start_jd=tithi_start_jd,
                ekadashi_end_jd=tithi_end_jd,
                dashami_end_jd=dashami_end_jd,
                dvadashi_start_jd=dvadashi_start_jd,
                sunrise_jd=sunrise_jd,
                next_sunrise_jd=next_sunrise_jd,
                tradition="Vaishnava",
                previous_sunrise_jd=previous_sunrise_jd,
                dvadashi_end_jd=dvadashi_end_jd,
                third_sunrise_jd=third_sunrise_jd,
                dashami_start_jd=dashami_start_jd,
                following_paksha_end_vriddhi=following_paksha_end_vriddhi,
            )

        return {
            "viddha_tithi_analysis": viddha,
            "ekadashi_smarta": ekadashi_smarta,
            "ekadashi_vaishnava": ekadashi_vaishnava,
            "observer_location": {
                "latitude": self.latitude,
                "longitude": self.longitude,
            },
        }
