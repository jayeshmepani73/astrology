import datetime
import math
from typing import Any, Optional

import pytz

from astrology.core import format_date_time, format_duration, format_time
from astrology.enums import Nakshatra


class InauspiciousPeriodsCalculator:
    """
    Inauspicious Periods Calculator - Handles Rahu Kaal, Gulika, Yamaganda, Varjyam, Amrita Kaal, Pradosha Kaal.
    Ported 1:1 from PHP panchang-core.
    """

    PERIOD_GHATIS = 4

    NAKSHATRA_AMRITA_VARJYAM_OFFSETS = {
        0: {"name": "Ashwini", "amrita": [42], "varjyam": [50]},
        1: {"name": "Bharani", "amrita": [48], "varjyam": [24]},
        2: {"name": "Krittika", "amrita": [54], "varjyam": [30]},
        3: {"name": "Rohini", "amrita": [52], "varjyam": [40]},
        4: {"name": "Mrigashirsha", "amrita": [38], "varjyam": [14]},
        5: {"name": "Ardra", "amrita": [35], "varjyam": [21]},
        6: {"name": "Punarvasu", "amrita": [54], "varjyam": [30]},
        7: {"name": "Pushya", "amrita": [44], "varjyam": [20]},
        8: {"name": "Ashlesha", "amrita": [56], "varjyam": [32]},
        9: {"name": "Magha", "amrita": [54], "varjyam": [30]},
        10: {"name": "Purva Phalguni", "amrita": [44], "varjyam": [20]},
        11: {"name": "Uttara Phalguni", "amrita": [42], "varjyam": [18]},
        12: {"name": "Hasta", "amrita": [45], "varjyam": [21]},
        13: {"name": "Chitra", "amrita": [44], "varjyam": [20]},
        14: {"name": "Swati", "amrita": [38], "varjyam": [14]},
        15: {"name": "Vishakha", "amrita": [38], "varjyam": [14]},
        16: {"name": "Anuradha", "amrita": [34], "varjyam": [10]},
        17: {"name": "Jyeshtha", "amrita": [38], "varjyam": [14]},
        18: {"name": "Mula", "amrita": [44], "varjyam": [20, 56]},
        19: {"name": "Purva Ashadha", "amrita": [48], "varjyam": [24]},
        20: {"name": "Uttara Ashadha", "amrita": [44], "varjyam": [20]},
        21: {"name": "Shravana", "amrita": [34], "varjyam": [10]},
        22: {"name": "Dhanishta", "amrita": [34], "varjyam": [10]},
        23: {"name": "Shatabhisha", "amrita": [42], "varjyam": [18]},
        24: {"name": "Purva Bhadrapada", "amrita": [40], "varjyam": [16]},
        25: {"name": "Uttara Bhadrapada", "amrita": [48], "varjyam": [24]},
        26: {"name": "Revati", "amrita": [54], "varjyam": [30]},
    }

    def calculate_bad_times(
        self, sunrise: datetime.datetime, sunset: datetime.datetime, vara_idx: int
    ) -> dict[str, Any]:
        day_dur = int(sunset.timestamp()) - int(sunrise.timestamp())
        part = day_dur / 8.0

        rahu_parts = {1: 2, 2: 7, 3: 5, 4: 6, 5: 4, 6: 3, 0: 8}
        gulika_parts = {1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1, 0: 7}
        yama_parts = {1: 4, 2: 3, 3: 2, 4: 1, 5: 7, 6: 6, 0: 5}

        def build_t(p_idx):
            s = self._add_float_seconds(sunrise, (p_idx - 1) * part)
            e = self._add_float_seconds(s, part)

            def display_iso(dt):
                display_dt = sunrise.replace(
                    hour=dt.hour, minute=dt.minute, second=dt.second
                )
                if display_dt < sunrise - datetime.timedelta(minutes=1):
                    display_dt += datetime.timedelta(days=1)
                return format_date_time(display_dt)

            return {
                "start": format_time(s),
                "end": format_time(e),
                "duration_min": format_duration(part / 60.0),
                "start_iso": display_iso(s),
                "end_iso": display_iso(e),
            }

        return {
            "Rahu Kaal": build_t(rahu_parts[vara_idx]),
            "Gulika": build_t(gulika_parts[vara_idx]),
            "Yamaganda": build_t(yama_parts[vara_idx]),
        }

    def _add_float_seconds(
        self, dt: datetime.datetime, seconds: float
    ) -> datetime.datetime:
        whole = math.floor(seconds)
        fraction = seconds - whole
        return dt + datetime.timedelta(
            seconds=whole, microseconds=int(fraction * 1_000_000)
        )

    def calculate_varjyam(
        self, nak_idx: int, nak_start_jd: float, nak_end_jd: float, tz: str
    ) -> dict[str, Any]:
        windows = self.calculate_nakshatra_period_windows(
            "varjyam", nak_idx, nak_start_jd, nak_end_jd, tz, nak_start_jd, nak_end_jd
        )
        return windows[0] if windows else {"is_available": False}

    def calculate_nakshatra_period_windows(
        self,
        type_str: str,
        nak_idx: int,
        nak_start_jd: float,
        nak_end_jd: float,
        tz: str,
        scope_start_jd: float,
        scope_end_jd: float,
        include_partial: bool = True,
    ) -> list[dict[str, Any]]:
        idx = ((nak_idx % 27) + 27) % 27
        config = self.NAKSHATRA_AMRITA_VARJYAM_OFFSETS[idx]
        offsets = config["amrita" if type_str == "amrita_kaal" else "varjyam"]

        windows = []
        for off in offsets:
            w = self._build_window(
                type_str,
                idx,
                nak_start_jd,
                nak_end_jd,
                off,
                tz,
                scope_start_jd,
                scope_end_jd,
                include_partial,
            )
            if w:
                windows.append(w)
        return windows

    def calculate_pradosha_kaal(
        self,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        tithi_num: int,
    ) -> dict[str, Any]:
        is_trayodashi = tithi_num == 13
        night_duration_seconds = int(next_sunrise.timestamp()) - int(sunset.timestamp())
        if night_duration_seconds <= 0:
            raise ValueError(
                "Next sunrise must be after sunset for Pradosha calculation."
            )

        night_muhurta_seconds = night_duration_seconds / 15.0
        duration = 3.0 * night_muhurta_seconds
        start = sunset
        end = self._add_float_seconds(sunset, duration)

        return {
            "name": "Pradosha Kaal",
            "pradosha_start": format_time(start),
            "pradosha_end": format_time(end),
            "pradosha_start_iso": format_date_time(start),
            "pradosha_end_iso": format_date_time(end),
            "duration_seconds": duration,
            "duration_muhurtas": 3.0,
            "night_muhurta_seconds": night_muhurta_seconds,
            "night_duration_seconds": night_duration_seconds,
            "calculation_basis": "dynamic_ratrimana_3_muhurta_from_local_sunset",
            "is_auspicious": is_trayodashi,
        }

    def _build_window(
        self,
        type_str: str,
        nak_idx: int,
        nak_start_jd: float,
        nak_end_jd: float,
        off_ghati: int,
        tz_str: str,
        scope_start_jd: float,
        scope_end_jd: float,
        include_partial: bool,
    ) -> dict[str, Any] | None:
        end_ghati = off_ghati + self.PERIOD_GHATIS
        if off_ghati < 0 or end_ghati > 60:
            raise ValueError(
                "Nakshatra period must lie within the 60 ghatis of its Nakshatra."
            )
        nak_dur = nak_end_jd - nak_start_jd
        per_dur = nak_dur * self.PERIOD_GHATIS / 60.0
        win_start = nak_start_jd + (nak_dur * off_ghati / 60.0)
        win_end = (
            nak_end_jd
            if end_ghati == 60
            else nak_start_jd + (nak_dur * end_ghati / 60.0)
        )

        if win_start >= scope_end_jd or win_end <= scope_start_jd:
            return None

        vis_start = max(win_start, scope_start_jd) if include_partial else win_start
        vis_end = min(win_end, scope_end_jd) if include_partial else win_end

        if not include_partial and (
            win_start < scope_start_jd or win_end > scope_end_jd
        ):
            return None
        if vis_end <= vis_start:
            return None

        def jd_to_dt(jd):
            unix = (jd - 2440587.5) * 86400.0
            return datetime.datetime.fromtimestamp(unix, pytz.UTC).astimezone(
                pytz.timezone(tz_str)
            )

        prefix = "amrita_kaal" if type_str == "amrita_kaal" else "varjyam"
        s_dt = jd_to_dt(win_start)
        e_dt = jd_to_dt(win_end)

        vis_s_dt = jd_to_dt(vis_start)
        vis_e_dt = jd_to_dt(vis_end)
        nak_s_dt = jd_to_dt(nak_start_jd)
        nak_e_dt = jd_to_dt(nak_end_jd)

        from astrology.core import format_date_time, format_duration, format_time

        return {
            f"{prefix}_start": format_time(s_dt),
            f"{prefix}_end": format_time(e_dt),
            f"{prefix}_start_iso": format_date_time(s_dt),
            f"{prefix}_end_iso": format_date_time(e_dt),
            "type": type_str,
            "duration_minutes": format_duration(per_dur * 1440.0),
            "duration_seconds_raw": per_dur * 86400.0,
            "duration_ghati": self.PERIOD_GHATIS,
            "offset_ghati": off_ghati,
            "nakshatra_start_jd": nak_start_jd,
            "nakshatra_end_jd": nak_end_jd,
            "nakshatra_start_iso": format_date_time(nak_s_dt),
            "nakshatra_end_iso": format_date_time(nak_e_dt),
            "nakshatra_duration_seconds_raw": nak_dur * 86400.0,
            "nakshatra_index": nak_idx,
            "nakshatra_name": Nakshatra(nak_idx).get_name(),
            "window_start_jd": win_start,
            "window_end_jd": win_end,
            "window_start_iso": format_date_time(s_dt),
            "window_end_iso": format_date_time(e_dt),
            "visible_start_jd": vis_start,
            "visible_end_jd": vis_end,
            "visible_start_iso": format_date_time(vis_s_dt),
            "visible_end_iso": format_date_time(vis_e_dt),
            "is_partial_start": vis_start > win_start,
            "is_partial_end": vis_end < win_end,
            "is_auspicious": type_str == "amrita_kaal",
        }
