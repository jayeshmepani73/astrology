from typing import Any, Optional

from astrology.enums import Rasi, Tithi, Vara
from astronomy.sun_service import SunService


class VaasaCalculator:
    """
    Vaasa Calculator - Handles planetary residences (Shiva, Agni, Chandra, Rahu, Yogini).
    Ported 1:1 from PHP panchang-core.
    """

    SHIVA_VAASA_LABELS = {
        1: "In Cemetery",
        2: "With Gowri",
        3: "In Assembly",
        4: "At Work / Play",
        5: "At Kailash",
        6: "Mounted on Vrishabha (Nandi)",
        7: "At Dinner / Meditation",
    }

    SHIVA_VAASA_EFFECTS = {
        1: "Death / severe inauspiciousness",
        2: "Happiness and wealth",
        3: "Grief",
        4: "Difficulty",
        5: "Happiness",
        6: "Success",
        7: "Trouble / peeda",
    }

    SHIVA_VAASA_METHOD1 = {
        1: 1,
        2: 2,
        3: 3,
        4: 4,
        5: 5,
        6: 6,
        7: 7,
        8: 1,
        9: 2,
        10: 3,
        11: 4,
        12: 5,
        13: 6,
        14: 7,
        15: 1,
        16: 1,
        17: 2,
        18: 3,
        19: 4,
        20: 5,
        21: 6,
        22: 7,
        23: 1,
        24: 2,
        25: 3,
        26: 4,
        27: 5,
        28: 6,
        29: 7,
        30: 2,
    }

    SHIVA_VAASA_METHOD2 = {
        0: 1,
        1: 5,
        2: 2,
        3: 6,
        4: 3,
        5: 7,
        6: 4,
    }

    AGNI_VAASA_LABELS = {
        1: "Prithvi (Earth)",
        2: "Akaasha (Space)",
        3: "Paathaala (Nadir)",
    }

    AGNI_VAASA_EFFECTS = {
        1: "Bestows comfort",
        2: "Life threatening / highly adverse",
        3: "Destroys wealth",
    }

    YOGINI_VAASA_MAP = [
        0,
        3,
        7,
        5,
        1,
        2,
        5,
        6,
        0,
        3,
        7,
        5,
        1,
        2,
        5,
        0,
        3,
        7,
        5,
        1,
        2,
        5,
        6,
        0,
        3,
        7,
        5,
        1,
        2,
        6,
    ]

    CHANDRA_VAASA_PADA_ABODES = {
        1: "Deva",
        2: "Nara",
        3: "Pashava",
        4: "Rakshasa",
    }

    CHANDRA_VAASA_PADA_QUALITY = {
        1: "Auspicious",
        2: "Neutral",
        3: "Mixed",
        4: "Inauspicious",
    }

    CHANDRA_VAASA_RASHI_DIRECTIONS = {
        0: "East",
        1: "South",
        2: "West",
        3: "North",
        4: "East",
        5: "South",
        6: "West",
        7: "North",
        8: "East",
        9: "South",
        10: "West",
        11: "North",
    }

    DIRECTION_LABELS = {
        0: "East",
        1: "South",
        2: "West",
        3: "North",
        4: "South-West",
        5: "North-West",
        6: "North-East",
        7: "South-East",
    }

    def __init__(self, sun_service: SunService):
        self.sun_service = sun_service

    def calculate_shiva_vaasa(
        self, tithi_number: int, tithi_end_jd: float, tz: str
    ) -> dict[str, Any]:
        m1_idx = self.SHIVA_VAASA_METHOD1.get(tithi_number, 1)
        m2_idx = self.SHIVA_VAASA_METHOD2.get((tithi_number * 2 + 5) % 7, 1)

        valid_until_dt = self.sun_service._jd_to_datetime(tithi_end_jd, tz)

        return {
            "tithi_number": tithi_number,
            "tithi_name": Tithi(tithi_number).get_name(),
            "valid_until": valid_until_dt.strftime("%d/%m/%Y %I:%M:%S %p"),
            "valid_until_jd": tithi_end_jd,
            "method_1": {
                "index": m1_idx,
                "state": "Mounted on the Bull (Nandi)"
                if m1_idx == 6
                else self.SHIVA_VAASA_LABELS[m1_idx],
                "state_key": self.SHIVA_VAASA_LABELS[m1_idx],
                "effect": self.SHIVA_VAASA_EFFECTS[m1_idx],
                "effect_key": self.SHIVA_VAASA_EFFECTS[m1_idx],
            },
            "method_2": {
                "index": m2_idx,
                "state": "Mounted on the Bull (Nandi)"
                if m2_idx == 6
                else self.SHIVA_VAASA_LABELS[m2_idx],
                "state_key": self.SHIVA_VAASA_LABELS[m2_idx],
                "effect": self.SHIVA_VAASA_EFFECTS[m2_idx],
                "effect_key": self.SHIVA_VAASA_EFFECTS[m2_idx],
            },
        }

    def calculate_agni_vaasa(
        self, tithi_number: int, weekday_index: int, tithi_end_jd: float, tz: str
    ) -> dict[str, Any]:
        idx = [1, 2, 3, 1][(tithi_number + 1 + (weekday_index + 1)) % 4]
        valid_until_dt = self.sun_service._jd_to_datetime(tithi_end_jd, tz)

        return {
            "tithi_number": tithi_number,
            "tithi_name": Tithi(tithi_number).get_name(),
            "weekday": Vara(weekday_index).get_name(),
            "index": idx,
            "state": self.AGNI_VAASA_LABELS[idx],
            "state_key": self.AGNI_VAASA_LABELS[idx],
            "effect": self.AGNI_VAASA_EFFECTS[idx],
            "effect_key": self.AGNI_VAASA_EFFECTS[idx],
            "valid_until": valid_until_dt.strftime("%d/%m/%Y %I:%M:%S %p"),
            "valid_until_jd": tithi_end_jd,
        }

    def calculate_chandra_vaasa(
        self,
        pada_intervals: list[dict[str, Any]],
        tz: str,
        moon_longitude: float | None = None,
        current_jd: float | None = None,
    ) -> dict[str, Any]:
        windows = []
        for interval in pada_intervals:
            pada = int(interval["pada"])
            abode = self.CHANDRA_VAASA_PADA_ABODES[pada]
            quality = self.CHANDRA_VAASA_PADA_QUALITY[pada]

            windows.append(
                {
                    "abode": abode,
                    "abode_key": abode,
                    "quality": quality,
                    "quality_key": quality,
                    "nakshatra": interval["nakshatra"],
                    "nakshatra_index": interval["nakshatra_index"],
                    "pada": pada,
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

        dir_windows = self._build_chandra_vaasa_direction_windows(pada_intervals, tz)

        moon_sign_idx = -1
        if moon_longitude is not None:
            moon_sign_idx = int(moon_longitude // 30.0)
        elif dir_windows:
            moon_sign_idx = dir_windows[0]["moon_sign_index"]
        elif pada_intervals:
            moon_sign_idx = self._infer_moon_sign_index_from_pada_interval(
                pada_intervals[0]
            )

        direction = self.CHANDRA_VAASA_RASHI_DIRECTIONS.get(moon_sign_idx, "None")

        return {
            "rule_system": "moon_rashi_direction_4_direction",
            "source_family": "drik_nivas_shool_panchang_style",
            "is_complete_system": True,
            "moon_sign_index": moon_sign_idx,
            "moon_sign": Rasi(moon_sign_idx).get_name()
            if 0 <= moon_sign_idx <= 11
            else None,
            "direction": direction,
            "direction_key": direction,
            "current": self._active_window(dir_windows, current_jd),
            "window_count": len(dir_windows),
            "windows": dir_windows,
            "nakshatra_pada_vaasa": {
                "rule_system": "nakshatra_pada_abode_4_part",
                "source_family": "modern_nivas_shool_panchang_style",
                "current": self._active_window(windows, current_jd),
                "window_count": len(windows),
                "windows": windows,
            },
        }

    def calculate_rahu_vaasa(self, weekday_index: int) -> dict[str, Any]:
        direction_map = {
            0: "South-West",
            1: "East",
            2: "North",
            3: "North-West",
            4: "South-East",
            5: "South-East",
            6: "East",
        }
        direction = direction_map.get(weekday_index, "None")

        return {
            "rule_system": "weekday_rahu_direction_7_day",
            "is_complete_system": True,
            "weekday": Vara(weekday_index).get_name(),
            "direction": direction,
            "direction_key": direction,
            "guidance": "Rahu is considered to reside in the indicated direction for this weekday.",
        }

    def calculate_yogini_vaasa(self, tithi_number: int) -> dict[str, Any]:
        idx = (tithi_number - 1) % 30
        dir_idx = self.YOGINI_VAASA_MAP[idx]
        direction = self.DIRECTION_LABELS[dir_idx]

        return {
            "tithi_number": tithi_number,
            "tithi_name": Tithi(tithi_number).get_name(),
            "direction_index": dir_idx,
            "direction": direction,
            "direction_key": direction,
        }

    def _infer_moon_sign_index_from_pada_interval(
        self, interval: dict[str, Any]
    ) -> int:
        if not interval:
            return -1
        nak_idx = int(interval.get("nakshatra_index", 0))
        pada = max(1, min(4, int(interval.get("pada", 1))))
        abs_pada_idx = nak_idx * 4 + (pada - 1)
        return (abs_pada_idx // 9) % 12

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

    def _build_chandra_vaasa_direction_windows(
        self, pada_intervals: list[dict[str, Any]], tz: str
    ) -> list[dict[str, Any]]:
        windows = []
        for interval in pada_intervals:
            if "start_jd" not in interval or "end_jd" not in interval:
                continue

            moon_sign_idx = self._infer_moon_sign_index_from_pada_interval(interval)
            if not (0 <= moon_sign_idx <= 11):
                continue

            direction = self.CHANDRA_VAASA_RASHI_DIRECTIONS[moon_sign_idx]

            if (
                windows
                and windows[-1]["moon_sign_index"] == moon_sign_idx
                and windows[-1]["direction_key"] == direction
            ):
                windows[-1]["end_jd"] = float(interval["end_jd"])
                windows[-1]["end"] = self.sun_service._jd_to_datetime(
                    float(interval["end_jd"]), tz
                ).strftime("%d/%m/%Y %I:%M:%S %p")
                continue

            windows.append(
                {
                    "moon_sign_index": moon_sign_idx,
                    "moon_sign": Rasi(moon_sign_idx).get_name(),
                    "direction": direction,
                    "direction_key": direction,
                    "start_jd": float(interval["start_jd"]),
                    "end_jd": float(interval["end_jd"]),
                    "start": self.sun_service._jd_to_datetime(
                        float(interval["start_jd"]), tz
                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                    "end": self.sun_service._jd_to_datetime(
                        float(interval["end_jd"]), tz
                    ).strftime("%d/%m/%Y %I:%M:%S %p"),
                }
            )
        return windows
