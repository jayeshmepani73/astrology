import datetime
import math
from typing import Any, Optional

from astrology.core import format_date_time, format_duration, format_time
from astrology.enums import Muhurta


class DailyPeriodsCalculator:
    """
    Daily Periods Calculator - Handles Abhijit, Brahma, Dur, Nishita, Vijaya, Godhuli, Sandhya, Prahara.
    Ported 1:1 from PHP panchang-core.
    """

    def calculate_abhijit_muhurta(
        self, sunrise: datetime.datetime, sunset: datetime.datetime
    ) -> dict[str, Any]:
        day_seconds = int(sunset.timestamp()) - int(sunrise.timestamp())
        muhurta_duration = day_seconds / 15.0

        abhijit_start = sunrise + datetime.timedelta(seconds=7 * muhurta_duration)
        abhijit_end = abhijit_start + datetime.timedelta(seconds=muhurta_duration)
        daylight_midpoint = sunrise + datetime.timedelta(seconds=day_seconds / 2.0)

        return {
            "source": "Muhūrta Chintāmaṇi / Nārada Saṁhitā",
            "abhijit_start": format_time(abhijit_start),
            "abhijit_end": format_time(abhijit_end),
            "daylight_midpoint": format_time(daylight_midpoint),
            "muhurta_duration_minutes": format_duration(muhurta_duration / 60.0),
            "muhurta_number": "8th of 15 (Abhijit)",
            "abhijit_start_iso": format_date_time(abhijit_start),
            "abhijit_end_iso": format_date_time(abhijit_end),
            "daylight_midpoint_iso": format_date_time(daylight_midpoint),
        }

    def calculate_brahma_muhurta(
        self, previous_sunset: datetime.datetime, sunrise: datetime.datetime
    ) -> dict[str, Any]:
        fixed_muhurta_sec = 48.0 * 60.0
        fixed_start = sunrise - datetime.timedelta(seconds=int(fixed_muhurta_sec * 2))
        fixed_end = sunrise - datetime.timedelta(seconds=int(fixed_muhurta_sec))

        night_seconds = int(sunrise.timestamp()) - int(previous_sunset.timestamp())
        if night_seconds <= 0:
            raise ValueError(
                "Previous sunset must be before sunrise for Brahma Muhurta."
            )

        night_muhurta_sec = night_seconds / 15.0
        start = sunrise - datetime.timedelta(seconds=2.0 * night_muhurta_sec)
        end = sunrise - datetime.timedelta(seconds=1.0 * night_muhurta_sec)

        return {
            "source": "Night divided into 15 Muhurtas; Brahma Muhurta is the penultimate night Muhurta before sunrise",
            "calculation_convention": "dynamic_night_muhurta",
            "calculation_convention_label": "Dynamic night Muhurta convention",
            "previous_sunset_iso": format_date_time(previous_sunset),
            "sunrise_iso": format_date_time(sunrise),
            "brahma_muhurta_start": format_time(start),
            "brahma_muhurta_end": format_time(end),
            "duration_minutes": night_muhurta_sec / 60.0,
            "duration_seconds": night_muhurta_sec,
            "night_duration_seconds": night_seconds,
            "significance": "Most auspicious time for meditation, study, and spiritual practices. Sattvik period filled with purity, calmness, and clarity.",
            "brahma_muhurta_start_iso": format_date_time(start),
            "brahma_muhurta_end_iso": format_date_time(end),
            "fixed_48_minute_convention": {
                "calculation_convention": "fixed_48_minute_muhurta",
                "calculation_convention_label": "Fixed 48-minute Muhurta convention",
                "brahma_muhurta_start": format_time(fixed_start),
                "brahma_muhurta_end": format_time(fixed_end),
                "duration_minutes": 48,
                "duration_seconds": int(fixed_muhurta_sec),
                "brahma_muhurta_start_iso": format_date_time(fixed_start),
                "brahma_muhurta_end_iso": format_date_time(fixed_end),
            },
        }

    def calculate_muhurta_table(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
    ) -> list[dict[str, Any]]:
        rows = []
        day_dur = (int(sunset.timestamp()) - int(sunrise.timestamp())) / 15.0
        night_dur = (int(next_sunrise.timestamp()) - int(sunset.timestamp())) / 15.0

        day_sequence = Muhurta.get_day_sequence()
        night_sequence = Muhurta.get_night_sequence()

        for i in range(15):
            s = sunrise + datetime.timedelta(seconds=i * day_dur)
            muhurta = day_sequence[i]
            rows.append(
                self._build_row(
                    s,
                    day_dur,
                    {
                        "period": "Day",
                        "muhurta_number": i + 1,
                        "index": int(muhurta),
                        "name": muhurta.get_name(),
                        "quality": muhurta.get_base_quality(),
                        "is_auspicious": muhurta.is_base_auspicious(),
                    },
                )
            )

        for i in range(15):
            s = sunset + datetime.timedelta(seconds=i * night_dur)
            muhurta = night_sequence[i]
            rows.append(
                self._build_row(
                    s,
                    night_dur,
                    {
                        "period": "Night",
                        "muhurta_number": i + 1,
                        "index": int(muhurta),
                        "name": muhurta.get_name(),
                        "quality": muhurta.get_base_quality(),
                        "is_auspicious": muhurta.is_base_auspicious(),
                    },
                )
            )
        return rows

    def calculate_dur_muhurta(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        vara_idx: int,
    ) -> list[dict[str, Any]]:
        bad_indexes = set(Muhurta.get_weekday_dur_muhurta_indexes(vara_idx))
        full = self.calculate_muhurta_table(sunrise, sunset, next_sunrise)
        dur = []
        for row in full:
            if row.get("index") in bad_indexes:
                row["is_auspicious"] = False
                dur.append(row)
        return dur

    def calculate_nishita_muhurta(
        self, sunset: datetime.datetime, next_sunrise: datetime.datetime
    ) -> dict[str, Any]:
        night_dur = int(next_sunrise.timestamp()) - int(sunset.timestamp())
        muhurta_dur = night_dur / 15.0
        start = sunset + datetime.timedelta(seconds=7 * muhurta_dur)
        end = start + datetime.timedelta(seconds=muhurta_dur)
        mid = start + datetime.timedelta(seconds=muhurta_dur / 2.0)

        return {
            "source": "15-part night Muhurta model",
            "nishita_start": format_time(start),
            "nishita_end": format_time(end),
            "nishita_start_iso": format_date_time(start),
            "nishita_end_iso": format_date_time(end),
            "nishita_start_jd": self._to_jd(start),
            "nishita_end_jd": self._to_jd(end),
            "night_midpoint": format_time(mid),
            "night_midpoint_iso": format_date_time(mid),
            "muhurta_duration_minutes": format_duration(muhurta_dur / 60.0),
            "muhurta_number": "8th of 15 (Nishita)",
        }

    def calculate_vijaya_muhurta(
        self, sunrise: datetime.datetime, sunset: datetime.datetime
    ) -> dict[str, Any]:
        day_dur = int(sunset.timestamp()) - int(sunrise.timestamp())
        muhurta_dur = day_dur / 15.0
        start = sunrise + datetime.timedelta(seconds=10 * muhurta_dur)
        end = start + datetime.timedelta(seconds=muhurta_dur)
        return {
            "source": "30 Muhurta day division",
            "vijaya_start": format_time(start),
            "vijaya_end": format_time(end),
            "vijaya_start_iso": format_date_time(start),
            "vijaya_end_iso": format_date_time(end),
            "muhurta_duration_minutes": format_duration(muhurta_dur / 60.0),
            "muhurta_number": "11th of 15 (Vijaya)",
        }

    def calculate_godhuli_muhurta(
        self, sunset: datetime.datetime, next_sunrise: datetime.datetime
    ) -> dict[str, Any]:
        night_dur = int(next_sunrise.timestamp()) - int(sunset.timestamp())
        dur = night_dur / 30.0
        start = sunset
        end = start + datetime.timedelta(seconds=dur)
        return {
            "source": "Observed Panchang convention; tradition-dependent",
            "godhuli_start": format_time(start),
            "godhuli_end": format_time(end),
            "godhuli_start_iso": format_date_time(start),
            "godhuli_end_iso": format_date_time(end),
            "duration_minutes": format_duration(dur / 60.0),
        }

    def calculate_sandhya(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        solar_noon: datetime.datetime,
    ) -> dict[str, Any]:
        if sunset <= sunrise:
            raise ValueError("Sunset must be after sunrise for Sandhya calculation.")
        if next_sunrise <= sunset:
            raise ValueError(
                "Next sunrise must be after sunset for Sandhya calculation."
            )

        ghati_seconds = 24.0 * 60.0
        night_seconds = int(next_sunrise.timestamp()) - int(sunset.timestamp())
        dynamic_night_ghati_seconds = night_seconds / 30.0
        sandhya_ghatikas = 3.0
        sandhya_duration = sandhya_ghatikas * dynamic_night_ghati_seconds
        madhyahna_half = 1.5 * ghati_seconds

        def build_p(s, e):
            duration_seconds = int(e.timestamp()) - int(s.timestamp())
            return {
                "start": format_time(s),
                "end": format_time(e),
                "start_iso": format_date_time(s),
                "end_iso": format_date_time(e),
                "duration_seconds": duration_seconds,
                "duration_human": format_duration(duration_seconds / 60.0),
            }

        return {
            "source": "Published Panchang dynamic night-ghati Sandhya convention",
            "calculation_basis": "dynamic_ratrimana_30_ghati_sandhya",
            "fixed_ghati_minutes": 24.0,
            "dynamic_night_ghati_seconds": dynamic_night_ghati_seconds,
            "sandhya_ghatikas": sandhya_ghatikas,
            "pratah_sandhya": build_p(
                self._add_float_seconds(sunrise, -sandhya_duration),
                sunrise,
            ),
            "madhyahna_sandhya": build_p(
                solar_noon - datetime.timedelta(seconds=madhyahna_half),
                solar_noon + datetime.timedelta(seconds=madhyahna_half),
            ),
            "sayahna_sandhya": build_p(
                sunset,
                self._add_float_seconds(sunset, sandhya_duration),
            ),
        }

    def calculate_daylight_fivefold_division(
        self, sunrise: datetime.datetime, sunset: datetime.datetime
    ) -> list[dict[str, Any]]:
        return self._build_fivefold_division(
            sunrise,
            sunset,
            "day",
            ["Pratah", "Sangava", "Madhyahna", "Aparahna", "Sayahna"],
        )

    def calculate_nighttime_fivefold_division(
        self, sunset: datetime.datetime, next_sunrise: datetime.datetime
    ) -> list[dict[str, Any]]:
        return self._build_fivefold_division(
            sunset,
            next_sunrise,
            "night",
            ["Pradosha", "Ratri", "Nishitha", "Usha", "Arunodaya"],
            [3, 4, 1, 5, 2],
        )

    def calculate_ten_kala_division(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
    ) -> list[dict[str, Any]]:
        return [
            *self.calculate_daylight_fivefold_division(sunrise, sunset),
            *self.calculate_nighttime_fivefold_division(sunset, next_sunrise),
        ]

    def calculate_prahara(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
    ) -> list[dict[str, Any]]:
        day_dur = (int(sunset.timestamp()) - int(sunrise.timestamp())) / 4.0
        night_dur = (int(next_sunrise.timestamp()) - int(sunset.timestamp())) / 4.0
        day_names = [
            "Morning Watch",
            "Forenoon Watch",
            "Midday Watch",
            "Afternoon Watch",
        ]
        night_names = ["Dusk Watch", "Midnight Watch", "Late Night Watch", "Dawn Watch"]

        praharas = []
        for i in range(4):
            s = sunrise + datetime.timedelta(seconds=i * day_dur)
            praharas.append(
                self._build_row(
                    s,
                    day_dur,
                    {"period": "Day", "prahara_number": i + 1, "name": day_names[i]},
                )
            )
        for i in range(4):
            s = sunset + datetime.timedelta(seconds=i * night_dur)
            praharas.append(
                self._build_row(
                    s,
                    night_dur,
                    {
                        "period": "Night",
                        "prahara_number": i + 5,
                        "name": night_names[i],
                    },
                )
            )
        return praharas

    def _build_fivefold_division(
        self,
        start: datetime.datetime,
        end: datetime.datetime,
        period: str,
        names: list[str],
        muhurta_parts: list[int] | None = None,
    ) -> list[dict[str, Any]]:
        total_seconds = int(end.timestamp()) - int(start.timestamp())
        if muhurta_parts is None:
            muhurta_parts = [1] * len(names)
        if len(muhurta_parts) != len(names):
            raise ValueError("Muhurta part count must match fivefold names.")
        unit_duration = total_seconds / float(sum(muhurta_parts))
        rows = []
        offset = 0.0
        for index, name in enumerate(names):
            duration = unit_duration * muhurta_parts[index]
            division_start = self._add_float_seconds(start, offset)
            rows.append(
                self._build_row(
                    division_start,
                    duration,
                    {
                        "period": "Day" if period == "day" else "Night",
                        "period_key": period,
                        "name": name,
                        "name_key": name,
                        "division_number": index + 1,
                    },
                )
            )
            offset += duration
        return rows

    def _build_row(
        self, start: datetime.datetime, duration: float, payload: dict[str, Any]
    ) -> dict[str, Any]:
        end = self._add_float_seconds(start, duration)
        return {
            **payload,
            "start": format_time(start),
            "end": format_time(end),
            "start_iso": format_date_time(start),
            "end_iso": format_date_time(end),
            "duration_seconds": int(round(duration))
            if abs(duration - round(duration)) < 1e-9
            else duration,
        }

    def _add_float_seconds(
        self, dt: datetime.datetime, seconds: float
    ) -> datetime.datetime:
        whole = math.floor(seconds)
        fraction = seconds - whole
        return dt + datetime.timedelta(
            seconds=whole, microseconds=int(fraction * 1_000_000)
        )

    def _to_jd(self, dt: datetime.datetime) -> float:
        if dt.tzinfo is not None:
            dt = dt.astimezone(datetime.UTC)
        year = dt.year
        month = dt.month
        day = dt.day
        hour = (
            dt.hour
            + dt.minute / 60.0
            + dt.second / 3600.0
            + dt.microsecond / 3_600_000_000.0
        )
        if month <= 2:
            year -= 1
            month += 12
        a = year // 100
        b = 2 - a + (a // 4)
        return (
            int(365.25 * (year + 4716))
            + int(30.6001 * (month + 1))
            + day
            + b
            - 1524.5
            + hour / 24.0
        )
