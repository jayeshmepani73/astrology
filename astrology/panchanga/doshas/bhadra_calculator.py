import math
from typing import Any, Optional

from astrology.panchanga.doshas.bhadra_engine import BhadraEngine
from astronomy.transit import TransitEngine


class BhadraCalculator:
    """
    Bhadra Calculator - Handles Vishti Karana period detection within a range.
    Ported 1:1 from PHP panchang-core.
    """

    def __init__(self, transit_engine: TransitEngine, bhadra_engine: BhadraEngine):
        self.transit_engine = transit_engine
        self.bhadra_engine = bhadra_engine

    def find_bhadra_periods(
        self,
        jd_start: float,
        jd_end: float,
        sunrise_tithi: int,
        paksha: str,
        jd_to_iso=None,
    ) -> list[dict[str, Any]]:
        vishti_karanas = [8, 15, 22, 29, 36, 43, 50, 57]
        bhadra_periods = []

        current_jd = jd_start
        while current_jd < jd_end:
            angle = self.transit_engine.get_moon_sun_angle(current_jd)
            karana_num = int(angle // 6.0) + 1

            if karana_num in vishti_karanas:
                v_start_angle = (karana_num - 1) * 6.0
                v_end_angle = karana_num * 6.0

                v_start_jd = self.transit_engine.find_angle_crossing(
                    current_jd,
                    v_start_angle,
                    -1,
                    lambda jd: self.transit_engine.get_moon_sun_angle(jd),
                )
                v_end_jd = self.transit_engine.find_angle_crossing(
                    current_jd,
                    v_end_angle,
                    1,
                    lambda jd: self.transit_engine.get_moon_sun_angle(jd),
                )

                actual_start = max(jd_start, v_start_jd)
                actual_end = min(jd_end, v_end_jd)

                if actual_start < actual_end:
                    moon_rasi = int(
                        self.transit_engine.get_moon_longitude(actual_start) // 30.0
                    )
                    bhadra_periods.append(
                        self.bhadra_engine.calculate_bhadra(
                            jd_start,
                            v_start_jd,
                            v_end_jd,
                            moon_rasi,
                            sunrise_tithi,
                            paksha,
                            jd_to_iso=jd_to_iso,
                        )
                    )

                current_jd = v_end_jd + 0.01
            else:
                next_karana_angle = math.ceil((angle + 0.0001) / 6.0) * 6.0
                next_karana_jd = self.transit_engine.find_angle_crossing(
                    current_jd,
                    next_karana_angle,
                    1,
                    lambda jd: self.transit_engine.get_moon_sun_angle(jd),
                )
                current_jd = next_karana_jd + 0.001

        return bhadra_periods
