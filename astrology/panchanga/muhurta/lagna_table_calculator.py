import datetime
import math
from typing import Any, Optional

import pytz

from astrology.core import format_date_time, format_time, normalize
from astrology.enums import Rasi


class LagnaTableCalculator:
    """
    Lagna Table Calculator - Handles ascendant sign transitions.
    Ported 1:1 from PHP panchang-core.
    """

    def __init__(self, jme_lib):
        self.jme = jme_lib

    def calculate_lagna(
        self, current: datetime.datetime, ayanamsa_deg: float, lat: float, lon: float
    ) -> dict[str, Any]:
        jd = self._to_jd(current)
        _, ascmc = self.jme.houses(jd, lat, lon)
        nirayana = normalize(ascmc[0] - ayanamsa_deg)
        sign_idx = int(nirayana // 30.0) % 12
        return {
            "lagna_longitude_nirayana": nirayana,
            "lagna_longitude_sayana": normalize(ascmc[0]),
            "sign_index": sign_idx,
            "sign_name": Rasi(sign_idx).get_name(),
            "degree_in_sign": nirayana % 30.0,
            "ayanamsa_applied": ayanamsa_deg,
        }

    def calculate_lagna_table(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        ayanamsa_deg: float,
        lat: float,
        lon: float,
    ) -> list[dict[str, Any]]:
        jd_start, jd_sunset, jd_end = (
            self._to_jd(sunrise),
            self._to_jd(sunset),
            self._to_jd(next_sunrise),
        )
        tz, epsilon = sunrise.tzinfo, 1.0 / 86400.0
        active_sign = self._get_sign_idx(jd_start, lat, lon, ayanamsa_deg)
        curr_jd = self._find_prev_transition(
            jd_start, active_sign, lat, lon, ayanamsa_deg
        )
        lagnas = []
        for _ in range(16):
            if curr_jd >= jd_end:
                break
            next_jd, next_sign = self._find_next_transition(
                curr_jd + epsilon, active_sign, lat, lon, ayanamsa_deg
            )
            if next_jd > jd_start and curr_jd < jd_end:
                vs_jd, ve_jd = max(curr_jd, jd_start), min(next_jd, jd_end)

                def fmt_jd(jd):
                    dt = self._jd_to_datetime(jd, tz)
                    return format_time(dt), format_date_time(dt)

                s_t, s_iso = fmt_jd(curr_jd)
                e_t, e_iso = fmt_jd(next_jd)
                vs_t, vs_iso = fmt_jd(vs_jd)
                ve_t, ve_iso = fmt_jd(ve_jd)
                lagnas.append(
                    {
                        "lagna_number": active_sign + 1,
                        "sign_name": Rasi(active_sign).get_name(),
                        "sign_index": active_sign,
                        "start": s_t,
                        "start_iso": s_iso,
                        "start_jd": curr_jd,
                        "end": e_t,
                        "end_iso": e_iso,
                        "end_jd": next_jd,
                        "visible_start": vs_t,
                        "visible_start_iso": vs_iso,
                        "visible_start_jd": vs_jd,
                        "visible_end": ve_t,
                        "visible_end_iso": ve_iso,
                        "visible_end_jd": ve_jd,
                        "is_partial_start": curr_jd < jd_start,
                        "is_partial_end": next_jd > jd_end,
                        "duration_minutes": (next_jd - curr_jd) * 1440.0,
                        "visible_duration_minutes": (ve_jd - vs_jd) * 1440.0,
                        "is_day_lagna": vs_jd < jd_sunset,
                    }
                )
            curr_jd, active_sign = next_jd, next_sign
        return lagnas

    def _to_jd(self, dt: datetime.datetime) -> float:
        u = dt.astimezone(pytz.UTC)
        return self.jme.julday(
            u.year, u.month, u.day, u.hour + u.minute / 60.0 + u.second / 3600.0
        )

    def _jd_to_datetime(self, jd: float, tz) -> datetime.datetime:
        unix_timestamp = (jd - 2440587.5) * 86400.0
        seconds = math.floor(unix_timestamp)
        microseconds = int((unix_timestamp - seconds) * 1_000_000)
        return datetime.datetime.fromtimestamp(seconds, pytz.UTC).astimezone(
            tz
        ) + datetime.timedelta(microseconds=microseconds)

    def _get_asc(self, jd, lat, lon, ayan) -> float:
        return normalize(self.jme.houses(jd, lat, lon)[1][0] - ayan)

    def _get_sign_idx(self, jd, lat, lon, ayan) -> int:
        return int(self._get_asc(jd, lat, lon, ayan) // 30.0) % 12

    def _find_prev_transition(self, jd, curr_sign, lat, lon, ayan) -> float:
        step, high = 120.0 / 86400.0, jd
        low = jd - step
        for _ in range(720):
            if self._get_sign_idx(low, lat, lon, ayan) != curr_sign:
                return self._refine(low, high, curr_sign, lat, lon, ayan)
            high, low = low, low - step
        return jd

    def _find_next_transition(self, jd, curr_sign, lat, lon, ayan) -> tuple[float, int]:
        step, low = 120.0 / 86400.0, jd
        high = jd + step
        for _ in range(720):
            next_sign = self._get_sign_idx(high, lat, lon, ayan)
            if next_sign != curr_sign:
                return self._refine(low, high, next_sign, lat, lon, ayan), next_sign
            low, high = high, high + step
        return jd + 0.1, curr_sign

    def _refine(self, low, high, target_sign, lat, lon, ayan) -> float:
        target_angle = target_sign * 30.0
        for _ in range(70):
            mid = (low + high) / 2.0
            if normalize(self._get_asc(mid, lat, lon, ayan) - target_angle) < 180.0:
                high = mid
            else:
                low = mid
        return high
