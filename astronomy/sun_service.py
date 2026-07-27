import datetime
from typing import Any, Optional

import pytz

from astrology.core import normalize
from astronomy.jme_compat import (
    BIT_ASTRO_TWILIGHT,
    BIT_CIVIL_TWILIGHT,
    BIT_NAUTIC_TWILIGHT,
    CALC_ITRANSIT,
    CALC_MTRANSIT,
    CALC_RISE,
    CALC_SET,
    FLG_TRUE_POSITION,
    GREG_CAL,
    MOON,
    SUN,
    julday,
    revjul,
    rise_trans,
)


class SunService:
    """
    Sun Service - Handles high-precision sunrise, sunset, and solar events.
    Ported 1:1 from PHP panchang-core.
    """

    RISE_TRANS_FLAGS = FLG_TRUE_POSITION

    CACHE_MAX = 2000
    CACHE_TRIM_TO = 1000

    def __init__(self, jme_lib=None):
        self.jme = (
            jme_lib if jme_lib else __import__("astronomy.jme_compat", fromlist=[""])
        )
        self.sunrise_sunset_cache = {}
        self.moonrise_moonset_cache = {}

    def clear_caches(self) -> None:
        self.sunrise_sunset_cache = {}
        self.moonrise_moonset_cache = {}

    def _trim_cache(self, cache: dict) -> None:
        if len(cache) >= self.CACHE_MAX:
            items = list(cache.items())
            cache.clear()
            cache.update(items[-self.CACHE_TRIM_TO :])

    def get_sunrise_sunset(
        self, birth: dict[str, Any]
    ) -> tuple[datetime.datetime, datetime.datetime]:
        cache_key = self._date_location_cache_key(birth)
        if cache_key in self.sunrise_sunset_cache:
            return self.sunrise_sunset_cache[cache_key]
        jd = self._local_date_start_julian_day(birth)
        geo = [
            float(birth["longitude"]),
            float(birth["latitude"]),
            float(birth.get("altitude", birth.get("elevation", 0.0))),
        ]
        tz = birth["timezone"]
        res = (
            self._run_rise_transit(jd, geo, SUN, CALC_RISE, tz),
            self._run_rise_transit(jd, geo, SUN, CALC_SET, tz),
        )
        self._trim_cache(self.sunrise_sunset_cache)
        self.sunrise_sunset_cache[cache_key] = res
        return res

    def get_moonrise_moonset(
        self, birth: dict[str, Any]
    ) -> tuple[datetime.datetime | None, datetime.datetime | None]:
        cache_key = self._date_location_cache_key(birth)
        if cache_key in self.moonrise_moonset_cache:
            return self.moonrise_moonset_cache[cache_key]
        day_start = self._local_date_start(birth)
        jd = self._to_julian_day(day_start)
        geo = [
            float(birth["longitude"]),
            float(birth["latitude"]),
            float(birth.get("altitude", birth.get("elevation", 0.0))),
        ]
        moonrise = self._run_rise_transit(
            jd, geo, MOON, CALC_RISE, birth["timezone"], strict=False
        )
        if not moonrise or moonrise >= day_start + datetime.timedelta(days=1):
            return (None, None)
        moonset = self._run_rise_transit(
            self._to_julian_day(moonrise + datetime.timedelta(seconds=1)),
            geo,
            MOON,
            CALC_SET,
            birth["timezone"],
            strict=False,
        )
        res = (moonrise, moonset)
        self._trim_cache(self.moonrise_moonset_cache)
        self.moonrise_moonset_cache[cache_key] = res
        return res

    def get_solar_transits(self, birth: dict[str, Any]) -> dict[str, datetime.datetime]:
        jd = self._local_date_start_julian_day(birth)
        geo = [
            float(birth["longitude"]),
            float(birth["latitude"]),
            float(birth.get("altitude", birth.get("elevation", 0.0))),
        ]
        return {
            "solar_noon": self._run_rise_transit(
                jd, geo, SUN, CALC_MTRANSIT, birth["timezone"]
            ),
            "solar_midnight": self._run_rise_transit(
                jd, geo, SUN, CALC_ITRANSIT, birth["timezone"]
            ),
        }

    def get_twilight_times(
        self, birth: dict[str, Any]
    ) -> dict[str, dict[str, datetime.datetime]]:
        jd = self._local_date_start_julian_day(birth)
        geo = [
            float(birth["longitude"]),
            float(birth["latitude"]),
            float(birth.get("altitude", birth.get("elevation", 0.0))),
        ]
        return {
            "civil": {
                "dawn": self._run_rise_transit(
                    jd, geo, SUN, CALC_RISE | BIT_CIVIL_TWILIGHT, birth["timezone"]
                ),
                "dusk": self._run_rise_transit(
                    jd, geo, SUN, CALC_SET | BIT_CIVIL_TWILIGHT, birth["timezone"]
                ),
            },
            "nautical": {
                "dawn": self._run_rise_transit(
                    jd, geo, SUN, CALC_RISE | BIT_NAUTIC_TWILIGHT, birth["timezone"]
                ),
                "dusk": self._run_rise_transit(
                    jd, geo, SUN, CALC_SET | BIT_NAUTIC_TWILIGHT, birth["timezone"]
                ),
            },
            "astronomical": {
                "dawn": self._run_rise_transit(
                    jd, geo, SUN, CALC_RISE | BIT_ASTRO_TWILIGHT, birth["timezone"]
                ),
                "dusk": self._run_rise_transit(
                    jd, geo, SUN, CALC_SET | BIT_ASTRO_TWILIGHT, birth["timezone"]
                ),
            },
        }

    def get_birth_datetime(self, birth: dict[str, Any]) -> datetime.datetime:
        dt = datetime.datetime(
            int(birth["year"]),
            int(birth["month"]),
            int(birth["day"]),
            int(birth["hour"]),
            int(birth["minute"]),
            int(birth["second"]),
        )
        return pytz.timezone(birth["timezone"]).localize(dt)

    def is_day_birth(self, birth: dict[str, Any]) -> bool:
        sr, ss = self.get_sunrise_sunset(birth)
        return sr <= self.get_birth_datetime(birth) < ss

    def get_interval_and_start(
        self, birth: dict[str, Any]
    ) -> tuple[float, datetime.datetime, bool]:
        sr, ss = self.get_sunrise_sunset(birth)
        is_day = sr <= self.get_birth_datetime(birth) < ss
        if is_day:
            return (ss - sr).total_seconds(), sr, True
        next_sr, _ = self.get_sunrise_sunset(
            {
                **birth,
                "day": (self._local_date_start(birth) + datetime.timedelta(days=1)).day,
            }
        )
        return (next_sr - ss).total_seconds(), ss, False

    def jd_to_datetime_public(self, jd: float, tz: str) -> datetime.datetime:
        return self._jd_to_datetime(jd, tz)

    def to_julian_day(self, dt: datetime.datetime) -> float:
        return self._to_julian_day(dt)

    def _local_date_start_julian_day(self, b: dict[str, Any]) -> float:
        return self._to_julian_day(self._local_date_start(b))

    def _local_date_start(self, b: dict[str, Any]) -> datetime.datetime:
        return pytz.timezone(b["timezone"]).localize(
            datetime.datetime(int(b["year"]), int(b["month"]), int(b["day"]), 0, 0, 0)
        )

    def _to_julian_day(self, dt: datetime.datetime) -> float:
        u = dt.astimezone(pytz.UTC)
        h = u.hour + u.minute / 60.0 + (u.second + u.microsecond / 1e6) / 3600.0
        return self.jme.julday(u.year, u.month, u.day, h)

    def _run_rise_transit(
        self, jd, geo, body, flag, tz, strict=True
    ) -> datetime.datetime | None:
        ret, tret = self.jme.rise_trans(
            jd, body, flag, geo, 1013.25, 15.0, self.RISE_TRANS_FLAGS
        )
        if ret < 0:
            if not strict:
                return None
            raise RuntimeError(f"jme_rise_trans failed with code {ret}")
        return self._jd_to_datetime(tret[0], tz)

    def _jd_to_datetime(self, jd, tz) -> datetime.datetime:
        y, m, d, h, mi, s_dec = self.jme.jd_to_utc(jd)
        s = int(s_dec)
        micro = int((s_dec - int(s_dec)) * 1e6)
        return datetime.datetime(y, m, d, h, mi, s, micro, tzinfo=pytz.UTC).astimezone(
            pytz.timezone(tz)
        )

    def _date_location_cache_key(self, b: dict[str, Any]) -> str:
        return "|".join(
            [str(b.get(k, "")) for k in ["year", "month", "day", "timezone"]]
            + [f"{float(b.get(k, 0)):.6f}" for k in ["latitude", "longitude"]]
        )
