import datetime
from typing import Any, Optional

from astrology.core import format_date_time


class GowriPanchangamCalculator:
    """
    Gowri Panchangam Calculator - Handles South Indian regional calculations.
    Ported 1:1 from PHP panchang-core.
    """

    WEEKDAY_PLANET_ORDER = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
    ]

    def calculate_gowri_panchangam(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        vara_idx: int,
    ) -> dict[str, Any]:
        day_duration = (int(sunset.timestamp()) - int(sunrise.timestamp())) / 8.0
        night_duration = (int(next_sunrise.timestamp()) - int(sunset.timestamp())) / 8.0

        day_rows = []
        labels_day = [
            [
                "Uthi",
                "Amirdha",
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Visham",
            ],
            [
                "Amirdha",
                "Visham",
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Uthi",
            ],
            [
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Uthi",
                "Visham",
                "Amirdha",
            ],
            [
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Visham",
                "Uthi",
                "Amirdha",
                "Rogam",
            ],
            [
                "Dhanam",
                "Sugam",
                "Soram",
                "Uthi",
                "Amirdha",
                "Visham",
                "Rogam",
                "Laabam",
            ],
            [
                "Sugam",
                "Soram",
                "Uthi",
                "Visham",
                "Amirdha",
                "Rogam",
                "Laabam",
                "Dhanam",
            ],
            [
                "Soram",
                "Uthi",
                "Visham",
                "Amirdha",
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
            ],
        ][vara_idx]

        gowri_labels_en = {
            "Amirdha": {"quality": "best", "is_auspicious": True},
            "Dhanam": {"quality": "wealth", "is_auspicious": True},
            "Uthi": {"quality": "good", "is_auspicious": True},
            "Laabam": {"quality": "gain", "is_auspicious": True},
            "Sugam": {"quality": "good", "is_auspicious": True},
            "Rogam": {"quality": "evil", "is_auspicious": False},
            "Soram": {"quality": "bad", "is_auspicious": False},
            "Visham": {"quality": "bad", "is_auspicious": False},
        }

        for idx, lbl in enumerate(labels_day):
            start = self._add_float_seconds(sunrise, idx * day_duration)
            day_rows.append(
                self._build_timed_row(
                    start,
                    day_duration,
                    {
                        "division": idx + 1,
                        "label": lbl,
                        "quality": gowri_labels_en[lbl]["quality"],
                        "is_auspicious": gowri_labels_en[lbl]["is_auspicious"],
                        "is_day": True,
                    },
                )
            )

        night_rows = []
        labels_night = [
            [
                "Dhanam",
                "Sugam",
                "Soram",
                "Visham",
                "Uthi",
                "Amirdha",
                "Rogam",
                "Laabam",
            ],
            [
                "Sugam",
                "Soram",
                "Uthi",
                "Amirdha",
                "Visham",
                "Rogam",
                "Laabam",
                "Dhanam",
            ],
            [
                "Soram",
                "Uthi",
                "Visham",
                "Amirdha",
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
            ],
            [
                "Uthi",
                "Amirdha",
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Visham",
            ],
            [
                "Amirdha",
                "Visham",
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Uthi",
            ],
            [
                "Rogam",
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Uthi",
                "Visham",
                "Amirdha",
            ],
            [
                "Laabam",
                "Dhanam",
                "Sugam",
                "Soram",
                "Uthi",
                "Visham",
                "Amirdha",
                "Soram",
            ],
        ][vara_idx]

        for idx, lbl in enumerate(labels_night):
            start = self._add_float_seconds(sunset, idx * night_duration)
            night_rows.append(
                self._build_timed_row(
                    start,
                    night_duration,
                    {
                        "division": idx + 1,
                        "label": lbl,
                        "quality": gowri_labels_en[lbl]["quality"],
                        "is_auspicious": gowri_labels_en[lbl]["is_auspicious"],
                        "is_day": False,
                    },
                )
            )

        return {
            "source": "Published Gowri/Pambu table convention",
            "day": day_rows,
            "night": night_rows,
            "auspicious_labels": ["Amirdha", "Dhanam", "Uthi", "Laabam", "Sugam"],
            "inauspicious_labels": ["Rogam", "Soram", "Visham"],
        }

    def calculate_kala_vela(
        self,
        sunrise: datetime.datetime,
        sunset: datetime.datetime,
        next_sunrise: datetime.datetime,
        vara_idx: int,
    ) -> dict[str, Any]:
        day_duration = (int(sunset.timestamp()) - int(sunrise.timestamp())) / 8.0
        night_duration = (int(next_sunrise.timestamp()) - int(sunset.timestamp())) / 8.0

        day_portions = []
        for i in range(8):
            start = self._add_float_seconds(sunrise, i * day_duration)
            planet = self.WEEKDAY_PLANET_ORDER[(vara_idx + i) % 7] if i < 7 else None
            day_portions.append(
                self._build_timed_row(
                    start,
                    day_duration,
                    {
                        "division": i + 1,
                        "planetary_lord": planet,
                        "is_optional_eighth_portion": i == 7,
                        "planetary_lord_en": planet,
                    },
                )
            )

        night_portions = []
        for i in range(8):
            start = self._add_float_seconds(sunset, i * night_duration)
            planet = (
                self.WEEKDAY_PLANET_ORDER[(vara_idx + 4 + i) % 7] if i < 7 else None
            )
            night_portions.append(
                self._build_timed_row(
                    start,
                    night_duration,
                    {
                        "division": i + 1,
                        "planetary_lord": planet,
                        "is_optional_eighth_portion": i == 7,
                        "planetary_lord_en": planet,
                    },
                )
            )

        return {
            "named_kala_velas": {
                "kala": self._extract_kala_vela_windows(
                    "Sun", day_portions, night_portions
                ),
                "mrityu": self._extract_kala_vela_windows(
                    "Mars", day_portions, night_portions
                ),
                "ardhaprahara": self._extract_kala_vela_windows(
                    "Mercury", day_portions, night_portions
                ),
                "yamaghantaka": self._extract_kala_vela_windows(
                    "Jupiter", day_portions, night_portions
                ),
                "gulika": self._extract_kala_vela_windows(
                    "Saturn", day_portions, night_portions
                ),
            },
            "day": day_portions,
            "night": night_portions,
        }

    def _extract_kala_vela_windows(
        self,
        planet: str,
        day_portions: list[dict[str, Any]],
        night_portions: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        matches = []
        for portion in day_portions + night_portions:
            if portion.get("planetary_lord_en") == planet:
                matches.append(
                    {
                        "division": portion["division"],
                        "start": portion["start"],
                        "end": portion["end"],
                        "start_iso": portion["start_iso"],
                        "end_iso": portion["end_iso"],
                    }
                )
        return matches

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
