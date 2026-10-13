import datetime
from typing import Any, Optional

import pytz

from astrology.core import minimal_angular_separation, normalize
from astronomy.jme_compat import (
    FLG_JME,
    FLG_SIDEREAL,
    FLG_SPEED,
    JUPITER,
    MARS,
    MEAN_NODE,
    MERCURY,
    MOON,
    SATURN,
    SIDM_TRUE_CITRA,
    SUN,
    TRUE_NODE,
    VENUS,
    calc_ut,
    get_ayanamsa_ut,
    houses,
    julday,
    set_sid_mode,
)


class AstronomyService:
    """
    Astronomy Service - Provides astronomical calculations using JME.
    Ported 1:1 from PHP panchang-core.
    """

    CACHE_MAX = 2000
    CACHE_TRIM_TO = 1000

    def __init__(self, jme_lib=None):
        self.jme = (
            jme_lib if jme_lib else __import__("astronomy.jme_compat", fromlist=[""])
        )
        self.julian_day_cache = {}
        self.planet_longitude_cache = {}
        self.planetary_state_cache = {}
        self.ascendant_cache = {}
        self.ayanamsa_cache = {}

    def clear_caches(self) -> None:
        self.julian_day_cache = {}
        self.planet_longitude_cache = {}
        self.planetary_state_cache = {}
        self.ascendant_cache = {}
        self.ayanamsa_cache = {}

    def _trim_cache(self, cache: dict) -> None:
        if len(cache) >= self.CACHE_MAX:
            items = list(cache.items())
            cache.clear()
            cache.update(items[-self.CACHE_TRIM_TO :])

    def to_julian_day_utc(self, birth: dict[str, Any]) -> float:
        cache_key = self._birth_cache_key(birth)
        if cache_key in self.julian_day_cache:
            return self.julian_day_cache[cache_key]
        local_dt = datetime.datetime(
            int(birth["year"]),
            int(birth["month"]),
            int(birth["day"]),
            int(birth["hour"]),
            int(birth["minute"]),
            int(birth["second"]),
        )
        tz = pytz.timezone(birth["timezone"])
        try:
            local_dt = tz.localize(local_dt)
        except ValueError:
            pass
        utc_dt = local_dt.astimezone(pytz.UTC)
        h = (
            utc_dt.hour
            + utc_dt.minute / 60.0
            + (utc_dt.second + utc_dt.microsecond / 1e6) / 3600.0
        )
        jd = self.jme.julday(utc_dt.year, utc_dt.month, utc_dt.day, h)
        self._trim_cache(self.julian_day_cache)
        self.julian_day_cache[cache_key] = jd
        return jd

    def set_ayanamsa(self, jd: float):
        self.jme.set_sid_mode(SIDM_TRUE_CITRA)

    def get_planets(self, birth: dict[str, Any]) -> dict[str, float]:
        cache_key = self._birth_cache_key(birth)
        if cache_key in self.planet_longitude_cache:
            return self.planet_longitude_cache[cache_key]
        jd = self.to_julian_day_utc(birth)
        self.set_ayanamsa(jd)
        flags = FLG_JME | FLG_SIDEREAL
        m = {
            "Sun": SUN,
            "Moon": MOON,
            "Mars": MARS,
            "Mercury": MERCURY,
            "Jupiter": JUPITER,
            "Venus": VENUS,
            "Saturn": SATURN,
            "Rahu": MEAN_NODE,
        }
        out = {
            name: normalize(self.jme.calc_ut(jd, pid, flags)[0][0])
            for name, pid in m.items()
        }
        out["Ketu"] = normalize(out["Rahu"] + 180.0)
        self._trim_cache(self.planet_longitude_cache)
        self.planet_longitude_cache[cache_key] = out
        return out

    def get_planetary_states(
        self,
        birth: dict[str, Any],
        node_mode: str = "mean",
        station_tolerance: float = 1e-6,
    ) -> dict[str, dict[str, Any]]:
        cache_key = f"{self._birth_cache_key(birth)}|node={node_mode.upper()}|tol={station_tolerance:.12g}"
        if cache_key in self.planetary_state_cache:
            return self.planetary_state_cache[cache_key]
        jd = self.to_julian_day_utc(birth)
        self.set_ayanamsa(jd)
        flags = FLG_JME | FLG_SIDEREAL | FLG_SPEED
        r_id = TRUE_NODE if node_mode.upper() == "TRUE" else MEAN_NODE
        m = {
            "Sun": SUN,
            "Moon": MOON,
            "Mars": MARS,
            "Mercury": MERCURY,
            "Jupiter": JUPITER,
            "Venus": VENUS,
            "Saturn": SATURN,
            "Rahu": r_id,
        }
        sun_lon = normalize(self.jme.calc_ut(jd, SUN, flags)[0][0])
        from astrology.constants import COMBUSTION_ORBS, COMBUSTION_ORBS_RETRO

        states = {}
        for name, pid in m.items():
            res, _ = self.jme.calc_ut(jd, pid, flags)
            lon, speed = normalize(res[0]), float(res[3])
            is_retro = (
                False
                if name == "Moon"
                else (
                    True
                    if name == "Rahu" and node_mode.upper() == "MEAN"
                    else speed < 0.0
                )
            )
            sep = minimal_angular_separation(lon, sun_lon)
            orb = (
                (
                    COMBUSTION_ORBS_RETRO[name]
                    if is_retro and name in COMBUSTION_ORBS_RETRO
                    else COMBUSTION_ORBS.get(name)
                )
                if name != "Sun"
                else None
            )
            is_combust = False
            if name not in ["Sun", "Rahu"] and orb:
                is_combust = (
                    not (name in ["Mars", "Jupiter", "Saturn"] and is_retro)
                    and sep <= orb
                )
            states[name] = {
                "lon": lon,
                "speed_deg_per_day": speed,
                "is_retrograde": is_retro,
                "is_stationary": abs(speed) <= station_tolerance,
                "is_combust": is_combust,
                "separation_from_sun": sep,
                "orb_used": orb,
            }
        states["Ketu"] = {
            "lon": normalize(states["Rahu"]["lon"] + 180.0),
            "speed_deg_per_day": states["Rahu"]["speed_deg_per_day"],
            "is_retrograde": states["Rahu"]["is_retrograde"],
            "is_stationary": states["Rahu"]["is_stationary"],
            "is_combust": False,
            "separation_from_sun": minimal_angular_separation(
                normalize(states["Rahu"]["lon"] + 180.0), sun_lon
            ),
            "orb_used": None,
        }
        self._trim_cache(self.planetary_state_cache)
        self.planetary_state_cache[cache_key] = states
        return states

    def get_ascendant(self, birth: dict[str, Any]) -> float:
        cache_key = self._birth_cache_key(birth)
        if cache_key in self.ascendant_cache:
            return self.ascendant_cache[cache_key]
        jd = self.to_julian_day_utc(birth)
        self.set_ayanamsa(jd)
        ayan = self.get_ayanamsa(jd)
        _, ascmc = self.jme.houses(
            jd, float(birth["latitude"]), float(birth["longitude"])
        )
        asc = normalize(ascmc[0] - ayan)
        self._trim_cache(self.ascendant_cache)
        self.ascendant_cache[cache_key] = asc
        return asc

    def get_ayanamsa(self, jd: float) -> float:
        self.set_ayanamsa(jd)
        cache_key = f"{jd:.17g}"
        if cache_key in self.ayanamsa_cache:
            return self.ayanamsa_cache[cache_key]
        ayan = self.jme.get_ayanamsa_ut(jd, self.jme.SIDM_TRUE_CITRA)
        self._trim_cache(self.ayanamsa_cache)
        self.ayanamsa_cache[cache_key] = ayan
        return ayan

    def _birth_cache_key(self, b: dict[str, Any]) -> str:
        return "|".join(
            [
                str(b.get(k, ""))
                for k in [
                    "year",
                    "month",
                    "day",
                    "hour",
                    "minute",
                    "second",
                    "timezone",
                ]
            ]
            + [f"{float(b.get(k, 0)):.12f}" for k in ["latitude", "longitude"]]
        )
