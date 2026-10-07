import datetime
from typing import Any, Optional

from astrology.enums import Nakshatra, Rasi, Tithi, Vara
from astronomy.interval_tracker import IntervalTracker
from astronomy.sun_service import SunService


class SpecialYogaCalculator:
    """
    Special Yoga Calculator - Handles complex combinatorial yoga rule systems.
    Ported 1:1 from PHP panchang-core.
    """

    SARVARTHA_SIDDHI_RULES = {
        0: [3, 7, 11, 12, 20, 25],
        1: [3, 4, 7, 16, 21],
        2: [0, 2, 8, 12, 25],
        3: [2, 3, 4, 12, 16, 24, 25],
        4: [6, 7, 16, 26],
        5: [0, 6, 16, 21, 26],
        6: [3, 14, 21],
    }

    AMRIT_SIDDHI_RULES = {
        0: [12],
        1: [4],
        2: [0],
        3: [16],
        4: [7],
        5: [26],
        6: [3],
    }

    DWI_PUSHKARA_NAKSHATRAS = [4, 13, 22]
    TRI_PUSHKARA_NAKSHATRAS = [2, 6, 11, 15, 20, 24]
    PUSHKARA_TITHIS = [2, 7, 12]
    PUSHKARA_WEEKDAYS = [0, 2, 6]
    RAVI_YOGA_DISTANCES = [4, 6, 9, 10, 13, 20]
    AADAL_COUNTS = [2, 7, 9, 14, 16, 21, 23, 28]
    VIDAAL_COUNTS = [3, 6, 10, 13, 17, 20, 24, 27]

    JWALAMUKHI_RULES = {
        1: [18],
        5: [1],
        8: [2],
        9: [3],
        10: [8],
    }

    ABHIJIT_ORDER = [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        27,
        21,
        22,
        23,
        24,
        25,
        26,
    ]

    ANANDADI_YOGA_NAMES = [
        "Ananda",
        "Kaladanda",
        "Dhumra",
        "Dhata/Prajapati",
        "Saumya",
        "Dhvanksha",
        "Dhvaja",
        "Srivatsa",
        "Vajra",
        "Mudgara",
        "Chhatra",
        "Mitra",
        "Manasa",
        "Padma",
        "Lumbaka",
        "Utpata",
        "Mrityu",
        "Kana",
        "Siddhi",
        "Shubha",
        "Amrita",
        "Mushala",
        "Gada",
        "Matanga",
        "Rakshasa",
        "Chara",
        "Sthira",
        "Vardhamana",
    ]

    ANANDADI_YOGA_EFFECTS = [
        "Siddhi",
        "Mrityu",
        "Asukha",
        "Saubhagya",
        "Bahu Sukha",
        "Dhanakshaya",
        "Saubhagya",
        "Saukhyasampatti",
        "Loss / Kshaya",
        "Lakshmikshaya",
        "Rajasanmana",
        "Pushti",
        "Saubhagya",
        "Dhanagama",
        "Dhanakshaya",
        "Prananasha",
        "Mrityu",
        "Klesha",
        "Karyasiddhi",
        "Kalyana",
        "Rajasanmana",
        "Dhanakshaya",
        "Bhaya",
        "Kulavriddhi",
        "Mahakashta",
        "Karyasiddhi",
        "Griharambha",
        "Vivaha",
    ]

    ANANDADI_WEEKDAY_START_28_INDEX = {0: 0, 1: 4, 2: 8, 3: 12, 4: 16, 5: 20, 6: 24}

    AMRITADI_YOGA_TABLE = {
        0: ["Siddha", "Siddha", "Siddha", "Marana", "Amrita", "Amrita", "Siddha"],
        1: [
            "Prabalarishta",
            "Siddha",
            "Siddha",
            "Siddha",
            "Siddha",
            "Siddha",
            "Siddha",
        ],
        2: ["Siddha", "Marana", "Siddha", "Amrita", "Marana", "Siddha", "Siddha"],
        3: ["Siddha", "Amrita", "Amrita", "Siddha", "Marana", "Marana", "Amrita"],
        4: ["Siddha", "Siddha", "Siddha", "Siddha", "Marana", "Siddha", "Siddha"],
        5: ["Siddha", "Siddha", "Marana", "Siddha", "Marana", "Siddha", "Siddha"],
        6: ["Siddha", "Amrita", "Siddha", "Siddha", "Amrita", "Siddha", "Siddha"],
        7: ["Siddha", "Siddha", "Siddha", "Siddha", "Siddha", "Marana", "Siddha"],
        8: ["Siddha", "Siddha", "Siddha", "Siddha", "Siddha", "Marana", "Marana"],
        9: ["Marana", "Marana", "Siddha", "Siddha", "Amrita", "Marana", "Amrita"],
        10: ["Siddha", "Siddha", "Siddha", "Amrita", "Siddha", "Siddha", "Siddha"],
        11: ["Amrita", "Siddha", "Amrita", "Amrita", "Marana", "Siddha", "Marana"],
        12: ["Siddha", "Siddha", "Siddha", "Marana", "Siddha", "Amrita", "Marana"],
        13: [
            "Siddha",
            "Prabalarishta",
            "Siddha",
            "Siddha",
            "Siddha",
            "Siddha",
            "Marana",
        ],
        14: ["Siddha", "Amrita", "Siddha", "Siddha", "Amrita", "Siddha", "Siddha"],
        15: ["Marana", "Marana", "Marana", "Siddha", "Amrita", "Siddha", "Siddha"],
        16: ["Marana", "Siddha", "Siddha", "Amrita", "Siddha", "Siddha", "Siddha"],
        17: [
            "Marana",
            "Siddha",
            "Marana",
            "Siddha",
            "Prabalarishta",
            "Marana",
            "Siddha",
        ],
        18: ["Amrita", "Siddha", "Amrita", "Marana", "Siddha", "Amrita", "Siddha"],
        19: [
            "Siddha",
            "Marana",
            "Siddha",
            "Amrita",
            "Siddha",
            "Prabalarishta",
            "Siddha",
        ],
        20: [
            "Amrita",
            "Marana",
            "Prabalarishta",
            "Amrita",
            "Siddha",
            "Siddha",
            "Siddha",
        ],
        21: ["Amrita", "Amrita", "Siddha", "Siddha", "Siddha", "Marana", "Siddha"],
        22: [
            "Marana",
            "Siddha",
            "Siddha",
            "Prabalarishta",
            "Siddha",
            "Siddha",
            "Siddha",
        ],
        23: ["Siddha", "Siddha", "Marana", "Siddha", "Marana", "Siddha", "Amrita"],
        24: ["Siddha", "Siddha", "Marana", "Amrita", "Siddha", "Siddha", "Marana"],
        25: ["Amrita", "Siddha", "Amrita", "Siddha", "Siddha", "Siddha", "Siddha"],
        26: [
            "Amrita",
            "Siddha",
            "Siddha",
            "Marana",
            "Siddha",
            "Siddha",
            "Prabalarishta",
        ],
    }

    def __init__(self, sun_service: SunService, interval_tracker: IntervalTracker):
        self.sun_service = sun_service
        self.interval_tracker = interval_tracker

    def _clock(self, jd: float, tz: str) -> str:
        return self.sun_service._jd_to_datetime(jd, tz).strftime("%d/%m/%Y %I:%M:%S %p")

    def calculate_maitreya_yoga(
        self,
        jd_start: float,
        jd_end: float,
        weekday_index: int,
        lagna_table: list[dict[str, Any]],
        tz: str,
    ) -> dict[str, Any]:
        raw_rules = [
            {"weekday_index": 2, "nakshatra_index": 0, "lagna_sign_index": 0},
            {"weekday_index": 2, "nakshatra_index": 16, "lagna_sign_index": 7},
        ]
        rules = []
        for rule in raw_rules:
            rules.append(
                {
                    **rule,
                    "combination": (
                        f"{Vara(rule['weekday_index']).get_name()} + "
                        f"{Nakshatra(rule['nakshatra_index']).get_name()} + "
                        f"{Rasi(rule['lagna_sign_index']).get_name()} Lagna"
                    ),
                }
            )
        windows: list[dict[str, Any]] = []
        if weekday_index == 2:
            for rule in rules:
                for nak in self.interval_tracker.collect_nakshatra_intervals(
                    jd_start, jd_end
                ):
                    if nak["index"] != rule["nakshatra_index"]:
                        continue
                    for lagna in lagna_table:
                        if lagna.get("sign_index") != rule["lagna_sign_index"]:
                            continue
                        start_jd = max(float(nak["start_jd"]), float(lagna["start_jd"]))
                        end_jd = min(float(nak["end_jd"]), float(lagna["end_jd"]))
                        if start_jd >= end_jd:
                            continue
                        windows.append(
                            {
                                "combination": rule["combination"],
                                "weekday": Vara(weekday_index).get_name(),
                                "nakshatra": nak["name"],
                                "lagna": Rasi(rule["lagna_sign_index"]).get_name(),
                                "start_jd": start_jd,
                                "end_jd": end_jd,
                                "start": self._clock(start_jd, tz),
                                "end": self._clock(end_jd, tz),
                            }
                        )
        return {
            "rule_system": "weekday_nakshatra_lagna_debt_repayment",
            "is_complete_system": True,
            "is_present": bool(windows),
            "window_count": len(windows),
            "windows": windows,
            "rules": rules,
        }

    def calculate_gajachchhaya_yoga(
        self,
        jd_start: float,
        jd_end: float,
        hindu_month: dict[str, Any],
        tz: str,
    ) -> dict[str, Any]:
        variants = {
            "trayodashi_hasta_magha": {
                "rule_system": "krishna_trayodashi_sun_hasta_moon_magha",
                "description": "Krishna Trayodashi with Sun in Hasta and Moon in Magha",
                "requires_bhadrapada_pitru_paksha": False,
                "tithi_phases": [13],
                "require_krishna_paksha": True,
                "moon_nakshatra_index": 9,
            },
            "amavasya_hasta_hasta": {
                "rule_system": "krishna_amavasya_sun_hasta_moon_hasta",
                "description": "Krishna Amavasya with Sun and Moon in Hasta",
                "requires_bhadrapada_pitru_paksha": False,
                "tithi_phases": [15],
                "require_krishna_paksha": True,
                "moon_nakshatra_index": 12,
            },
            "pitru_paksha_bhadrapada_krishna_trayodashi": {
                "rule_system": "bhadrapada_krishna_trayodashi_sun_hasta_moon_magha",
                "description": "Bhadrapada Krishna Trayodashi / Pitru Paksha with Sun in Hasta and Moon in Magha",
                "requires_bhadrapada_pitru_paksha": True,
                "tithi_phases": [13],
                "require_krishna_paksha": True,
                "moon_nakshatra_index": 9,
            },
        }
        tithi_intervals = self.interval_tracker.collect_tithi_intervals(
            jd_start, jd_end
        )
        moon_intervals = self.interval_tracker.collect_nakshatra_intervals(
            jd_start, jd_end
        )
        sun_intervals = self.interval_tracker.collect_sun_nakshatra_intervals(
            jd_start, jd_end
        )
        month_context = {
            "amanta": hindu_month.get("Month_Amanta_En")
            or hindu_month.get("Month_Amanta")
            or "",
            "purnimanta": hindu_month.get("Month_Purnimanta_En")
            or hindu_month.get("Month_Purnimanta")
            or "",
        }
        variant_payload: dict[str, Any] = {}
        for key, variant in variants.items():
            month_qualified = (
                not variant["requires_bhadrapada_pitru_paksha"]
                or month_context["amanta"] == "Bhadrapada"
                or month_context["purnimanta"] == "Bhadrapada"
            )
            windows = (
                self._match_gajachchhaya(
                    tithi_intervals,
                    moon_intervals,
                    sun_intervals,
                    variant["tithi_phases"],
                    variant["require_krishna_paksha"],
                    variant["moon_nakshatra_index"],
                    tz,
                )
                if month_qualified
                else []
            )
            variant_payload[key] = {
                "rule_system": variant["rule_system"],
                "description": variant["description"],
                "requires_bhadrapada_pitru_paksha": variant[
                    "requires_bhadrapada_pitru_paksha"
                ],
                "month_qualified": month_qualified,
                "is_present": bool(windows),
                "window_count": len(windows),
                "windows": windows,
            }
        return {
            "is_complete_known_variant_set": True,
            "variant_count": len(variant_payload),
            "month_context": month_context,
            "is_present": any(item["is_present"] for item in variant_payload.values()),
            "variants": variant_payload,
        }

    def _match_gajachchhaya(
        self,
        tithi_intervals: list[dict[str, Any]],
        moon_intervals: list[dict[str, Any]],
        sun_intervals: list[dict[str, Any]],
        target_phases: list[int],
        require_krishna: bool,
        moon_nakshatra_index: int,
        tz: str,
    ) -> list[dict[str, Any]]:
        windows = []
        for tithi in tithi_intervals:
            phase = int(tithi["phase_index"])
            tithi_index = int(tithi["index"])
            if phase not in target_phases:
                continue
            is_krishna = tithi_index > 15
            if require_krishna and not is_krishna:
                continue
            for moon in moon_intervals:
                if int(moon["index"]) != moon_nakshatra_index:
                    continue
                for sun in sun_intervals:
                    if int(sun["index"]) != 12:
                        continue
                    start_jd = max(
                        float(tithi["start_jd"]),
                        float(moon["start_jd"]),
                        float(sun["start_jd"]),
                    )
                    end_jd = min(
                        float(tithi["end_jd"]),
                        float(moon["end_jd"]),
                        float(sun["end_jd"]),
                    )
                    if start_jd >= end_jd:
                        continue
                    windows.append(
                        {
                            "start_jd": start_jd,
                            "end_jd": end_jd,
                            "start": self._clock(start_jd, tz),
                            "end": self._clock(end_jd, tz),
                            "tithi": tithi["name"],
                            "paksha": "Krishna" if is_krishna else "Shukla",
                            "moon_nakshatra": moon["name"],
                            "sun_nakshatra": sun["name"],
                        }
                    )
        return windows

    def calculate_special_yogas(
        self,
        date: datetime.date,
        jd_start: float,
        jd_end: float,
        tithi_number: int,
        weekday_index: int,
        tz: str,
    ) -> dict[str, Any]:
        nak_ints = self.interval_tracker.collect_nakshatra_intervals(jd_start, jd_end)
        tithi_ints = self.interval_tracker.collect_tithi_intervals(jd_start, jd_end)
        sun_nak_ints = self.interval_tracker.collect_sun_nakshatra_intervals(
            jd_start, jd_end
        )

        payload = {
            "sarvartha_siddhi": self._build_payload(
                "Sarvartha Siddhi Yoga",
                "weekday_nakshatra",
                self._match_weekday_nakshatra(
                    nak_ints, weekday_index, self.SARVARTHA_SIDDHI_RULES, tz
                ),
            ),
            "amrit_siddhi": self._build_payload(
                "Amrit Siddhi Yoga",
                "weekday_nakshatra",
                self._match_weekday_nakshatra(
                    nak_ints, weekday_index, self.AMRIT_SIDDHI_RULES, tz
                ),
            ),
            "ravi_pushya": self._build_payload(
                "Ravi Pushya Yoga",
                "weekday_nakshatra",
                self._filter_nakshatra(nak_ints, [7], tz) if weekday_index == 0 else [],
            ),
            "guru_pushya": self._build_payload(
                "Guru Pushya Yoga",
                "weekday_nakshatra",
                self._filter_nakshatra(nak_ints, [7], tz) if weekday_index == 4 else [],
            ),
            "dwipushkar": self._build_payload(
                "Dwipushkar Yoga",
                "weekday_tithi_nakshatra",
                self._match_pushkara(
                    tithi_ints,
                    nak_ints,
                    weekday_index,
                    self.PUSHKARA_TITHIS,
                    self.DWI_PUSHKARA_NAKSHATRAS,
                    tz,
                ),
            ),
            "tripushkar": self._build_payload(
                "Tripushkar Yoga",
                "weekday_tithi_nakshatra",
                self._match_pushkara(
                    tithi_ints,
                    nak_ints,
                    weekday_index,
                    self.PUSHKARA_TITHIS,
                    self.TRI_PUSHKARA_NAKSHATRAS,
                    tz,
                ),
            ),
            "ganda_mula": self._build_payload(
                "Ganda Mula",
                "nakshatra",
                self._filter_nakshatra(nak_ints, [0, 8, 9, 17, 18, 26], tz),
            ),
            "vinchhudo": self._build_payload(
                "Vinchhudo",
                "moon_sign",
                self.interval_tracker.collect_moon_sign_windows(
                    jd_start, jd_end, 7, tz
                ),
            ),
            "ravi_yoga": self._build_payload(
                "Ravi Yoga",
                "sun_moon_nakshatra_distance",
                self._match_ravi_yoga(nak_ints, sun_nak_ints, tz),
            ),
            "aadal": self._build_payload(
                "Aadal Yoga",
                "sun_moon_nakshatra_count_with_abhijit",
                self._match_aadal_vidaal(
                    nak_ints, sun_nak_ints, self.AADAL_COUNTS, tz, "Aadal"
                ),
            ),
            "vidaal": self._build_payload(
                "Vidaal Yoga",
                "sun_moon_nakshatra_count_with_abhijit",
                self._match_aadal_vidaal(
                    nak_ints, sun_nak_ints, self.VIDAAL_COUNTS, tz, "Vidaal"
                ),
            ),
            "jwalamukhi": self._build_payload(
                "Jwalamukhi Yoga",
                "tithi_nakshatra",
                self._match_jwalamukhi(tithi_ints, nak_ints, tz),
            ),
        }

        payload["summary"] = {
            "active_yoga_keys": [k for k, v in payload.items() if v.get("is_present")],
            "sunrise_tithi": Tithi(tithi_number).get_name(),
            "weekday": Vara(weekday_index).get_name(),
            "date": date.isoformat(),
        }
        return payload

    def calculate_anandadi_yoga(
        self,
        jd_start: float,
        jd_end: float,
        weekday_index: int,
        tz: str,
        current_jd: float | None = None,
    ) -> dict[str, Any]:
        windows = []
        start_idx = self.ANANDADI_WEEKDAY_START_28_INDEX.get(weekday_index, 0)
        for interval in self.interval_tracker.collect_nakshatra_28_intervals(
            jd_start, jd_end
        ):
            y_idx = (int(interval["order_index"]) - start_idx + 28) % 28
            windows.append(
                {
                    "index": y_idx + 1,
                    "name": self.ANANDADI_YOGA_NAMES[y_idx],
                    "name_key": self.ANANDADI_YOGA_NAMES[y_idx],
                    "effect": self.ANANDADI_YOGA_EFFECTS[y_idx],
                    "effect_key": self.ANANDADI_YOGA_EFFECTS[y_idx],
                    "nakshatra": interval["name"],
                    "nakshatra_order_index": interval["order_index"],
                    "start_jd": interval["start_jd"],
                    "end_jd": interval["end_jd"],
                    "start": self.sun_service._jd_to_datetime(
                        float(interval["start_jd"]), tz
                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                    "end": self.sun_service._jd_to_datetime(
                        float(interval["end_jd"]), tz
                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                }
            )
        return {
            "rule_system": "sripati_jyotisha_ratnamala_28_nakshatra",
            "is_complete_system": True,
            "system_size": 28,
            "weekday": Vara(weekday_index).get_name(),
            "weekday_index": weekday_index,
            "weekday_start_nakshatra": self._nakshatra28_name(start_idx),
            "current": self._active_window(windows, current_jd),
            "window_count": len(windows),
            "windows": windows,
        }

    def calculate_amritadi_yoga(
        self,
        jd_start: float,
        jd_end: float,
        weekday_index: int,
        tz: str,
        current_jd: float | None = None,
    ) -> dict[str, Any]:
        windows = []
        for interval in self.interval_tracker.collect_nakshatra_intervals(
            jd_start, jd_end
        ):
            cls = self.AMRITADI_YOGA_TABLE.get(int(interval["index"]), ["Siddha"] * 7)[
                weekday_index
            ]
            windows.append(
                {
                    "classification": cls,
                    "classification_key": cls,
                    "is_auspicious": cls in ["Amrita", "Siddha"],
                    "nakshatra": interval["name"],
                    "nakshatra_index": interval["index"],
                    "weekday": Vara(weekday_index).get_name(),
                    "start_jd": interval["start_jd"],
                    "end_jd": interval["end_jd"],
                    "start": self.sun_service._jd_to_datetime(
                        interval["start_jd"], tz
                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                    "end": self.sun_service._jd_to_datetime(
                        interval["end_jd"], tz
                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                }
            )
        return {
            "rule_system": "amritadi_yoga_27_nakshatra_7_weekday",
            "is_complete_system": True,
            "system_size": 189,
            "weekday": Vara(weekday_index).get_name(),
            "weekday_index": weekday_index,
            "current": self._active_window(windows, current_jd),
            "window_count": len(windows),
            "windows": windows,
            "classifications": ["Amrita", "Siddha", "Marana", "Prabalarishta"],
        }

    def _nakshatra28_name(self, order_index: int) -> str:
        if order_index == 21:
            return "Abhijit"
        if order_index >= 22:
            return Nakshatra(order_index - 1).get_name()
        return Nakshatra(order_index).get_name()

    def _match_weekday_nakshatra(
        self,
        naks: list[dict[str, Any]],
        day_idx: int,
        rules: dict[int, list[int]],
        tz: str,
    ) -> list[dict[str, Any]]:
        return self._filter_nakshatra(naks, rules.get(day_idx, []), tz)

    def _filter_nakshatra(
        self, naks: list[dict[str, Any]], targets: list[int], tz: str
    ) -> list[dict[str, Any]]:
        windows = []
        for n in naks:
            if n["index"] in targets:
                windows.append(
                    {
                        "start_jd": n["start_jd"],
                        "end_jd": n["end_jd"],
                        "start": self.sun_service._jd_to_datetime(
                            n["start_jd"], tz
                        ).strftime("%d/%m/%Y %I:%M:%S %p"),
                        "end": self.sun_service._jd_to_datetime(
                            n["end_jd"], tz
                        ).strftime("%d/%m/%Y %I:%M:%S %p"),
                        "nakshatra": n["name"],
                    }
                )
        return windows

    def _match_pushkara(
        self,
        tithis: list[dict[str, Any]],
        naks: list[dict[str, Any]],
        day_idx: int,
        targets_t: list[int],
        targets_n: list[int],
        tz: str,
    ) -> list[dict[str, Any]]:
        if day_idx not in self.PUSHKARA_WEEKDAYS:
            return []
        windows = []
        for t in tithis:
            if t["phase_index"] in targets_t:
                for n in naks:
                    if n["index"] in targets_n:
                        s_jd = max(t["start_jd"], n["start_jd"])
                        e_jd = min(t["end_jd"], n["end_jd"])
                        if s_jd < e_jd:
                            windows.append(
                                {
                                    "start_jd": s_jd,
                                    "end_jd": e_jd,
                                    "start": self.sun_service._jd_to_datetime(
                                        s_jd, tz
                                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                    "end": self.sun_service._jd_to_datetime(
                                        e_jd, tz
                                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                    "tithi": t["name"],
                                    "nakshatra": n["name"],
                                }
                            )
        return windows

    def _match_ravi_yoga(
        self, moon_naks: list[dict[str, Any]], sun_naks: list[dict[str, Any]], tz: str
    ) -> list[dict[str, Any]]:
        windows = []
        for m in moon_naks:
            for s in sun_naks:
                s_jd = max(m["start_jd"], s["start_jd"])
                e_jd = min(m["end_jd"], s["end_jd"])
                if s_jd < e_jd:
                    dist = ((m["index"] - s["index"] + 27) % 27) + 1
                    if dist in self.RAVI_YOGA_DISTANCES:
                        windows.append(
                            {
                                "start_jd": s_jd,
                                "end_jd": e_jd,
                                "start": self.sun_service._jd_to_datetime(
                                    s_jd, tz
                                ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                "end": self.sun_service._jd_to_datetime(
                                    e_jd, tz
                                ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                "nakshatra": m["name"],
                                "sun_nakshatra": s["name"],
                                "distance_from_sun_nakshatra": dist,
                            }
                        )
        return windows

    def _match_aadal_vidaal(
        self,
        moon_naks: list[dict[str, Any]],
        sun_naks: list[dict[str, Any]],
        targets: list[int],
        tz: str,
        label: str,
    ) -> list[dict[str, Any]]:
        windows = []
        for m in moon_naks:
            for s in sun_naks:
                s_jd = max(m["start_jd"], s["start_jd"])
                e_jd = min(m["end_jd"], s["end_jd"])
                if s_jd < e_jd:
                    count = self._count_with_abhijit(s["index"], m["index"])
                    if count in targets:
                        windows.append(
                            {
                                "start_jd": s_jd,
                                "end_jd": e_jd,
                                "start": self.sun_service._jd_to_datetime(
                                    s_jd, tz
                                ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                "end": self.sun_service._jd_to_datetime(
                                    e_jd, tz
                                ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                "nakshatra": m["name"],
                                "sun_nakshatra": s["name"],
                                "count_with_abhijit": count,
                                "classification": label,
                            }
                        )
        return windows

    def _match_jwalamukhi(
        self, tithis: list[dict[str, Any]], naks: list[dict[str, Any]], tz: str
    ) -> list[dict[str, Any]]:
        windows = []
        for t in tithis:
            targets = self.JWALAMUKHI_RULES.get(int(t["phase_index"]))
            if targets:
                for n in naks:
                    if n["index"] in targets:
                        s_jd = max(t["start_jd"], n["start_jd"])
                        e_jd = min(t["end_jd"], n["end_jd"])
                        if s_jd < e_jd:
                            windows.append(
                                {
                                    "start_jd": s_jd,
                                    "end_jd": e_jd,
                                    "start": self.sun_service._jd_to_datetime(
                                        s_jd, tz
                                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                    "end": self.sun_service._jd_to_datetime(
                                        e_jd, tz
                                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                                    "tithi": t["name"],
                                    "nakshatra": n["name"],
                                }
                            )
        return windows

    def _count_with_abhijit(self, sun_idx: int, moon_idx: int) -> int:
        s = self.ABHIJIT_ORDER.index(sun_idx)
        e = self.ABHIJIT_ORDER.index(moon_idx)
        if s <= e:
            return e - s + 1
        return len(self.ABHIJIT_ORDER) - s + e + 1

    def _build_payload(
        self, name: str, basis: str, windows: list[dict[str, Any]]
    ) -> dict[str, Any]:
        return {
            "name": name,
            "name_key": name,
            "basis": basis,
            "is_present": len(windows) > 0,
            "window_count": len(windows),
            "windows": windows,
        }

    def _active_window(
        self, windows: list[dict[str, Any]], current_jd: float | None
    ) -> dict[str, Any] | None:
        if not windows:
            return None
        if current_jd is None:
            return windows[0]
        for w in windows:
            if float(w.get("start_jd", 0)) <= current_jd < float(w.get("end_jd", 0)):
                return w
        return windows[0]
