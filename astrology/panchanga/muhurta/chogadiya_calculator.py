import datetime
from typing import Any

from astrology.core import format_date_time, format_duration
from astrology.enums import Choghadiya, Vara


class ChogadiyaCalculator:
    """
    Chogadiya Calculator - Handles 1/8th day divisions.
    Ported 1:1 from PHP panchang-core.
    """

    def calculate_chogadiya(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        current: datetime.datetime,
        vara_idx: int,
    ) -> dict[str, Any]:
        vara = Vara(vara_idx)
        is_day = sunrise <= current < sunset

        if is_day:
            duration_total = int(sunset.timestamp()) - int(sunrise.timestamp())
            elapsed = int(current.timestamp()) - int(sunrise.timestamp())
            mode = "Day"
        else:
            duration_total = int(next_sunrise.timestamp()) - int(sunset.timestamp())
            elapsed = int(current.timestamp()) - int(sunset.timestamp())
            mode = "Night"

        div_duration = duration_total / 8.0
        div_idx = int(elapsed // div_duration)
        if div_idx >= 8:
            div_idx = 7
        elif div_idx < 0:
            div_idx = 0

        pattern = (
            Choghadiya.get_day_sequence(vara)
            if is_day
            else Choghadiya.get_night_sequence(vara)
        )
        choghadiya = pattern[div_idx]

        return {
            "mode": mode,
            "division": div_idx + 1,
            "name": choghadiya.name,
            "is_auspicious": choghadiya.is_auspicious(),
            "division_duration_minutes": format_duration(div_duration / 60.0),
        }

    def calculate_chogadiya_table(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        vara_idx: int,
    ) -> list[dict[str, Any]]:
        vara = Vara(vara_idx)
        rows = []
        day_duration = (int(sunset.timestamp()) - int(sunrise.timestamp())) / 8.0
        night_duration = (int(next_sunrise.timestamp()) - int(sunset.timestamp())) / 8.0
        day_pattern = Choghadiya.get_day_sequence(vara)
        night_pattern = Choghadiya.get_night_sequence(vara)

        for i in range(8):
            start = self._add_float_seconds(sunrise, i * day_duration)
            choghadiya = day_pattern[i]
            rows.append(
                self._build_timed_row(
                    start,
                    day_duration,
                    {
                        "mode": "Day",
                        "division": i + 1,
                        "name": choghadiya.name,
                        "is_auspicious": choghadiya.is_auspicious(),
                    },
                )
            )

        for i in range(8):
            start = self._add_float_seconds(sunset, i * night_duration)
            choghadiya = night_pattern[i]
            rows.append(
                self._build_timed_row(
                    start,
                    night_duration,
                    {
                        "mode": "Night",
                        "division": i + 1,
                        "name": choghadiya.name,
                        "is_auspicious": choghadiya.is_auspicious(),
                    },
                )
            )

        return rows

    def _add_float_seconds(
        self, dt: datetime.datetime, seconds: float
    ) -> datetime.datetime:
        whole = int(seconds)
        fraction = seconds - whole
        return dt + datetime.timedelta(
            seconds=whole, microseconds=int(fraction * 1_000_000)
        )

    def _build_timed_row(
        self, start: datetime.datetime, duration: float, payload: dict[str, Any]
    ) -> dict[str, Any]:
        end = self._add_float_seconds(start, duration)
        return {
            **payload,
            "start": start.strftime("%I:%M:%S %p"),
            "end": end.strftime("%I:%M:%S %p"),
            "start_iso": format_date_time(start),
            "end_iso": format_date_time(end),
            "duration_seconds": duration,
        }
