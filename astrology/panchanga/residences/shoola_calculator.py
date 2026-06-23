from typing import Any, Optional

from astrology.enums import Vara
from astronomy.sun_service import SunService


class ShoolaCalculator:
    """
    Shoola Calculator - Handles directional inauspiciousness (Disha Shool, Nakshatra Shool).
    Ported 1:1 from PHP panchang-core.
    """

    NAKSHATRA_SHOOL_DIRECTIONS = {
        "East": [18, 21, 17],
        "West": [3, 7],
        "North": [12, 11],
        "South": [24, 0, 5, 22],
    }

    YATRA_DIRECTION_RULES = {
        "East": {
            "tithis": [1, 9],
            "weekdays": [1, 6],
            "nakshatras": ["Jyeshtha", "Dhanishtha"],
            "lagnas": ["Libra", "Aquarius"],
        },
        "South-East": {
            "tithis": [3, 11],
            "weekdays": [4, 6],
            "nakshatras": [],
            "lagnas": ["Capricorn"],
        },
        "South": {
            "tithis": [5, 13],
            "weekdays": [4],
            "nakshatras": ["Ashwini", "Shravana"],
            "lagnas": ["Scorpio", "Pisces"],
        },
        "South-West": {
            "tithis": [4, 12],
            "weekdays": [1, 5],
            "nakshatras": [],
            "lagnas": ["Cancer"],
        },
        "West": {
            "tithis": [6, 14],
            "weekdays": [0, 5],
            "nakshatras": ["Rohini", "Pushya"],
            "lagnas": ["Leo", "Sagittarius"],
        },
        "North-West": {
            "tithis": [7, 15],
            "weekdays": [0, 2],
            "nakshatras": [],
            "lagnas": ["Aries"],
        },
        "North": {
            "tithis": [2, 10],
            "weekdays": [2, 3],
            "nakshatras": ["Purva Phalguni", "Hasta"],
            "lagnas": ["Taurus", "Virgo"],
        },
        "North-East": {
            "tithis": [8, 30],
            "weekdays": [3],
            "nakshatras": [],
            "lagnas": ["Gemini"],
        },
    }

    YATRA_AUSPICIOUS_NAKSHATRAS = [
        "Ashwini",
        "Rohini",
        "Mrigashira",
        "Punarvasu",
        "Pushya",
        "Magha",
        "Hasta",
        "Anuradha",
        "Mula",
        "Shravana",
        "Dhanishtha",
        "Uttara Bhadrapada",
        "Revati",
    ]

    YATRA_AUSPICIOUS_TITHIS = [2, 3, 5, 7, 10, 11, 13]

    def __init__(self, sun_service: SunService):
        self.sun_service = sun_service

    def calculate_disha_shool(self, weekday_index: int) -> dict[str, Any]:
        direction_map = {
            0: "West",
            1: "East",
            2: "North",
            3: "North",
            4: "South",
            5: "West",
            6: "East",
        }
        direction = direction_map.get(weekday_index, "None")
        has_disha_shool = direction != "None"

        return {
            "weekday": Vara(weekday_index).get_name(),
            "direction_to_avoid": direction,
            "direction_to_avoid_key": direction,
            "has_disha_shool": has_disha_shool,
            "is_safe_for_all_directions": not has_disha_shool,
            "guidance": "Avoid travel in the indicated direction if possible."
            if has_disha_shool
            else "No Disha Shool for this weekday.",
        }

    def calculate_nakshatra_shool(
        self, nakshatra_intervals: list[dict[str, Any]], tz: str
    ) -> dict[str, Any]:
        windows = []
        for interval in nakshatra_intervals:
            direction = self._nakshatra_shool_direction(int(interval["index"]))
            if direction is None:
                continue

            windows.append(
                {
                    "direction": direction,
                    "direction_key": direction,
                    "nakshatra": interval["name"],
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
            "rule_system": "simple_travel_nakshatra_direction_table",
            "source_family": "popular_travel_muhurta_panchang_table",
            "is_complete_system": True,
            "is_present": len(windows) > 0,
            "current": windows[0] if windows else None,
            "window_count": len(windows),
            "windows": windows,
        }

    def calculate_yatra_screening(
        self,
        tithi_number: int,
        weekday_index: int,
        nakshatra_index: int,
        lagna_sign_index: int,
    ) -> dict[str, Any]:
        from astrology.enums import Nakshatra, Rasi, Tithi

        tithi_name = Tithi(self._normalize_tithi_number(tithi_number)).get_name()
        weekday_name = Vara(weekday_index).get_name()
        nakshatra_name = Nakshatra(nakshatra_index % 27).get_name()
        lagna_name = Rasi(lagna_sign_index % 12).get_name()
        normalized_tithi = self._normalize_directional_tithi_number(tithi_number)
        direction_grid = []
        recommended_directions = []
        blocked_directions = []

        for direction, rules in self.YATRA_DIRECTION_RULES.items():
            blocked_by_tithi = normalized_tithi in rules["tithis"]
            blocked_by_weekday = weekday_index in rules["weekdays"]
            blocked_by_nakshatra = nakshatra_name in rules["nakshatras"]
            blocked_by_lagna = lagna_name in rules["lagnas"]
            is_allowed = not (
                blocked_by_tithi
                or blocked_by_weekday
                or blocked_by_nakshatra
                or blocked_by_lagna
            )
            row = {
                "direction": direction,
                "direction_key": direction,
                "is_allowed": is_allowed,
                "blocked_by": {
                    "tithi": blocked_by_tithi,
                    "weekday": blocked_by_weekday,
                    "nakshatra": blocked_by_nakshatra,
                    "lagna": blocked_by_lagna,
                },
                "matching_rules": {
                    "tithis": rules["tithis"],
                    "weekdays": [Vara(idx).get_name() for idx in rules["weekdays"]],
                    "nakshatras": rules["nakshatras"],
                    "lagnas": rules["lagnas"],
                },
            }
            direction_grid.append(row)
            if is_allowed:
                recommended_directions.append(direction)
            else:
                blocked_directions.append(direction)

        return {
            "rule_system": "travel_direction_composite_tithi_vara_nakshatra_lagna",
            "source_family": "popular_travel_muhurta_nivas_shool_table",
            "is_complete_system": True,
            "scope": "pleasure_and_business_travel_only",
            "urgent_same_day_return_exception": True,
            "urgent_same_day_return_guidance": "Emergency or same-day-return travel may ignore this direction screen.",
            "pre_sunrise_emergency_window": "If travel is urgent and unavoidable, departure between 4 AM and sunrise is preferred.",
            "current_inputs": {
                "tithi_number": normalized_tithi,
                "tithi_name": tithi_name,
                "weekday": weekday_name,
                "nakshatra": nakshatra_name,
                "lagna": lagna_name,
            },
            "general_auspicious_travel_nakshatras": self.YATRA_AUSPICIOUS_NAKSHATRAS,
            "general_auspicious_travel_tithis": self.YATRA_AUSPICIOUS_TITHIS,
            "recommended_directions": recommended_directions,
            "blocked_directions": blocked_directions,
            "direction_grid": direction_grid,
        }

    def _nakshatra_shool_direction(self, nakshatra_index: int) -> str | None:
        for direction, naks in self.NAKSHATRA_SHOOL_DIRECTIONS.items():
            if nakshatra_index in naks:
                return direction
        return None

    def _normalize_directional_tithi_number(self, tithi_number: int) -> int:
        normalized = ((tithi_number - 1) % 30) + 1
        return normalized + 30 if normalized <= 0 else normalized

    def _normalize_tithi_number(self, tithi_number: int) -> int:
        normalized = ((tithi_number - 1) % 30) + 1
        return normalized + 30 if normalized <= 0 else normalized
