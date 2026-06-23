import datetime
from typing import Any, Optional

from astrology.core import format_date_time, format_duration, format_time
from astrology.enums import Hora, Vara


class HoraCalculator:
    """
    Hora Calculator - Handles planetary hour divisions.
    Ported 1:1 from PHP panchang-core.
    """

    def calculate_hora(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        current: datetime.datetime,
        vara_idx: int,
    ) -> dict[str, Any]:
        seq = Hora.get_sequence(Vara(vara_idx))
        is_day = sunrise <= current < sunset

        if is_day:
            dur_total = int(sunset.timestamp()) - int(sunrise.timestamp())
            elapsed = int(current.timestamp()) - int(sunrise.timestamp())
            hora_dur = dur_total / 12.0
            hora_idx = min(11, int(elapsed // hora_dur))
            base_off = 0
        else:
            dur_total = int(next_sunrise.timestamp()) - int(sunset.timestamp())
            elapsed = int(current.timestamp()) - int(sunset.timestamp())
            hora_dur = dur_total / 12.0
            hora_idx = min(11, int(elapsed // hora_dur))
            base_off = 12

        current_hora = seq[(base_off + hora_idx) % 24]

        return {
            "hora_number": base_off + hora_idx + 1,
            "is_day_hora": is_day,
            "ruler": current_hora.get_name(),
            "hora_duration_seconds": int(round(hora_dur))
            if abs(hora_dur - round(hora_dur)) < 1e-9
            else hora_dur,
            "hora_duration_minutes": format_duration(hora_dur / 60.0),
        }

    def calculate_hora_table(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        vara_idx: int,
    ) -> list[dict[str, Any]]:
        seq = Hora.get_sequence(Vara(vara_idx))
        day_dur = (int(sunset.timestamp()) - int(sunrise.timestamp())) / 12.0
        night_dur = (int(next_sunrise.timestamp()) - int(sunset.timestamp())) / 12.0

        rows = []
        for i in range(24):
            is_day = i < 12
            dur = day_dur if is_day else night_dur
            start = (
                sunrise + datetime.timedelta(seconds=i * day_dur)
                if is_day
                else sunset + datetime.timedelta(seconds=(i - 12) * night_dur)
            )
            rows.append(
                self._build_row(
                    start,
                    dur,
                    {
                        "hora_number": i + 1,
                        "is_day_hora": is_day,
                        "ruler": seq[i].get_name(),
                    },
                )
            )
        return rows

    def _build_row(
        self, start: datetime.datetime, duration: float, payload: dict[str, Any]
    ) -> dict[str, Any]:
        end = start + datetime.timedelta(seconds=duration)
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
