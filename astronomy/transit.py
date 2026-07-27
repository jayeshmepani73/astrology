import math
from collections.abc import Callable
from typing import Optional

from astrology.core import normalize, signed_diff
from astronomy.jme_compat import SIDM_LAHIRI


class TransitEngine:
    """
    Transit Engine - Handles astronomical crossing and low-level math.
    Ported 1:1 from PHP panchang-core.
    """

    def __init__(
        self,
        jme,
        body_longitude_cache_max: int = 5000,
        body_longitude_cache_trim_to: int = 2500,
    ):
        self.jme = jme
        self.body_longitude_cache = {}
        self.cache_max = body_longitude_cache_max
        self.cache_trim_to = body_longitude_cache_trim_to

    def clear_cache(self) -> None:
        self.body_longitude_cache = {}

    def find_angle_crossing(
        self,
        jd0: float,
        target_angle: float,
        direction: int,
        angle_fn: Callable[[float], float],
    ) -> float:
        """Find exact Julian Day when an angle crosses a target value using binary search."""
        step = 0.25 * direction
        jd1, jd2 = jd0, jd0
        f0 = signed_diff(angle_fn(jd1), target_angle)

        for _ in range(500):
            jd2 = jd1 + step
            f1 = signed_diff(angle_fn(jd2), target_angle)
            if f0 == 0.0:
                return jd1
            if abs(f1 - f0) < 180.0 and ((f0 < 0 and f1 > 0) or (f0 > 0 and f1 < 0)):
                break
            jd1, f0 = jd2, f1

        low, high = min(jd1, jd2), max(jd1, jd2)
        f_low, f_high = (
            signed_diff(angle_fn(low), target_angle),
            signed_diff(angle_fn(high), target_angle),
        )

        for _ in range(80):
            mid = (low + high) / 2.0
            f_mid = signed_diff(angle_fn(mid), target_angle)
            if f_mid == 0.0:
                return mid
            if (f_low < 0 and f_mid > 0) or (f_low > 0 and f_mid < 0):
                high, f_high = mid, f_mid
            else:
                low, f_low = mid, f_mid
        return (low + high) / 2.0

    def calc_body_at_jd(self, jd: float, planet: int, flags: int) -> float:
        cache_key = f"{jd:.17g}|{planet}|{flags}"
        if cache_key in self.body_longitude_cache:
            return self.body_longitude_cache[cache_key]
        self.jme.set_sid_mode(SIDM_LAHIRI)
        res, _ = self.jme.calc_ut(jd, planet, flags)
        value = normalize(res[0])
        if len(self.body_longitude_cache) >= self.cache_max:
            # Keep the most recently inserted keys (insertion-ordered dict).
            items = list(self.body_longitude_cache.items())
            self.body_longitude_cache = dict(items[-self.cache_trim_to :])
        self.body_longitude_cache[cache_key] = value
        return value

    def get_moon_sun_angle(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        # NOTE: FLG_NO_ABERRATION compensates a JME JPL-mode quirk that otherwise
        # applies annual aberration twice (~20.5" Sun error).
        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL | jme_lib.FLG_NO_ABERRATION
        return normalize(
            self.calc_body_at_jd(jd, jme_lib.MOON, flags)
            - self.calc_body_at_jd(jd, jme_lib.SUN, flags)
        )

    def get_sun_longitude(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL | jme_lib.FLG_NO_ABERRATION
        return self.calc_body_at_jd(jd, jme_lib.SUN, flags)

    def get_tropical_sun_longitude(self, jd: float) -> float:
        """Tropical (non-sidereal) sun longitude — PHP getTropicalSunLongitude."""
        import astronomy.jme_compat as jme_lib

        return self.calc_body_at_jd(
            jd, jme_lib.SUN, jme_lib.FLG_JME | jme_lib.FLG_NO_ABERRATION
        )

    def get_moon_longitude(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL | jme_lib.FLG_NO_ABERRATION
        return self.calc_body_at_jd(jd, jme_lib.MOON, flags)

    def get_sun_moon_sum(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL | jme_lib.FLG_NO_ABERRATION
        return normalize(
            self.calc_body_at_jd(jd, jme_lib.SUN, flags)
            + self.calc_body_at_jd(jd, jme_lib.MOON, flags)
        )
