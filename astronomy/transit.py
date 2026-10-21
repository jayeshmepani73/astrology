import math
from collections.abc import Callable
from typing import Optional

from astrology.core import normalize, signed_diff
from astronomy.jme_compat import SIDM_TRUE_CITRA

CROSSING_SETTLE_HALF_WIDTH_DAYS = 1.0e-5


def settle_angle_crossing(
    estimate: float, target_angle: float, angle_fn: Callable[[float], float]
) -> float:
    """Settle a crossing estimate onto the first double at which the angle reached the target.

    Searches started from different days stop their secant iterations at slightly
    different points; bisecting a fixed-width bracket down to adjacent doubles makes
    every caller land on the same instant for the same physical crossing.
    """
    low = estimate - CROSSING_SETTLE_HALF_WIDTH_DAYS
    high = estimate + CROSSING_SETTLE_HALF_WIDTH_DAYS
    low_before = signed_diff(angle_fn(low), target_angle) < 0.0
    high_before = signed_diff(angle_fn(high), target_angle) < 0.0
    if low_before == high_before:
        return estimate
    while True:
        mid = (low + high) / 2.0
        if mid <= low or mid >= high:
            break
        offset = signed_diff(angle_fn(mid), target_angle)
        if (offset < 0.0) == low_before and offset != 0.0:
            low = mid
        else:
            high = mid
    return high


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
        """Find a crossing with a bounded jump and bracketed secant/bisection."""
        cur_angle = angle_fn(jd0)
        f0 = signed_diff(cur_angle, target_angle)
        if f0 == 0.0:
            return jd0

        # Fast-forward starting point when crossing is far away in search direction.
        dist = (
            normalize(target_angle - cur_angle)
            if direction > 0
            else normalize(cur_angle - target_angle)
        )
        if dist == 0.0:
            dist = 360.0

        # Bound lunar motion at 15.5 deg/day. Estimate slower solar motion so
        # sign transitions do not require a quarter-day scan over many weeks.
        speed_bound = 15.5
        probe_angle = angle_fn(jd0 + direction * 0.25)
        estimated_rate = signed_diff(probe_angle, cur_angle) / (direction * 0.25)
        if 0.0 < estimated_rate < 10.0:
            speed_bound = max(0.25, estimated_rate * 1.35 + 0.05)
        safe_jump_days = max(0.0, (dist / speed_bound) * 0.75)
        jd1 = jd0 + (direction * safe_jump_days)
        f0 = signed_diff(angle_fn(jd1), target_angle)

        step = 0.25 * direction
        jd2 = jd1
        for _ in range(500):
            jd2 = jd1 + step
            f1 = signed_diff(angle_fn(jd2), target_angle)
            if f0 == 0.0:
                return settle_angle_crossing(jd1, target_angle, angle_fn)
            if abs(f1 - f0) < 180.0 and ((f0 < 0 and f1 > 0) or (f0 > 0 and f1 < 0)):
                break
            jd1, f0 = jd2, f1

        low, high = min(jd1, jd2), max(jd1, jd2)
        f_low = signed_diff(angle_fn(low), target_angle)
        f_high = signed_diff(angle_fn(high), target_angle)

        # Secant interpolation converges quickly for smooth longitude motion;
        # midpoint fallback keeps the bracket safe when progress stalls.
        for _ in range(20):
            width = high - low
            if width < 1e-6:
                break
            denominator = f_high - f_low
            mid = (
                (low + high) / 2.0
                if denominator == 0.0
                else low - f_low * width / denominator
            )
            margin = width * 0.05
            if mid <= low + margin or mid >= high - margin:
                mid = (low + high) / 2.0
            f_mid = signed_diff(angle_fn(mid), target_angle)
            if abs(f_mid) < 1e-6:
                return settle_angle_crossing(mid, target_angle, angle_fn)
            if (f_low < 0 and f_mid > 0) or (f_low > 0 and f_mid < 0):
                high, f_high = mid, f_mid
            else:
                low, f_low = mid, f_mid
        return settle_angle_crossing((low + high) / 2.0, target_angle, angle_fn)

    def calc_body_at_jd(self, jd: float, planet: int, flags: int) -> float:
        cache_key = f"{jd:.17g}|{planet}|{flags}"
        if cache_key in self.body_longitude_cache:
            return self.body_longitude_cache[cache_key]
        if (
            hasattr(self.jme, "get_sid_mode")
            and self.jme.get_sid_mode()[0] == SIDM_TRUE_CITRA
        ):
            res, _ = self.jme.calc_ut(jd, planet, flags)
        else:
            with self.jme.sidereal_mode(SIDM_TRUE_CITRA):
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

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL
        return normalize(
            self.calc_body_at_jd(jd, jme_lib.MOON, flags)
            - self.calc_body_at_jd(jd, jme_lib.SUN, flags)
        )

    def get_sun_longitude(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL
        return self.calc_body_at_jd(jd, jme_lib.SUN, flags)

    def get_tropical_sun_longitude(self, jd: float) -> float:
        """Tropical (non-sidereal) sun longitude — PHP getTropicalSunLongitude."""
        import astronomy.jme_compat as jme_lib

        return self.calc_body_at_jd(jd, jme_lib.SUN, jme_lib.FLG_JME)

    def get_moon_longitude(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL
        return self.calc_body_at_jd(jd, jme_lib.MOON, flags)

    def get_sun_moon_sum(self, jd: float) -> float:
        import astronomy.jme_compat as jme_lib

        flags = jme_lib.FLG_JME | jme_lib.FLG_SIDEREAL
        return normalize(
            self.calc_body_at_jd(jd, jme_lib.SUN, flags)
            + self.calc_body_at_jd(jd, jme_lib.MOON, flags)
        )
