import datetime
import math
from typing import Any

import pytz

from astrology.core import format_date_time, format_time
from astrology.enums import Vara


class PanchakaRahitaTableCalculator:
    PANCHAKA_DEFS = {
        1: {
            "name": "Mrityu Panchaka",
            "short_name": "Mrityu",
            "english": "Death",
            "severity": "critical",
            "has_dosha": True,
        },
        2: {
            "name": "Agni Panchaka",
            "short_name": "Agni",
            "english": "Fire",
            "severity": "high",
            "has_dosha": True,
        },
        3: {
            "name": "Shubha Panchaka",
            "short_name": "Shubha",
            "english": "Auspicious",
            "severity": "none",
            "has_dosha": False,
        },
        4: {
            "name": "Raja Panchaka",
            "short_name": "Raja",
            "english": "King",
            "severity": "medium",
            "has_dosha": True,
        },
        5: {
            "name": "Shubha Panchaka",
            "short_name": "Shubha",
            "english": "Auspicious",
            "severity": "none",
            "has_dosha": False,
        },
        6: {
            "name": "Chora Panchaka",
            "short_name": "Chora",
            "english": "Thief",
            "severity": "high",
            "has_dosha": True,
        },
        7: {
            "name": "Shubha Panchaka",
            "short_name": "Shubha",
            "english": "Auspicious",
            "severity": "none",
            "has_dosha": False,
        },
        8: {
            "name": "Roga Panchaka",
            "short_name": "Roga",
            "english": "Disease",
            "severity": "high",
            "has_dosha": True,
        },
        0: {
            "name": "Nish-Panchaka",
            "short_name": "Shubha",
            "english": "Flawless Auspicious",
            "severity": "none",
            "has_dosha": False,
        },
    }

    def calculate_panchaka_rahita_table(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        vara_idx: int,
        lagna_table: list[dict[str, Any]],
        tithi_intervals: list[dict[str, Any]],
        nakshatra_intervals: list[dict[str, Any]],
        tz: Any,
    ) -> list[dict[str, Any]]:
        jd_sunrise = self._datetime_to_jd(sunrise)
        jd_sunset = self._datetime_to_jd(sunset)
        jd_next_sunrise = self._datetime_to_jd(next_sunrise)

        if jd_next_sunrise <= jd_sunrise:
            return []

        vara_num = (vara_idx % 7) + 1  # 1=Sun... 7=Sat

        # 1. Collect all boundary points in [jd_sunrise, jd_next_sunrise]
        boundary_map = {}

        def add_point(jd: float):
            if jd_sunrise <= jd <= jd_next_sunrise:
                key = int(round(jd * 86400.0))
                boundary_map[key] = jd

        add_point(jd_sunrise)
        add_point(jd_next_sunrise)

        for lagna in lagna_table:
            s = float(lagna.get("visible_start_jd", lagna.get("start_jd", 0.0)))
            e = float(lagna.get("visible_end_jd", lagna.get("end_jd", 0.0)))
            add_point(s)
            add_point(e)

        for tithi in tithi_intervals:
            s = float(tithi.get("start_jd", 0.0))
            e = float(tithi.get("end_jd", 0.0))
            add_point(s)
            add_point(e)

        for nak in nakshatra_intervals:
            s = float(nak.get("start_jd", 0.0))
            e = float(nak.get("end_jd", 0.0))
            add_point(s)
            add_point(e)

        sorted_jds = sorted(boundary_map.values())
        if not sorted_jds:
            return []

        # Merge boundary points within 5 seconds
        merged_jds = [sorted_jds[0]]
        for i in range(1, len(sorted_jds)):
            curr = sorted_jds[i]
            prev = merged_jds[-1]
            if (curr - prev) * 86400.0 > 5.0:
                merged_jds.append(curr)

        if (jd_next_sunrise - merged_jds[-1]) * 86400.0 <= 5.0:
            merged_jds[-1] = jd_next_sunrise
        else:
            merged_jds.append(jd_next_sunrise)

        table = []
        for i in range(len(merged_jds) - 1):
            s_jd = merged_jds[i]
            e_jd = merged_jds[i + 1]
            mid_jd = (s_jd + e_jd) / 2.0

            # Find active Lagna
            active_lagna = None
            for lagna in lagna_table:
                l_s = float(lagna.get("visible_start_jd", lagna.get("start_jd", 0.0)))
                l_e = float(lagna.get("visible_end_jd", lagna.get("end_jd", 0.0)))
                if l_s <= mid_jd <= l_e:
                    active_lagna = lagna
                    break
            if active_lagna is None and lagna_table:
                active_lagna = lagna_table[0]

            # Find active Tithi
            active_tithi = None
            for tithi in tithi_intervals:
                t_s = float(tithi.get("start_jd", 0.0))
                t_e = float(tithi.get("end_jd", 0.0))
                if t_s <= mid_jd <= t_e:
                    active_tithi = tithi
                    break

            # Find active Nakshatra
            active_nak = None
            for nak in nakshatra_intervals:
                n_s = float(nak.get("start_jd", 0.0))
                n_e = float(nak.get("end_jd", 0.0))
                if n_s <= mid_jd <= n_e:
                    active_nak = nak
                    break

            tithi_num = int(active_tithi.get("index", 1)) if active_tithi else 1
            nak_idx = int(active_nak.get("index", 0)) if active_nak else 0
            nak_num = nak_idx + 1  # 1..27
            lagna_num = int(active_lagna.get("lagna_number", 1)) if active_lagna else 1

            total_sum = tithi_num + vara_num + nak_num + lagna_num
            remainder = total_sum % 9
            defn = self.PANCHAKA_DEFS.get(remainder, self.PANCHAKA_DEFS[0])
            has_dosha = defn["has_dosha"]
            is_auspicious = not has_dosha

            start_dt = self._jd_to_datetime(s_jd, tz)
            end_dt = self._jd_to_datetime(e_jd, tz)

            quality = "Auspicious" if is_auspicious else "Inauspicious"
            nature = quality.lower()

            table.append(
                {
                    "name": defn["name"],
                    "panchaka_name": defn["name"],
                    "short_name": defn["short_name"],
                    "english_name": defn["english"],
                    "type": nature,
                    "nature": nature,
                    "quality": quality,
                    "severity": defn["severity"],
                    "has_dosha": has_dosha,
                    "is_auspicious": is_auspicious,
                    "start": format_time(start_dt),
                    "end": format_time(end_dt),
                    "start_time": format_time(start_dt),
                    "end_time": format_time(end_dt),
                    "start_iso": format_date_time(start_dt),
                    "end_iso": format_date_time(end_dt),
                    "start_jd": s_jd,
                    "end_jd": e_jd,
                    "duration_minutes": (e_jd - s_jd) * 1440.0,
                    "is_day_period": mid_jd < jd_sunset,
                    "period": "Day" if mid_jd < jd_sunset else "Night",
                    "tithi": tithi_num,
                    "tithi_name": active_tithi.get("name", "") if active_tithi else "",
                    "nakshatra": nak_num,
                    "nakshatra_name": active_nak.get("name", "") if active_nak else "",
                    "lagna": lagna_num,
                    "lagna_name": active_lagna.get("sign_name", "")
                    if active_lagna
                    else "",
                    "vara": vara_num,
                    "vara_name": Vara(vara_idx % 7).get_name(),
                    "sum": total_sum,
                    "remainder": remainder,
                }
            )

        return table

    def _datetime_to_jd(self, dt: datetime.datetime) -> float:
        if dt.tzinfo is not None:
            dt_utc = dt.astimezone(pytz.UTC)
        else:
            dt_utc = dt
        ts = dt_utc.timestamp()
        return ts / 86400.0 + 2440587.5

    def _jd_to_datetime(self, jd: float, tz: Any) -> datetime.datetime:
        ts = (jd - 2440587.5) * 86400.0
        sec = math.floor(ts)
        usec = int(round((ts - sec) * 1_000_000))
        if usec >= 1_000_000:
            sec += 1
            usec -= 1_000_000
        dt = datetime.datetime.fromtimestamp(sec, pytz.UTC).replace(microsecond=usec)
        if isinstance(tz, str):
            tz = pytz.timezone(tz)
        return dt.astimezone(tz)
