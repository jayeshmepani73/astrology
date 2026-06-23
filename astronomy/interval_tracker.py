import math
from typing import Any, Optional

from astrology.core import format_date_time, normalize
from astrology.enums import Karana, Nakshatra, Rasi, Tithi, Yoga
from astronomy.sun_service import SunService
from astronomy.transit import TransitEngine


class IntervalTracker:
    """
    Interval Tracker - Collects astronomical windows for Tithi, Nakshatra, etc.
    Ported 1:1 from PHP panchang-core.
    """

    def __init__(self, transit_engine: TransitEngine, sun_service: SunService):
        self.transit_engine = transit_engine
        self.sun_service = sun_service

    def collect_tithi_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(4):
            if cursor >= jd_end:
                break
            interval = self.get_tithi_interval_at_jd(cursor + 1e-6)
            idx = interval["index"]
            intervals.append(
                {
                    "index": idx,
                    "phase_index": ((idx - 1) % 15) + 1,
                    "name": Tithi(idx).get_name(),
                    "start_jd": interval["start_jd"],
                    "end_jd": interval["end_jd"],
                }
            )
            cursor = interval["end_jd"] + 1e-6
        return intervals

    def get_tithi_interval_at_jd(self, jd: float) -> dict[str, Any]:
        angle = self.transit_engine.get_moon_sun_angle(jd)
        tithi_idx = int(angle // 12.0) + 1
        start_jd = self.transit_engine.find_angle_crossing(
            jd,
            ((tithi_idx - 1) % 30) * 12.0,
            -1,
            self.transit_engine.get_moon_sun_angle,
        )
        end_jd = self.transit_engine.find_angle_crossing(
            jd, (tithi_idx % 30) * 12.0, 1, self.transit_engine.get_moon_sun_angle
        )
        return {"index": tithi_idx, "start_jd": start_jd, "end_jd": end_jd}

    def collect_nakshatra_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(4):
            if cursor >= jd_end:
                break
            moon_lon = self.transit_engine.get_moon_longitude(cursor + 1e-6)
            nak_idx = int(moon_lon // (360.0 / 27.0)) % 27
            start_jd = self.transit_engine.find_angle_crossing(
                cursor,
                nak_idx * (360.0 / 27.0),
                -1,
                self.transit_engine.get_moon_longitude,
            )
            end_jd = self.transit_engine.find_angle_crossing(
                cursor,
                (nak_idx + 1) * (360.0 / 27.0),
                1,
                self.transit_engine.get_moon_longitude,
            )
            intervals.append(
                {
                    "index": nak_idx,
                    "name": Nakshatra(nak_idx).get_name(),
                    "start_jd": start_jd,
                    "end_jd": end_jd,
                }
            )
            cursor = max(cursor + 0.1, end_jd + 1e-6)
        return intervals

    def collect_nakshatra_28_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(5):
            if cursor >= jd_end:
                break
            moon_lon = self.transit_engine.get_moon_longitude(cursor + 1e-6)
            order_idx = self._nakshatra_28_index_from_longitude(moon_lon)
            target_angle = self._next_nakshatra_28_boundary_after(moon_lon)
            end_jd = self.transit_engine.find_angle_crossing(
                cursor, target_angle, 1, self.transit_engine.get_moon_longitude
            )
            seg_end = min(end_jd, jd_end)
            if seg_end <= cursor:
                break
            intervals.append(
                {
                    "order_index": order_idx,
                    "name": self._nakshatra_28_name(order_idx),
                    "start_jd": cursor,
                    "end_jd": seg_end,
                }
            )
            cursor = seg_end + 1e-6
        return intervals

    def collect_nakshatra_pada_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(12):
            if cursor >= jd_end:
                break
            moon_lon = normalize(self.transit_engine.get_moon_longitude(cursor + 1e-6))
            nak_idx = int(moon_lon // (360.0 / 27.0))
            pada = int((moon_lon - nak_idx * (360.0 / 27.0)) // (360.0 / 108.0)) + 1
            start_angle = nak_idx * (360.0 / 27.0) + (pada - 1) * (360.0 / 108.0)
            target_angle = min(360.0, start_angle + (360.0 / 108.0))
            start_jd = self.transit_engine.find_angle_crossing(
                cursor, start_angle, -1, self.transit_engine.get_moon_longitude
            )
            end_jd = self.transit_engine.find_angle_crossing(
                cursor, target_angle, 1, self.transit_engine.get_moon_longitude
            )
            intervals.append(
                {
                    "nakshatra_index": nak_idx,
                    "nakshatra": Nakshatra(nak_idx).get_name(),
                    "pada": pada,
                    "start_jd": start_jd,
                    "end_jd": end_jd,
                }
            )
            if end_jd <= cursor:
                cursor += 0.1
            else:
                cursor = end_jd + 1e-6
        return intervals

    def collect_sun_nakshatra_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(2):
            if cursor >= jd_end:
                break
            sun_lon = self.transit_engine.get_sun_longitude(cursor + 1e-6)
            nak_idx = int(sun_lon // (360.0 / 27.0)) % 27
            target_angle = (nak_idx + 1) * (360.0 / 27.0)
            end_jd = self.transit_engine.find_angle_crossing(
                cursor, target_angle, 1, self.transit_engine.get_sun_longitude
            )
            intervals.append(
                {
                    "index": nak_idx,
                    "name": Nakshatra(nak_idx).get_name(),
                    "start_jd": cursor,
                    "end_jd": min(end_jd, jd_end),
                }
            )
            cursor = min(end_jd, jd_end) + 1e-6
        return intervals

    def collect_yoga_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(4):
            if cursor >= jd_end:
                break
            sum_lon = normalize(self.transit_engine.get_sun_moon_sum(cursor + 1e-6))
            yoga_idx = int(sum_lon // (360.0 / 27.0))
            start_jd = self.transit_engine.find_angle_crossing(
                cursor,
                yoga_idx * (360.0 / 27.0),
                -1,
                self.transit_engine.get_sun_moon_sum,
            )
            end_jd = self.transit_engine.find_angle_crossing(
                cursor,
                (yoga_idx + 1) * (360.0 / 27.0),
                1,
                self.transit_engine.get_sun_moon_sum,
            )
            intervals.append(
                {
                    "index": yoga_idx + 1,
                    "name": Yoga(yoga_idx).get_name(),
                    "start_jd": start_jd,
                    "end_jd": end_jd,
                }
            )
            cursor = max(cursor + 0.1, end_jd + 1e-6)
        return intervals

    def collect_karana_intervals(
        self, jd_start: float, jd_end: float
    ) -> list[dict[str, Any]]:
        intervals = []
        cursor = jd_start
        for _ in range(6):
            if cursor >= jd_end:
                break
            diff = normalize(self.transit_engine.get_moon_sun_angle(cursor + 1e-6))
            kar_idx = int(diff // 6.0)
            start_jd = self.transit_engine.find_angle_crossing(
                cursor, kar_idx * 6.0, -1, self.transit_engine.get_moon_sun_angle
            )
            end_jd = self.transit_engine.find_angle_crossing(
                cursor, (kar_idx + 1) * 6.0, 1, self.transit_engine.get_moon_sun_angle
            )
            num = kar_idx + 1
            tithi_idx = int(diff // 12.0) + 1
            fraction = math.fmod(diff, 12.0) / 12.0
            name = Karana.from_tithi(tithi_idx, fraction).get_name()
            intervals.append(
                {"index": num, "name": name, "start_jd": start_jd, "end_jd": end_jd}
            )
            if end_jd <= cursor:
                cursor += 0.1
            else:
                cursor = end_jd + 1e-6
        return intervals

    def collect_moon_sign_transitions(
        self, jd_start: float, jd_end: float, tz: str
    ) -> list[dict[str, Any]]:
        from astrology.core import format_date_time, get_sign

        curr_sign = get_sign(self.transit_engine.get_moon_longitude(jd_start + 1e-6))
        target_angle = (curr_sign + 1) * 30.0
        transition_jd = self.transit_engine.find_angle_crossing(
            jd_start, target_angle, 1, self.transit_engine.get_moon_longitude
        )

        if transition_jd >= jd_end:
            return []

        return [
            {
                "from": Rasi(curr_sign).get_name(),
                "to": Rasi((curr_sign + 1) % 12).get_name(),
                "at_jd": transition_jd,
                "at_iso": format_date_time(
                    self.sun_service._jd_to_datetime(transition_jd, tz)
                ),
            }
        ]

    def collect_moon_sign_windows(
        self, jd_start: float, jd_end: float, target_sign_index: int, tz: str
    ) -> list[dict[str, Any]]:
        windows = []
        cursor = jd_start
        for _ in range(3):
            if cursor >= jd_end:
                break
            moon_lon = self.transit_engine.get_moon_longitude(cursor + 1e-6)
            sign_idx = int(moon_lon // 30.0)
            end_jd = self.transit_engine.find_angle_crossing(
                cursor,
                ((sign_idx + 1) % 12) * 30.0,
                1,
                self.transit_engine.get_moon_longitude,
            )
            seg_end = min(end_jd, jd_end)
            if sign_idx == target_sign_index and seg_end > cursor:
                windows.append(
                    {
                        "start_jd": cursor,
                        "end_jd": seg_end,
                        "start": format_date_time(
                            self.sun_service._jd_to_datetime(cursor, tz)
                        ),
                        "end": format_date_time(
                            self.sun_service._jd_to_datetime(seg_end, tz)
                        ),
                        "moon_sign": Rasi(sign_idx).get_name(),
                    }
                )
            cursor = seg_end + 1e-6
        return windows

    def collect_moon_longitude_range_windows(
        self,
        jd_start: float,
        jd_end: float,
        range_start: float,
        range_end: float,
        tz: str,
    ) -> list[dict[str, Any]]:
        windows = []
        cursor = jd_start
        for _ in range(4):
            if cursor >= jd_end:
                break
            moon_lon = normalize(self.transit_engine.get_moon_longitude(cursor + 1e-6))
            if range_start <= moon_lon < range_end:
                true_start_jd = self.transit_engine.find_angle_crossing(
                    cursor, range_start, -1, self.transit_engine.get_moon_longitude
                )
                end_jd = self.transit_engine.find_angle_crossing(
                    cursor, range_end, 1, self.transit_engine.get_moon_longitude
                )
                seg_end = min(end_jd, jd_end)
                windows.append(
                    {
                        "start_jd": true_start_jd,
                        "end_jd": end_jd,
                        "start": self.sun_service._jd_to_datetime(
                            true_start_jd, tz
                        ).isoformat(),
                        "end": self.sun_service._jd_to_datetime(end_jd, tz).isoformat(),
                        "visible_start_jd": cursor,
                        "visible_end_jd": seg_end,
                        "visible_start": self.sun_service._jd_to_datetime(
                            cursor, tz
                        ).isoformat(),
                        "visible_end": self.sun_service._jd_to_datetime(
                            seg_end, tz
                        ).isoformat(),
                    }
                )
                cursor = seg_end + 1e-6
                continue
            target = range_start if moon_lon < range_start else 360.0
            next_jd = self.transit_engine.find_angle_crossing(
                cursor, target, 1, self.transit_engine.get_moon_longitude
            )
            if next_jd <= cursor or next_jd >= jd_end:
                break
            end_jd = self.transit_engine.find_angle_crossing(
                next_jd, range_end, 1, self.transit_engine.get_moon_longitude
            )
            seg_end = min(end_jd, jd_end)
            windows.append(
                {
                    "start_jd": next_jd,
                    "end_jd": end_jd,
                    "start": self.sun_service._jd_to_datetime(next_jd, tz).isoformat(),
                    "end": self.sun_service._jd_to_datetime(end_jd, tz).isoformat(),
                    "visible_start_jd": max(next_jd, jd_start),
                    "visible_end_jd": seg_end,
                    "visible_start": self.sun_service._jd_to_datetime(
                        max(next_jd, jd_start), tz
                    ).isoformat(),
                    "visible_end": self.sun_service._jd_to_datetime(
                        seg_end, tz
                    ).isoformat(),
                }
            )
            cursor = seg_end + 1e-6
        return windows

    def _nakshatra_28_index_from_longitude(self, lon: float) -> int:
        norm = normalize(lon)
        bounds = self._nakshatra_28_boundaries()
        for i in range(28):
            if norm >= bounds[i] and norm < bounds[i + 1]:
                return i
        return 27

    def _next_nakshatra_28_boundary_after(self, lon: float) -> float:
        norm = normalize(lon)
        for b in self._nakshatra_28_boundaries():
            if b > norm + 1e-9:
                return b
        return 360.0

    def _nakshatra_28_boundaries(self) -> list[float]:
        return [
            0.0,
            13.333333333333334,
            26.666666666666668,
            40.0,
            53.333333333333336,
            66.66666666666667,
            80.0,
            93.33333333333334,
            106.66666666666667,
            120.0,
            133.33333333333334,
            146.66666666666669,
            160.0,
            173.33333333333334,
            186.66666666666669,
            200.0,
            213.33333333333334,
            226.66666666666669,
            240.0,
            253.33333333333334,
            266.6666666666667,
            276.6666666666667,
            280.8888888888889,
            293.33333333333337,
            306.6666666666667,
            320.0,
            333.33333333333337,
            346.6666666666667,
            360.0,
        ]

    def _nakshatra_28_name(self, idx: int) -> str:
        if idx == 21:
            return "Abhijit"
        m = {
            22: Nakshatra.Shravana,
            23: Nakshatra.Dhanishta,
            24: Nakshatra.Shatabhisha,
            25: Nakshatra.PurvaBhadrapada,
            26: Nakshatra.UttaraBhadrapada,
            27: Nakshatra.Revati,
        }
        return m[idx].get_name() if idx in m else Nakshatra(idx).get_name()
