import datetime
from typing import Any

from astronomy.interval_tracker import IntervalTracker


class PanchakCalculator:
    """
    Panchak Calculator - Handles moon longitude range detection.
    Ported 1:1 from PHP panchang-core.
    """

    WEEKDAY_TYPES = {
        0: "Roga Panchaka",
        1: "Raja Panchaka",
        2: "Agni Panchaka",
        5: "Chora Panchaka",
        6: "Mrityu Panchaka",
    }

    def __init__(self, interval_tracker: IntervalTracker):
        self.interval_tracker = interval_tracker

    def calculate_panchak(
        self, jd_start: float, jd_end: float, tz: str
    ) -> dict[str, Any]:
        windows = self.interval_tracker.collect_moon_longitude_range_windows(
            jd_start, jd_end, 300.0, 360.0, tz
        )

        for window in windows:
            for key in ("start", "end"):
                value = window.get(key)
                if isinstance(value, str) and "T" in value:
                    window[key] = datetime.datetime.fromisoformat(value).strftime(
                        "%d/%m/%Y %I:%M:%S %p"
                    )
            window["range"] = "Dhanishta Pada 3 through Revati"
            window["range_key"] = "dhanishta_pada_3_to_revati"
            weekday_index = self._weekday_index_from_jd(float(window["start_jd"]), tz)
            window["start_weekday"] = self._localized_weekday_from_jd(
                float(window["start_jd"]), tz
            )
            window["current_running_weekday"] = self._localized_weekday_from_jd(
                float(window["visible_start_jd"]), tz
            )
            window["weekday_type_key"] = self.WEEKDAY_TYPES.get(
                weekday_index, "Shubha Panchaka"
            )
            window["weekday_type"] = window["weekday_type_key"]
            window["classification_lock"] = "entry_weekday"

        return {
            "rule_system": "moon_dhanishta_pada_3_to_revati",
            "weekday_type_rule_system": "panchak_start_weekday_type_table",
            "is_complete_system": True,
            "moon_longitude_start": 300,
            "moon_longitude_end": 360,
            "is_present": len(windows) > 0,
            "window_count": len(windows),
            "current_weekday_type": windows[0]["weekday_type"] if windows else None,
            "current_weekday_type_key": windows[0]["weekday_type_key"]
            if windows
            else None,
            "windows": windows,
        }

    def _weekday_index_from_jd(self, jd: float, tz: str) -> int:
        dt = self.interval_tracker.sun_service._jd_to_datetime(jd, tz)
        return (dt.weekday() + 1) % 7

    def _localized_weekday_from_jd(self, jd: float, tz: str) -> str:
        return self.interval_tracker.sun_service._jd_to_datetime(jd, tz).strftime("%A")
