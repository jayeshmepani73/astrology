import datetime
import math
from typing import Any, Optional

import pytz

from astrology.core import format_date_time, normalize
from astronomy.jme_compat import (
    CALC_HIGH_PRECISION,
    CALENDAR_GREGORIAN,
    ECLIPSE_LUNAR_PARTIAL,
    ECLIPSE_LUNAR_TOTAL,
    ECLIPSE_SOLAR_ANNULAR,
    ECLIPSE_SOLAR_HYBRID,
    ECLIPSE_SOLAR_TOTAL,
    ECLIPSE_VISIBLE,
    OK,
    ffi,
    julday,
    lun_eclipse_how,
    lun_eclipse_when,
    lun_eclipse_when_loc,
    sol_eclipse_how,
    sol_eclipse_when_glob,
    sol_eclipse_when_loc,
)
from astronomy.sun_service import SunService


class EclipseService:
    """
    Eclipse Service - Handles solar and lunar eclipse calculations.
    Ported 1:1 from PHP panchang-core.
    """

    NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE = 1.0 / 16.0
    NIRNAY_SOLAR_ECLIPSE_MINIMUM_MAGNITUDE = 1.0 / 12.0
    # Half a ghati (12 minutes) as a fraction of a day; equal counts as valid.
    NIRNAY_MINIMUM_VISIBLE_DURATION_DAYS = 12.0 / 1440.0
    ECLIPSE_LUNAR_PENUMBRAL = int(
        getattr(ffi, "JME_ECLIPSE_LUNAR_PENUMBRAL", ffi.JME_ECLIPSE_PENUMBRAL_BEGIN)
    )
    MAX_SEARCH_ITERATIONS = 2000

    # English texts from panchang-core src/Core/Localization.php ('String' en
    # dictionary and its en overrides).
    STRINGS = {
        "ritually_applicable_visible_umbral": (
            "Ritually applicable: local umbral phase meets magnitude and half-ghati "
            "duration floors."
        ),
        "penumbral_not_ritually_observed": (
            "Penumbral (mandya) eclipse is not ritually observed."
        ),
        "eclipse_not_visible_at_location": "Eclipse not visible at location",
        "angulalp_below_ritual_magnitude": (
            "Angulalp: magnitude below ritual minimum (lunar 1/16, solar 1/12)."
        ),
        "visible_duration_below_half_ghati": (
            "Local visible duration is less than half a ghati (12 minutes)."
        ),
        "literally_visible_geometric_above_horizon": (
            "Local umbral phase while the body is geometrically above the local "
            "horizon (potential unaided-eye visibility; weather/twilight not "
            "modelled). Separate from sparsha/madhya/moksha."
        ),
        "ritual_sparsha": (
            "Sparsha: umbral/partial contact begins. Vedh/sutak is counted from "
            "this. No snana or fresh food yet."
        ),
        "ritual_madhya": "Madhya (grahan madhya): mid-eclipse / maximum covering.",
        "ritual_moksha": (
            "Moksha: umbral/partial release. After this, bathe and take fresh food "
            "(grastasta may delay food further)."
        ),
        "ritual_standard_sutak": (
            "Standard sutak: from N prahars before sparsha until moksha."
        ),
        "ritual_relaxed_sutak": (
            "Relaxed sutak (children, elderly, sick): from 1 prahar before sparsha "
            "until moksha."
        ),
        "snana_homa_and_food_after_moksha": (
            "Sutak end is moksha: snana/homa and food resume after moksha."
        ),
        "snana_homa_after_moksha_food_after_next_moonrise": (
            "Sutak end is moksha for snana/homa only; food remains prohibited until "
            "the next local moonrise."
        ),
        "snana_homa_after_next_sunrise_food_after_pure_sun": (
            "Sutak end is moksha for timing reference; for grastasta, snana and "
            "food wait until next sunrise with pure sun darshan."
        ),
        "standard_sutak": "standard Sutak",
        "sutak_for_children_elderly_sick": "Sutak for children, elderly, and the sick",
        "punya_while_eclipse_visible": (
            "Punya kaal lasts while the eclipse is locally visible."
        ),
        "punya_not_before_grast_udaya": (
            "On grastodaya, punya does not begin before rise; it runs from local "
            "visibility start to end."
        ),
        "not_applicable": "Not applicable",
        "ordinary_visible_eclipse": "Ordinary visible eclipse",
        "grast_ast": "Grastasta (setting while eclipsed)",
        "grast_uday": "Grastodaya (rising while eclipsed)",
        "grast_uday_and_grast_ast": "Grastodaya and Grastasta",
        "snana_after_moksha_then_fresh_food": (
            "After eclipse release, bathe and take fresh food."
        ),
        "see_pure_sun_disc_after_moksha_then_eat": (
            "After eclipse release, bathe and eat only after seeing the pure sun disc."
        ),
        "after_next_sunrise_bathe_see_pure_sun_disc_then_eat": (
            "After next sunrise, bathe and eat only after seeing the pure sun disc."
        ),
        "after_moonrise_again_then_eat": "Eat only after the moon rises again.",
    }

    # English texts of panchang-core Localization 'EclipseInstructions'.
    ECLIPSE_INSTRUCTIONS = {
        "lunar_grastodaya": (
            "Lunar Grastodaya: vedha is 4 prahars before sparsha (not moonrise). "
            "Do not eat on the previous day. Snana after moksha."
        ),
        "solar_grastodaya": (
            "Solar Grastodaya: stop food from the previous night. After moksha, "
            "bathe and eat only after seeing the pure sun disc."
        ),
        "lunar_grastasta": (
            "Lunar Grastasta: do not eat that night (and until next moonrise). "
            "Know moksha from jyotish; snana/homa after moksha; eat only after the "
            "moon rises again."
        ),
        "solar_grastasta": (
            "Solar Grastasta: do not eat that day or following night. Next day "
            "after sunrise, bathe, see the pure sun disc, then eat."
        ),
        "ordinary_visible": (
            "Ordinary visible eclipse: solar vedha 4 prahars before sparsha prahar; "
            "lunar vedha 3 prahars (4 if grastodaya). Children/elderly/sick: 1 "
            "prahar."
        ),
        "not_applicable": (
            "No religious duties: not visible here, penumbral only, angulalp "
            "(below magnitude floor), or visible duration under half-ghati "
            "(12 minutes)."
        ),
    }

    def __init__(self, jme_lib=None, sun_service: SunService | None = None):
        self.jme = (
            jme_lib if jme_lib else __import__("astronomy.jme_compat", fromlist=[""])
        )
        self.sun_service = sun_service if sun_service else SunService(self.jme)

    def get_eclipses_for_year(
        self, year: int, lat: float, lon: float, tz: str
    ) -> list[dict[str, Any]]:
        cache_key = f"{year}|{lat:.6f}|{lon:.6f}|{tz}"
        if not hasattr(self, "_year_cache"):
            self._year_cache = {}
        if cache_key in self._year_cache:
            return self._year_cache[cache_key]
        start = self.jme.julday(year, 1, 1, 0.0)
        end = self.jme.julday(year + 1, 1, 1, 0.0)
        events = self._get_eclipses_for_jd_range(start, end, lat, lon, tz)
        self._year_cache[cache_key] = events
        return events

    def get_eclipses_for_date_range(
        self,
        start: datetime.datetime,
        end_exclusive: datetime.datetime,
        lat: float,
        lon: float,
        tz: str,
    ) -> list[dict[str, Any]]:
        """Eclipses whose maximum lies in [start, end_exclusive) (aware datetimes)."""
        return self._get_eclipses_for_jd_range(
            self._datetime_to_jd(start),
            self._datetime_to_jd(end_exclusive),
            lat,
            lon,
            tz,
        )

    def _get_eclipses_for_jd_range(
        self, start: float, end: float, lat: float, lon: float, tz: str
    ) -> list[dict[str, Any]]:
        if end <= start:
            return []
        events, seen = [], {}
        for series in ["lunar", "solar"]:
            cursor = start - 1e-6
            iteration = 0
            while cursor < end and iteration < self.MAX_SEARCH_ITERATIONS:
                iteration += 1
                pick = (
                    self.next_lunar_eclipse(cursor, lat, lon, tz)
                    if series == "lunar"
                    else self.next_solar_eclipse(cursor, lat, lon, tz)
                )
                if not pick:
                    cursor += 1.0
                    continue
                if pick.get("jd", end + 1.0) >= end:
                    break
                if pick.get("jd", 0.0) <= cursor:
                    cursor += 1.0
                    continue
                hash_key = f"{pick['type'].lower()}:{pick['jd']:.6f}"
                if hash_key not in seen:
                    events.append(pick)
                    seen[hash_key] = True
                cursor = pick["jd"] + 25.0
        events.sort(key=lambda x: x["jd"])
        return events

    def next_lunar_eclipse(
        self, start_jd: float, lat: float, lon: float, tz: str
    ) -> dict[str, Any] | None:
        ret_flag, tret, _ = self.jme.lun_eclipse_when(
            start_jd, CALC_HIGH_PRECISION, False
        )
        if ret_flag <= 0 or tret[0] <= start_jd:
            return None
        return self._build_lunar_event(tret, ret_flag, lat, lon, tz)

    def next_solar_eclipse(
        self, start_jd: float, lat: float, lon: float, tz: str
    ) -> dict[str, Any] | None:
        ret_flag, tret, _ = self.jme.sol_eclipse_when_glob(
            start_jd, CALC_HIGH_PRECISION, 0, False
        )
        if ret_flag <= 0 or tret[0] <= start_jd:
            return None
        return self._build_solar_event(tret, ret_flag, lat, lon, tz)

    def _build_lunar_event(self, global_tret, ret_flag, lat, lon, tz) -> dict[str, Any]:
        geo = [lon, lat, 0.0]
        jd_max = global_tret[0]
        ret_how, attr, _ = self.jme.lun_eclipse_how(jd_max, CALC_HIGH_PRECISION, geo)
        ret_loc, tret_loc, attr_loc, _ = self.jme.lun_eclipse_when_loc(
            jd_max - 1.0, CALC_HIGH_PRECISION, geo, False
        )
        same = ret_loc > 0 and tret_loc[0] > 0 and abs(tret_loc[0] - jd_max) < 0.5

        global_contacts = {
            "penumbral_begin_jd": self._positive_or_none(global_tret[2]),
            "partial_begin_jd": self._positive_or_none(global_tret[4]),
            "total_begin_jd": self._positive_or_none(global_tret[6]),
            "maximum_jd": jd_max,
            "total_end_jd": self._positive_or_none(global_tret[7]),
            "partial_end_jd": self._positive_or_none(global_tret[5]),
            "penumbral_end_jd": self._positive_or_none(global_tret[3]),
        }
        local_contacts = {
            "penumbral_begin_jd": self._positive_or_none(tret_loc[2]) if same else None,
            "partial_begin_jd": self._positive_or_none(tret_loc[4]) if same else None,
            "total_begin_jd": self._positive_or_none(tret_loc[6]) if same else None,
            "total_end_jd": self._positive_or_none(tret_loc[7]) if same else None,
            "partial_end_jd": self._positive_or_none(tret_loc[5]) if same else None,
            "penumbral_end_jd": self._positive_or_none(tret_loc[3]) if same else None,
        }
        visibility_start_jd = (
            float(tret_loc[8]) if same and tret_loc[8] > 0 else None
        )
        visibility_end_jd = float(tret_loc[9]) if same and tret_loc[9] > 0 else None

        # Astronomical umbral phase uses global contacts (local partial end can be
        # truncated at moonset).
        astronomical_partial_begin_jd = global_contacts["partial_begin_jd"]
        astronomical_partial_end_jd = global_contacts["partial_end_jd"]
        astronomical_moksha_jd = astronomical_partial_end_jd

        has_lp = (
            local_contacts["partial_begin_jd"] is not None
            and local_contacts["partial_end_jd"] is not None
            and local_contacts["partial_end_jd"] > local_contacts["partial_begin_jd"]
        )
        has_lt = (
            local_contacts["total_begin_jd"] is not None
            and local_contacts["total_end_jd"] is not None
            and local_contacts["total_end_jd"] > local_contacts["total_begin_jd"]
        )

        global_type = self._lunar_type_from_code(ret_flag)
        local_type = None
        if has_lt:
            local_type = "Total"
        elif has_lp:
            local_type = "Partial"
        elif same and visibility_start_jd is not None and visibility_end_jd is not None:
            local_type = "Penumbral"

        dt = self.sun_service._jd_to_datetime(jd_max, tz)
        has_ritual_phase = has_lp or has_lt
        has_native_visibility = (
            visibility_start_jd is not None
            and visibility_end_jd is not None
            and visibility_end_jd > visibility_start_jd
        )
        # attr_loc[8] is the visibility enum; only meaningful for the same event.
        jme_visibility_flag = same and int(attr_loc[8]) == ECLIPSE_VISIBLE
        astro_visible = same and (
            jme_visibility_flag or has_native_visibility or has_ritual_phase
        )
        meets_ritual_magnitude = (
            float(attr[0]) >= self.NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE
        )
        sun_horizon = self._resolve_lunar_horizon_events_near(
            astronomical_partial_begin_jd
            if astronomical_partial_begin_jd is not None
            else jd_max,
            astronomical_partial_end_jd
            if astronomical_partial_end_jd is not None
            else jd_max,
            lat,
            lon,
            tz,
        )
        sun_horizon_wide = self._resolve_lunar_horizon_events_near(
            (
                astronomical_partial_begin_jd
                if astronomical_partial_begin_jd is not None
                else jd_max
            )
            - 0.5,
            (
                astronomical_partial_end_jd
                if astronomical_partial_end_jd is not None
                else jd_max
            )
            + 0.5,
            lat,
            lon,
            tz,
        )
        ritual_moonrise_jd = self._resolve_ritual_lunar_horizon_jd(
            astronomical_partial_begin_jd,
            astronomical_partial_end_jd,
            visibility_start_jd,
            self._coalesce(sun_horizon["moonrise_jd"], sun_horizon_wide["moonrise_jd"]),
        )
        ritual_moonset_jd = self._resolve_ritual_lunar_horizon_jd(
            astronomical_partial_begin_jd,
            astronomical_partial_end_jd,
            visibility_end_jd,
            self._coalesce(sun_horizon["moonset_jd"], sun_horizon_wide["moonset_jd"]),
        )
        ritual_start = self._max_jd(
            astronomical_partial_begin_jd,
            self._coalesce(ritual_moonrise_jd, visibility_start_jd),
        )
        ritual_end = self._min_jd(
            astronomical_partial_end_jd,
            self._coalesce(ritual_moonset_jd, visibility_end_jd),
        )
        has_valid_ritual_intersection = (
            ritual_start is not None
            and ritual_end is not None
            and ritual_end > ritual_start
        )
        if not has_valid_ritual_intersection:
            ritual_start = None
            ritual_end = None
        visible_duration = (
            (ritual_end - ritual_start) if has_valid_ritual_intersection else 0.0
        )
        meets_duration_threshold = (
            visible_duration >= self.NIRNAY_MINIMUM_VISIBLE_DURATION_DAYS
        )
        # Sequential enum codes: equality with the penumbral code, never bit flags.
        is_penumbral_only = int(ret_how) == self.ECLIPSE_LUNAR_PENUMBRAL
        is_visible = (
            same
            and astro_visible
            and has_ritual_phase
            and has_valid_ritual_intersection
            and meets_ritual_magnitude
            and meets_duration_threshold
            and not is_penumbral_only
        )
        ritual_reason_key = self._resolve_ritual_reason_key(
            is_visible,
            same and astro_visible,
            is_penumbral_only,
            has_ritual_phase,
            has_valid_ritual_intersection,
            meets_ritual_magnitude,
            meets_duration_threshold,
        )
        # Vedh/sutak from sparsha (partial begin) to astronomical moksha.
        sutak_start_anchor = self._coalesce(astronomical_partial_begin_jd, ritual_start)
        sutak_end_anchor = self._coalesce(astronomical_moksha_jd, ritual_end)
        ritual_boundary = self._build_ritual_boundary_payload(
            "Lunar",
            ritual_start,
            ritual_end,
            lat,
            lon,
            tz,
            is_visible,
            astronomical_partial_begin_jd,
            astronomical_partial_end_jd,
            ritual_moonrise_jd,
            ritual_moonset_jd,
        )
        sutak_prahar_count = self._resolve_sutak_prahar_count("Lunar", ritual_boundary)
        is_grast_ast = bool(ritual_boundary.get("grast_ast", False))
        is_grast_uday = bool(ritual_boundary.get("grast_uday", False))
        sutak_payload = self._sutak(
            sutak_start_anchor,
            sutak_end_anchor,
            sutak_prahar_count,
            lat,
            lon,
            tz,
            is_visible,
            "lunar" if is_grast_ast else None,
        )
        horizon_events = self._build_horizon_events_payload(
            "Lunar",
            is_visible,
            is_grast_uday,
            is_grast_ast,
            astronomical_partial_begin_jd,
            astronomical_moksha_jd,
            ritual_start,
            ritual_end,
            ritual_moonrise_jd,
            ritual_moonset_jd,
            None,
            None,
            tz,
        )

        # Local penumbral sky window: geometric penumbral phase intersected with
        # the Moon above the horizon.
        penumbral_horizon = self._resolve_lunar_horizon_events_near(
            self._coalesce(
                global_contacts["penumbral_begin_jd"],
                self._coalesce(astronomical_partial_begin_jd, jd_max),
            ),
            self._coalesce(
                global_contacts["penumbral_end_jd"],
                self._coalesce(astronomical_partial_end_jd, jd_max),
            ),
            lat,
            lon,
            tz,
        )
        local_penumbral_moonrise_jd = self._coalesce(
            penumbral_horizon["moonrise_jd"], ritual_moonrise_jd
        )
        local_penumbral_moonset_jd = self._coalesce(
            penumbral_horizon["moonset_jd"], ritual_moonset_jd
        )
        local_penumbral_start_jd = self._max_jd(
            global_contacts["penumbral_begin_jd"], local_penumbral_moonrise_jd
        )
        local_penumbral_end_jd = self._min_jd(
            global_contacts["penumbral_end_jd"], local_penumbral_moonset_jd
        )
        has_local_penumbral_window = (
            local_penumbral_start_jd is not None
            and local_penumbral_end_jd is not None
            and local_penumbral_end_jd > local_penumbral_start_jd
        )
        show_penumbral_window = (is_visible or astro_visible) and has_local_penumbral_window

        return {
            "type": "Lunar",
            "eclipse_type": global_type,
            "global_eclipse_type": global_type,
            "local_eclipse_type": local_type,
            "date": dt.date().isoformat(),
            "datetime": dt.strftime("%d/%m/%Y %I:%M:%S %p"),
            "jd": jd_max,
            "magnitudes": {
                "umbral": float(attr[0]),
                "penumbral": float(attr[1]),
                "ritual_minimum": self.NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE,
                "meets_ritual_minimum": meets_ritual_magnitude,
            },
            "contacts": self._format_contacts(global_contacts, tz),
            "durations": {
                "penumbral_seconds": self._duration_seconds(
                    global_contacts["penumbral_begin_jd"],
                    global_contacts["penumbral_end_jd"],
                ),
                "partial_seconds": self._duration_seconds(
                    global_contacts["partial_begin_jd"],
                    global_contacts["partial_end_jd"],
                ),
                "total_seconds": self._duration_seconds(
                    global_contacts["total_begin_jd"], global_contacts["total_end_jd"]
                ),
            },
            "literally_visible": self._build_literally_visible_payload(
                is_visible, ritual_start, ritual_end, tz, horizon_events
            ),
            "horizon_events": horizon_events,
            "ritual": self._build_ritual_timeline_payload(
                is_visible,
                astronomical_partial_begin_jd,
                jd_max,
                astronomical_moksha_jd,
                sutak_payload,
                tz,
            ),
            "visibility": {
                "visible": is_visible,
                "above_local_horizon": is_visible,
                "literally_visible_in_sky": is_visible,
                "potentially_visible_to_unaided_eye": is_visible,
                "astronomically_visible": astro_visible,
                "ritually_applicable": is_visible,
                "ritually_visible_by_horizon_and_magnitude_rules": is_visible,
                "below_ritual_magnitude": astro_visible and not meets_ritual_magnitude,
                "below_ritual_duration": astro_visible
                and has_valid_ritual_intersection
                and not meets_duration_threshold,
                "meets_ritual_magnitude": meets_ritual_magnitude,
                "ritual_magnitude_minimum": self.NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE,
                "ritual_reason_key": ritual_reason_key,
                "ritual_reason": self.STRINGS[ritual_reason_key],
                "local_eclipse_type": local_type,
                "retflag": ret_how,
                "window": self._format_visibility_window(
                    ritual_start if is_visible else None,
                    ritual_end if is_visible else None,
                    tz,
                ),
                "penumbral_window": self._format_visibility_window(
                    local_penumbral_start_jd if show_penumbral_window else None,
                    local_penumbral_end_jd if show_penumbral_window else None,
                    tz,
                ),
            },
            "sutak": sutak_payload,
            "ritual_boundary": ritual_boundary,
            "punya_kaal": self._build_punya_kaal_payload(
                is_visible,
                ritual_start,
                ritual_end,
                bool(ritual_boundary.get("grast_uday", False)),
                tz,
            ),
            "post_eclipse_ritual": self._build_post_eclipse_ritual_payload(
                ritual_end,
                "Lunar",
                lat,
                lon,
                tz,
                is_visible,
                ritual_boundary,
                astronomical_moksha_jd,
            ),
            "retflag": ret_flag,
        }

    def _build_solar_event(self, global_tret, ret_flag, lat, lon, tz) -> dict[str, Any]:
        geo = [lon, lat, 0.0]
        jd_max = global_tret[0]
        ret_loc, tret_loc, attr_loc, _ = self.jme.sol_eclipse_when_loc(
            jd_max - 1.0, CALC_HIGH_PRECISION, geo, False
        )
        same = ret_loc > 0 and tret_loc[0] > 0 and abs(tret_loc[0] - jd_max) < 0.5
        local_max_jd = tret_loc[0] if same else jd_max
        ret_how, attr, _ = self.jme.sol_eclipse_how(
            local_max_jd, CALC_HIGH_PRECISION, geo
        )
        dt = self.sun_service._jd_to_datetime(local_max_jd, tz)
        global_contacts = {
            "first_contact_jd": self._positive_or_none(global_tret[2]),
            "second_contact_jd": self._positive_or_none(global_tret[4]),
            "maximum_jd": jd_max,
            "third_contact_jd": self._positive_or_none(global_tret[5]),
            "fourth_contact_jd": self._positive_or_none(global_tret[3]),
            "sunrise_jd": None,
            "sunset_jd": None,
        }
        local_contacts = {
            "first_contact_jd": self._positive_or_none(tret_loc[2]) if same else None,
            "second_contact_jd": self._positive_or_none(tret_loc[4]) if same else None,
            "maximum_jd": local_max_jd if same else None,
            "third_contact_jd": self._positive_or_none(tret_loc[5]) if same else None,
            "fourth_contact_jd": self._positive_or_none(tret_loc[3]) if same else None,
            "sunrise_jd": None,
            "sunset_jd": None,
        }
        day_start = dt.replace(hour=0, minute=0, second=0, microsecond=0)
        local_sunrise, local_sunset = self._sunrise_sunset_for_date(
            day_start, lat, lon, tz
        )
        local_sunrise_jd = self._datetime_to_jd(local_sunrise)
        local_sunset_jd = self._datetime_to_jd(local_sunset)

        # attr_loc[8] is the visibility enum; attr_loc[0] the local disk magnitude.
        jme_visibility_flag = same and int(attr_loc[8]) == ECLIPSE_VISIBLE
        local_disk_magnitude = float(attr_loc[0]) if same else 0.0
        has_visible_disk = local_disk_magnitude > 0.0
        meets_ritual_magnitude = (
            same and local_disk_magnitude >= self.NIRNAY_SOLAR_ECLIPSE_MINIMUM_MAGNITUDE
        )
        # Visible window is clipped to local sunrise/sunset (rise/set truncation).
        visibility_start = self._max_jd(
            local_contacts["first_contact_jd"], local_sunrise_jd
        )
        visibility_end = self._min_jd(
            local_contacts["fourth_contact_jd"], local_sunset_jd
        )
        has_visible_window = (
            visibility_start is not None
            and visibility_end is not None
            and visibility_end > visibility_start
        )
        if not has_visible_window:
            visibility_start = None
            visibility_end = None
        astro_visible = same and (
            jme_visibility_flag or (has_visible_disk and has_visible_window)
        )
        visible_duration = (
            (visibility_end - visibility_start) if has_visible_window else 0.0
        )
        meets_duration_threshold = (
            visible_duration >= self.NIRNAY_MINIMUM_VISIBLE_DURATION_DAYS
        )
        is_visible = (
            same
            and astro_visible
            and has_visible_disk
            and has_visible_window
            and meets_ritual_magnitude
            and meets_duration_threshold
        )
        ritual_reason_key = self._resolve_ritual_reason_key(
            is_visible,
            same and astro_visible,
            False,
            has_visible_disk,
            has_visible_window,
            meets_ritual_magnitude,
            meets_duration_threshold,
        )
        # Vedh from sparsha (first contact), sutak ends at moksha (fourth contact).
        sutak_start_anchor = self._coalesce(
            local_contacts["first_contact_jd"], visibility_start
        )
        sutak_end_anchor = self._coalesce(
            local_contacts["fourth_contact_jd"], visibility_end
        )
        sep = float(attr[2])
        sun_r = float(attr[3]) / 7200.0
        moon_r = float(attr[4]) / 7200.0
        obscuration = self._calculate_solar_obscuration(sep, sun_r, moon_r)
        ritual_boundary = self._build_ritual_boundary_payload(
            "Solar",
            visibility_start,
            visibility_end,
            lat,
            lon,
            tz,
            is_visible,
            local_contacts["first_contact_jd"],
            local_contacts["fourth_contact_jd"],
        )
        is_grast_ast = bool(ritual_boundary.get("grast_ast", False))
        is_grast_uday = bool(ritual_boundary.get("grast_uday", False))
        sutak_payload = self._sutak(
            sutak_start_anchor,
            sutak_end_anchor,
            4,
            lat,
            lon,
            tz,
            is_visible,
            "solar" if is_grast_ast else None,
        )
        solar_horizon = self._resolve_solar_horizon_events_near(
            self._coalesce(local_contacts["first_contact_jd"], local_max_jd),
            self._coalesce(local_contacts["fourth_contact_jd"], local_max_jd),
            lat,
            lon,
            tz,
        )
        horizon_events = self._build_horizon_events_payload(
            "Solar",
            is_visible,
            is_grast_uday,
            is_grast_ast,
            local_contacts["first_contact_jd"],
            local_contacts["fourth_contact_jd"],
            visibility_start,
            visibility_end,
            None,
            None,
            solar_horizon["sunrise_jd"],
            solar_horizon["sunset_jd"],
            tz,
        )
        global_type = self._solar_type_from_code(ret_flag)
        local_type = self._solar_type_from_code(ret_loc) if same else None

        return {
            "type": "Solar",
            "eclipse_type": global_type,
            "global_eclipse_type": global_type,
            "local_eclipse_type": local_type,
            "date": dt.date().isoformat(),
            "datetime": dt.strftime("%d/%m/%Y %I:%M:%S %p"),
            "jd": local_max_jd,
            "magnitudes": {
                "eclipse": float(attr[0]),
                "local_eclipse": local_disk_magnitude,
                "obscuration": obscuration,
                "ritual_minimum": self.NIRNAY_SOLAR_ECLIPSE_MINIMUM_MAGNITUDE,
                "meets_ritual_minimum": meets_ritual_magnitude,
            },
            "contacts": self._format_contacts(local_contacts, tz),
            "global_contacts": self._format_contacts(global_contacts, tz),
            "durations": {
                "partial_seconds": self._duration_seconds(
                    visibility_start, visibility_end
                ),
                "total_seconds": self._duration_seconds(
                    local_contacts["second_contact_jd"],
                    local_contacts["third_contact_jd"],
                ),
            },
            "literally_visible": self._build_literally_visible_payload(
                is_visible, visibility_start, visibility_end, tz, horizon_events
            ),
            "horizon_events": horizon_events,
            "ritual": self._build_ritual_timeline_payload(
                is_visible,
                local_contacts["first_contact_jd"],
                local_max_jd,
                local_contacts["fourth_contact_jd"],
                sutak_payload,
                tz,
            ),
            "visibility": {
                "visible": is_visible,
                "above_local_horizon": is_visible,
                "literally_visible_in_sky": is_visible,
                "potentially_visible_to_unaided_eye": is_visible,
                "astronomically_visible": astro_visible,
                "ritually_applicable": is_visible,
                "ritually_visible_by_horizon_and_magnitude_rules": is_visible,
                "below_ritual_magnitude": astro_visible and not meets_ritual_magnitude,
                "below_ritual_duration": astro_visible
                and has_visible_window
                and not meets_duration_threshold,
                "meets_ritual_magnitude": meets_ritual_magnitude,
                "ritual_magnitude_minimum": self.NIRNAY_SOLAR_ECLIPSE_MINIMUM_MAGNITUDE,
                "ritual_reason_key": ritual_reason_key,
                "ritual_reason": self.STRINGS[ritual_reason_key],
                "local_eclipse_type": local_type,
                "retflag": ret_how,
                "window": self._format_visibility_window(
                    visibility_start if is_visible else None,
                    visibility_end if is_visible else None,
                    tz,
                ),
            },
            "sutak": sutak_payload,
            "ritual_boundary": ritual_boundary,
            "punya_kaal": self._build_punya_kaal_payload(
                is_visible,
                visibility_start,
                visibility_end,
                bool(ritual_boundary.get("grast_uday", False)),
                tz,
            ),
            "post_eclipse_ritual": self._build_post_eclipse_ritual_payload(
                visibility_end,
                "Solar",
                lat,
                lon,
                tz,
                is_visible,
                ritual_boundary,
                local_contacts["fourth_contact_jd"],
            ),
            "retflag": ret_flag,
        }

    def _lunar_type_from_code(self, code: int) -> str:
        if code == ECLIPSE_LUNAR_TOTAL:
            return "Total"
        if code == ECLIPSE_LUNAR_PARTIAL:
            return "Partial"
        return "Penumbral"

    def _solar_type_from_code(self, code: int) -> str:
        if code == ECLIPSE_SOLAR_TOTAL:
            return "Total"
        if code == ECLIPSE_SOLAR_ANNULAR:
            return "Annular"
        if code == ECLIPSE_SOLAR_HYBRID:
            return "Hybrid"
        return "Partial"

    def _format_contacts(self, contacts, tz) -> dict[str, Any]:
        out = {}
        for key, value in contacts.items():
            if value is None:
                out[key] = None
            else:
                out[key] = {
                    "jd": value,
                    "time": format_date_time(
                        self.sun_service._jd_to_datetime(value, tz)
                    ),
                }
        return out

    def _format_visibility_window(self, start_jd, end_jd, tz) -> dict[str, Any]:
        return {
            "start_jd": start_jd,
            "start": format_date_time(self.sun_service._jd_to_datetime(start_jd, tz))
            if start_jd is not None
            else None,
            "end_jd": end_jd,
            "end": format_date_time(self.sun_service._jd_to_datetime(end_jd, tz))
            if end_jd is not None
            else None,
        }

    def _duration_seconds(self, from_jd, to_jd) -> float:
        if from_jd is None or to_jd is None or to_jd < from_jd:
            return 0.0
        return (to_jd - from_jd) * 86400.0

    def _resolve_ritual_reason_key(
        self,
        is_visible,
        astro_visible,
        is_penumbral_only,
        has_ritual_phase,
        has_valid_intersection,
        meets_magnitude,
        meets_duration,
    ) -> str:
        if is_visible:
            return "ritually_applicable_visible_umbral"
        if is_penumbral_only:
            return "penumbral_not_ritually_observed"
        if not astro_visible or not has_valid_intersection or not has_ritual_phase:
            return "eclipse_not_visible_at_location"
        if not meets_magnitude:
            return "angulalp_below_ritual_magnitude"
        if not meets_duration:
            return "visible_duration_below_half_ghati"
        return "eclipse_not_visible_at_location"

    def _build_literally_visible_payload(
        self, in_sky, start_jd, end_jd, tz, horizon_events=None
    ) -> dict[str, Any]:
        has_window = (
            in_sky and start_jd is not None and end_jd is not None and end_jd > start_jd
        )
        payload = {
            "in_sky": has_window,
            "above_local_horizon": has_window,
            "potentially_visible_to_unaided_eye": has_window,
            "meaning_key": "literally_visible_geometric_above_horizon",
            "meaning": self.STRINGS["literally_visible_geometric_above_horizon"],
            "window": self._format_visibility_window(
                start_jd if has_window else None,
                end_jd if has_window else None,
                tz,
            ),
            "duration_seconds": self._duration_seconds(start_jd, end_jd)
            if has_window
            else 0.0,
        }
        if horizon_events and horizon_events.get("has_rise_or_set_through_eclipse"):
            payload["bounded_by_horizon_events"] = horizon_events.get("events", [])
        return payload

    def _build_horizon_events_payload(
        self,
        eclipse_kind,
        is_visible,
        grast_uday,
        grast_ast,
        sparsha_jd,
        moksha_jd,
        literal_start_jd,
        literal_end_jd,
        moonrise_jd,
        moonset_jd,
        sunrise_jd,
        sunset_jd,
        tz,
    ) -> dict[str, Any]:
        events: list[dict[str, Any]] = []

        def add(event_type, jd, role):
            if jd is None:
                return
            instant = self._format_instant(jd, tz)
            if instant is None:
                return
            instant.update(
                {
                    "type": event_type,
                    "role": role,
                    "during_eclipse": True,
                    "clips_literal_visibility_start": literal_start_jd is not None
                    and abs(jd - literal_start_jd) < (30.0 / 86400.0),
                    "clips_literal_visibility_end": literal_end_jd is not None
                    and abs(jd - literal_end_jd) < (30.0 / 86400.0),
                }
            )
            events.append(instant)

        if eclipse_kind == "Lunar":
            if grast_uday:
                add("moonrise", moonrise_jd, "grast_uday")
            if grast_ast:
                add("moonset", moonset_jd, "grast_ast")
            if (
                not grast_uday
                and moonrise_jd is not None
                and sparsha_jd is not None
                and moksha_jd is not None
                and sparsha_jd < moonrise_jd < moksha_jd
            ):
                add("moonrise", moonrise_jd, "during_eclipse")
            if (
                not grast_ast
                and moonset_jd is not None
                and sparsha_jd is not None
                and moksha_jd is not None
                and sparsha_jd < moonset_jd < moksha_jd
            ):
                add("moonset", moonset_jd, "during_eclipse")
        else:
            if grast_uday:
                add("sunrise", sunrise_jd, "grast_uday")
            if grast_ast:
                add("sunset", sunset_jd, "grast_ast")
            if (
                not grast_uday
                and sunrise_jd is not None
                and sparsha_jd is not None
                and moksha_jd is not None
                and sparsha_jd < sunrise_jd < moksha_jd
            ):
                add("sunrise", sunrise_jd, "during_eclipse")
            if (
                not grast_ast
                and sunset_jd is not None
                and sparsha_jd is not None
                and moksha_jd is not None
                and sparsha_jd < sunset_jd < moksha_jd
            ):
                add("sunset", sunset_jd, "during_eclipse")

        by_type_map = {"moonrise": None, "moonset": None, "sunrise": None, "sunset": None}
        for event in events:
            by_type_map[event["type"]] = event

        def by_type(event_type):
            return by_type_map[event_type]

        return {
            "has_rise_or_set_through_eclipse": len(events) > 0,
            "grast_uday": grast_uday,
            "grast_ast": grast_ast,
            "eclipse_kind": eclipse_kind,
            "moonrise": by_type("moonrise"),
            "moonset": by_type("moonset"),
            "sunrise": by_type("sunrise"),
            "sunset": by_type("sunset"),
            "events": events,
        }

    def _build_punya_kaal_payload(
        self, is_visible, visible_start_jd, visible_end_jd, is_grast_uday, tz
    ) -> dict[str, Any]:
        if not is_visible or visible_start_jd is None or visible_end_jd is None:
            return {
                "applicable": False,
                "start_jd": None,
                "end_jd": None,
                "start": None,
                "end": None,
                "rule_key": "no_punya_without_local_ritual_visibility",
            }

        return {
            "applicable": True,
            "start_jd": visible_start_jd,
            "end_jd": visible_end_jd,
            "start": format_date_time(
                self.sun_service._jd_to_datetime(visible_start_jd, tz)
            ),
            "end": format_date_time(
                self.sun_service._jd_to_datetime(visible_end_jd, tz)
            ),
            "rule_key": "punya_from_grast_udaya_to_visible_end"
            if is_grast_uday
            else "punya_while_locally_visible",
            "note": self.STRINGS["punya_not_before_grast_udaya"]
            if is_grast_uday
            else self.STRINGS["punya_while_eclipse_visible"],
        }

    def _sutak(
        self,
        start_jd,
        end_jd,
        prahars_before,
        lat,
        lon,
        tz,
        is_visible,
        grast_ast_kind=None,
    ) -> dict[str, Any]:
        if not is_visible or start_jd is None or end_jd is None:
            return {
                "applicable": False,
                "reason": self.STRINGS["eclipse_not_visible_at_location"],
                "reason_key": "eclipse_not_visible_at_location",
                "start_jd": None,
                "end_jd": None,
                "start": None,
                "end": None,
                "relaxed_start_jd": None,
                "relaxed_end_jd": None,
                "relaxed_start": None,
                "relaxed_end": None,
                "duration_hours": 0.0,
            }
        anchors = self._resolve_sutak_anchors(start_jd, lat, lon, tz, prahars_before)
        sutak_start = anchors.get("start_jd")
        relaxed_start = anchors.get("relaxed_start_jd")
        if sutak_start is None or relaxed_start is None:
            return {
                "applicable": False,
                "reason": "Unable to resolve local prahara boundaries for sutak.",
                "reason_key": "sutak_boundary_resolution_failed",
                "start_jd": None,
                "end_jd": None,
                "start": None,
                "end": None,
                "relaxed_start_jd": None,
                "relaxed_end_jd": None,
                "relaxed_start": None,
                "relaxed_end": None,
                "duration_hours": 0.0,
            }
        if grast_ast_kind == "lunar":
            end_scope_key = "snana_homa_after_moksha_food_after_next_moonrise"
        elif grast_ast_kind == "solar":
            end_scope_key = "snana_homa_after_next_sunrise_food_after_pure_sun"
        else:
            end_scope_key = "snana_homa_and_food_after_moksha"
        end_scope = self.STRINGS[end_scope_key]

        return {
            "applicable": True,
            "standard_prahars_before": prahars_before,
            "relaxed_prahars_before": 1,
            "sparsha_jd": start_jd,
            "sparsha": format_date_time(self.sun_service._jd_to_datetime(start_jd, tz)),
            "start_jd": sutak_start,
            "end_jd": end_jd,
            "start": format_date_time(
                self.sun_service._jd_to_datetime(sutak_start, tz)
            ),
            "end": format_date_time(self.sun_service._jd_to_datetime(end_jd, tz)),
            "end_scope_key": end_scope_key,
            "end_scope": end_scope,
            "profile_key": "standard_sutak",
            "profile_name": self.STRINGS["standard_sutak"],
            "relaxed_start_jd": relaxed_start,
            "relaxed_end_jd": end_jd,
            "relaxed_start": format_date_time(
                self.sun_service._jd_to_datetime(relaxed_start, tz)
            ),
            "relaxed_end": format_date_time(
                self.sun_service._jd_to_datetime(end_jd, tz)
            ),
            "relaxed_profile_key": "sutak_for_children_elderly_sick",
            "relaxed_profile_name": self.STRINGS["sutak_for_children_elderly_sick"],
            "duration_hours": (start_jd - sutak_start) * 24.0,
        }

    def _format_instant(self, jd, tz) -> dict[str, Any] | None:
        if jd is None:
            return None
        return {
            "jd": jd,
            "time": format_date_time(self.sun_service._jd_to_datetime(jd, tz)),
        }

    def _build_ritual_timeline_payload(
        self,
        applicable,
        sparsha_jd,
        madhya_jd,
        moksha_jd,
        sutak_payload,
        tz,
    ) -> dict[str, Any]:
        if not applicable or sparsha_jd is None or moksha_jd is None:
            return {
                "applicable": False,
                "sparsha": None,
                "madhya": None,
                "moksha": None,
                "sutak": None,
                "relaxed_sutak": None,
            }

        sparsha = self._format_instant(sparsha_jd, tz) or {}
        sparsha.update(
            {"meaning_key": "ritual_sparsha", "meaning": self.STRINGS["ritual_sparsha"]}
        )
        madhya = self._format_instant(madhya_jd, tz) or {}
        madhya.update(
            {"meaning_key": "ritual_madhya", "meaning": self.STRINGS["ritual_madhya"]}
        )
        moksha = self._format_instant(moksha_jd, tz) or {}
        moksha.update(
            {"meaning_key": "ritual_moksha", "meaning": self.STRINGS["ritual_moksha"]}
        )

        return {
            "applicable": True,
            "sparsha": sparsha,
            "madhya": madhya,
            "moksha": moksha,
            "sutak": {
                "start_jd": sutak_payload.get("start_jd"),
                "start": sutak_payload.get("start"),
                "end_jd": self._coalesce(sutak_payload.get("end_jd"), moksha_jd),
                "end": sutak_payload.get("end"),
                "prahars_before": sutak_payload.get("standard_prahars_before"),
                "meaning_key": "ritual_standard_sutak",
                "meaning": self.STRINGS["ritual_standard_sutak"],
                "end_scope_key": sutak_payload.get("end_scope_key"),
                "end_scope": sutak_payload.get("end_scope"),
            },
            "relaxed_sutak": {
                "start_jd": sutak_payload.get("relaxed_start_jd"),
                "start": sutak_payload.get("relaxed_start"),
                "end_jd": self._coalesce(sutak_payload.get("relaxed_end_jd"), moksha_jd),
                "end": sutak_payload.get("relaxed_end"),
                "prahars_before": self._coalesce(
                    sutak_payload.get("relaxed_prahars_before"), 1
                ),
                "meaning_key": "ritual_relaxed_sutak",
                "meaning": self.STRINGS["ritual_relaxed_sutak"],
            },
        }

    def _build_ritual_boundary_payload(
        self,
        eclipse_kind,
        visible_start_jd,
        visible_end_jd,
        lat,
        lon,
        tz,
        is_visible,
        phase_begin_jd=None,
        phase_end_jd=None,
        moonrise_jd=None,
        moonset_jd=None,
    ):
        if not is_visible or visible_start_jd is None or visible_end_jd is None:
            return {
                "type": "not_applicable",
                "type_key": "not_applicable",
                "type_name": self.STRINGS["not_applicable"],
                "grast_uday": False,
                "grast_ast": False,
                "rule": "no_ritual_boundary_rule_without_local_ritual_visibility",
            }

        start = self.sun_service._jd_to_datetime(visible_start_jd, tz)
        end = self.sun_service._jd_to_datetime(visible_end_jd, tz)
        tzinfo = pytz.timezone(tz)
        start_day = tzinfo.localize(
            datetime.datetime(start.year, start.month, start.day)
        )
        end_day = tzinfo.localize(datetime.datetime(end.year, end.month, end.day))
        start_sunrise, start_sunset = self._sunrise_sunset_for_date(
            start_day, lat, lon, tz
        )
        end_sunrise, end_sunset = self._sunrise_sunset_for_date(end_day, lat, lon, tz)

        sparsha_jd = self._coalesce(phase_begin_jd, visible_start_jd)
        moksha_jd = self._coalesce(phase_end_jd, visible_end_jd)
        if eclipse_kind == "Lunar":
            # Lunar grast uses moonrise/moonset against the umbral (partial) phase.
            grast_uday = (
                moonrise_jd is not None and sparsha_jd < moonrise_jd < moksha_jd
            )
            grast_ast = moonset_jd is not None and sparsha_jd < moonset_jd < moksha_jd
            rule = "lunar_grast_uses_moonrise_moonset_vs_partial_phase"
        else:
            start_sunrise_jd = self._datetime_to_jd(start_sunrise)
            end_sunset_jd = self._datetime_to_jd(end_sunset)
            grast_uday = sparsha_jd < start_sunrise_jd and start_sunrise_jd < moksha_jd
            grast_ast = sparsha_jd < end_sunset_jd and end_sunset_jd < moksha_jd
            rule = "solar_grast_uses_sunrise_sunset_vs_eclipse_phase"

        if grast_uday and eclipse_kind == "Lunar":
            instruction_key = "lunar_grastodaya"
        elif grast_uday and eclipse_kind == "Solar":
            instruction_key = "solar_grastodaya"
        elif grast_ast and eclipse_kind == "Lunar":
            instruction_key = "lunar_grastasta"
        elif grast_ast and eclipse_kind == "Solar":
            instruction_key = "solar_grastasta"
        else:
            instruction_key = "ordinary_visible"
        is_chudamani_yoga = self._is_chudamani_yoga(eclipse_kind, visible_start_jd, tz)

        if grast_uday and grast_ast:
            boundary_type = "grast_uday_and_grast_ast"
        elif grast_uday:
            boundary_type = "grast_uday"
        elif grast_ast:
            boundary_type = "grast_ast"
        else:
            boundary_type = "ordinary_visible_eclipse"

        is_solar = eclipse_kind == "Solar"
        payload = {
            "type": boundary_type,
            "type_key": boundary_type,
            "type_name": self.STRINGS[boundary_type],
            "instruction_key": instruction_key,
            "scriptural_instructions": self.ECLIPSE_INSTRUCTIONS[instruction_key],
            "grast_uday": grast_uday,
            "grast_ast": grast_ast,
            "is_chudamani_yoga": is_chudamani_yoga,
            "visible_start_jd": visible_start_jd,
            "visible_start": format_date_time(start),
            "visible_end_jd": visible_end_jd,
            "visible_end": format_date_time(end),
            "sunrise_jd": self._datetime_to_jd(
                start_sunrise if grast_uday and is_solar else end_sunrise
            ),
            "sunset_jd": self._datetime_to_jd(
                end_sunset if grast_ast and is_solar else start_sunset
            ),
            "rule": rule,
        }

        if eclipse_kind == "Lunar":
            payload["moonrise_jd"] = moonrise_jd
            payload["moonrise"] = (
                format_date_time(self.sun_service._jd_to_datetime(moonrise_jd, tz))
                if moonrise_jd is not None
                else None
            )
            payload["moonset_jd"] = moonset_jd
            payload["moonset"] = (
                format_date_time(self.sun_service._jd_to_datetime(moonset_jd, tz))
                if moonset_jd is not None
                else None
            )
        else:
            # Explicit solar rise/set through the eclipse when grast applies.
            if grast_uday:
                payload["sunrise_during_eclipse_jd"] = self._datetime_to_jd(
                    start_sunrise
                )
                payload["sunrise_during_eclipse"] = format_date_time(start_sunrise)
            if grast_ast:
                payload["sunset_during_eclipse_jd"] = self._datetime_to_jd(end_sunset)
                payload["sunset_during_eclipse"] = format_date_time(end_sunset)

        payload["astronomical_sparsha_jd"] = sparsha_jd
        payload["astronomical_sparsha"] = format_date_time(
            self.sun_service._jd_to_datetime(sparsha_jd, tz)
        )
        payload["astronomical_moksha_jd"] = moksha_jd
        payload["astronomical_moksha"] = format_date_time(
            self.sun_service._jd_to_datetime(moksha_jd, tz)
        )
        return payload

    def _build_post_eclipse_ritual_payload(
        self,
        visible_end_jd,
        eclipse_kind,
        lat,
        lon,
        tz,
        is_visible,
        ritual_boundary=None,
        astronomical_moksha_jd=None,
    ):
        if ritual_boundary is None:
            ritual_boundary = {}
        if not is_visible or visible_end_jd is None:
            return {
                "applicable": False,
                "snana_required": False,
                "fresh_food_after_eclipse": False,
                "boundary_type": None,
                "ritual_completion_requirement_key": None,
                "ritual_completion_requirement": None,
            }

        moksha_jd = self._coalesce(astronomical_moksha_jd, visible_end_jd)
        boundary_type = str(
            self._coalesce(ritual_boundary.get("type"), "ordinary_visible_eclipse")
        )
        snana_after_jd = moksha_jd
        food_after_jd = moksha_jd
        completion_requirement_key = "snana_after_moksha_then_fresh_food"
        food_allowed_after_key = "astronomical_moksha"

        if bool(ritual_boundary.get("grast_ast")):
            if eclipse_kind == "Solar":
                next_sunrise_jd = self._next_sunrise_after(visible_end_jd, lat, lon, tz)
                snana_after_jd = next_sunrise_jd
                food_after_jd = next_sunrise_jd
                completion_requirement_key = (
                    "after_next_sunrise_bathe_see_pure_sun_disc_then_eat"
                )
                food_allowed_after_key = "next_local_sunrise"
            else:
                food_after_jd = self._coalesce(
                    self._next_moonrise_after(visible_end_jd, lat, lon, tz), moksha_jd
                )
                completion_requirement_key = "after_moonrise_again_then_eat"
                food_allowed_after_key = "next_local_moonrise"
        elif bool(ritual_boundary.get("grast_uday")) and eclipse_kind == "Solar":
            completion_requirement_key = "see_pure_sun_disc_after_moksha_then_eat"

        completion_text = self.STRINGS[completion_requirement_key]

        return {
            "applicable": True,
            "snana_required": True,
            "fresh_food_after_eclipse": True,
            "boundary_type": boundary_type,
            "local_visible_end_jd": visible_end_jd,
            "local_visible_end": format_date_time(
                self.sun_service._jd_to_datetime(visible_end_jd, tz)
            ),
            "astronomical_moksha_jd": moksha_jd,
            "astronomical_moksha": format_date_time(
                self.sun_service._jd_to_datetime(moksha_jd, tz)
            ),
            "snana_homa_after_jd": snana_after_jd,
            "snana_homa_after": format_date_time(
                self.sun_service._jd_to_datetime(snana_after_jd, tz)
            ),
            "food_allowed_after_jd": food_after_jd,
            "food_allowed_after": format_date_time(
                self.sun_service._jd_to_datetime(food_after_jd, tz)
            ),
            "food_allowed_after_key": food_allowed_after_key,
            "ritual_completion_requirement_key": completion_requirement_key,
            "ritual_completion_requirement": completion_text,
        }

    def _resolve_sutak_prahar_count(self, eclipse_kind, ritual_boundary) -> int:
        if eclipse_kind == "Solar":
            return 4
        return 4 if bool(ritual_boundary.get("grast_uday")) else 3

    def _is_chudamani_yoga(self, eclipse_kind, reference_jd, tz) -> bool:
        weekday = self.sun_service._jd_to_datetime(reference_jd, tz).weekday()
        # Python: Monday=0 ... Sunday=6; PHP Carbon: Sunday=0 ... Saturday=6
        if eclipse_kind == "Solar":
            return weekday == 6  # Sunday
        if eclipse_kind == "Lunar":
            return weekday == 0  # Monday
        return False

    def _next_sunrise_after(self, jd, lat, lon, tz) -> float:
        time = self.sun_service._jd_to_datetime(jd, tz)
        tzinfo = pytz.timezone(tz)
        day_start = tzinfo.localize(datetime.datetime(time.year, time.month, time.day))
        today_sunrise, _ = self._sunrise_sunset_for_date(day_start, lat, lon, tz)
        if today_sunrise > time:
            return self._datetime_to_jd(today_sunrise)
        next_day = day_start + datetime.timedelta(days=1)
        next_sunrise, _ = self._sunrise_sunset_for_date(next_day, lat, lon, tz)
        return self._datetime_to_jd(next_sunrise)

    def _next_moonrise_after(self, jd, lat, lon, tz) -> float | None:
        time = self.sun_service._jd_to_datetime(jd, tz)
        for offset_days in (0, 1, 2):
            day = time + datetime.timedelta(days=offset_days)
            moonrise, _ = self.sun_service.get_moonrise_moonset(
                {
                    "year": day.year,
                    "month": day.month,
                    "day": day.day,
                    "hour": 0,
                    "minute": 0,
                    "second": 0,
                    "timezone": tz,
                    "latitude": lat,
                    "longitude": lon,
                    "elevation": 0.0,
                }
            )
            if moonrise is not None and moonrise > time:
                return self._datetime_to_jd(moonrise)
        return None

    def _resolve_solar_horizon_events_near(
        self, phase_begin_jd, phase_end_jd, lat, lon, tz
    ) -> dict[str, float | None]:
        center = self.sun_service._jd_to_datetime(
            (phase_begin_jd + phase_end_jd) / 2.0, tz
        )
        tzinfo = pytz.timezone(tz)
        center_day = tzinfo.localize(
            datetime.datetime(center.year, center.month, center.day)
        )
        sunrise_jd = None
        sunset_jd = None
        for offset_days in (-1, 0, 1):
            day = center_day + datetime.timedelta(days=offset_days)
            sunrise, sunset = self._sunrise_sunset_for_date(day, lat, lon, tz)
            sr = self._datetime_to_jd(sunrise)
            ss = self._datetime_to_jd(sunset)
            if phase_begin_jd < sr < phase_end_jd:
                sunrise_jd = sr
            if phase_begin_jd < ss < phase_end_jd:
                sunset_jd = ss
        return {"sunrise_jd": sunrise_jd, "sunset_jd": sunset_jd}

    def _resolve_lunar_horizon_events_near(
        self, phase_begin_jd, phase_end_jd, lat, lon, tz
    ) -> dict[str, float | None]:
        center = self.sun_service._jd_to_datetime(
            (phase_begin_jd + phase_end_jd) / 2.0, tz
        )
        tzinfo = pytz.timezone(tz)
        center_day = tzinfo.localize(
            datetime.datetime(center.year, center.month, center.day)
        )
        moonrise_jd = None
        moonset_jd = None
        for offset_days in (-1, 0, 1):
            day = center_day + datetime.timedelta(days=offset_days)
            moonrise, moonset = self.sun_service.get_moonrise_moonset(
                {
                    "year": day.year,
                    "month": day.month,
                    "day": day.day,
                    "hour": 0,
                    "minute": 0,
                    "second": 0,
                    "timezone": tz,
                    "latitude": lat,
                    "longitude": lon,
                    "elevation": 0.0,
                }
            )
            if moonrise is not None:
                moonrise_candidate = self._datetime_to_jd(moonrise)
                if phase_begin_jd < moonrise_candidate < phase_end_jd:
                    moonrise_jd = moonrise_candidate
            if moonset is not None:
                moonset_candidate = self._datetime_to_jd(moonset)
                if phase_begin_jd < moonset_candidate < phase_end_jd:
                    moonset_jd = moonset_candidate
        return {"moonrise_jd": moonrise_jd, "moonset_jd": moonset_jd}

    def _resolve_ritual_lunar_horizon_jd(
        self, partial_begin_jd, partial_end_jd, jme_visibility_bound_jd, horizon_jd
    ) -> float | None:
        if partial_begin_jd is None or partial_end_jd is None:
            return self._coalesce(horizon_jd, jme_visibility_bound_jd)
        if (
            horizon_jd is not None
            and partial_begin_jd < horizon_jd
            and horizon_jd < partial_end_jd
        ):
            return horizon_jd
        if (
            jme_visibility_bound_jd is not None
            and partial_begin_jd < jme_visibility_bound_jd
            and jme_visibility_bound_jd < partial_end_jd
        ):
            return jme_visibility_bound_jd
        return None

    _UNIX_EPOCH = datetime.datetime(1970, 1, 1, tzinfo=pytz.UTC)

    def _timestamp(self, dt) -> int:
        """Whole seconds since the Unix epoch, floored (Carbon getTimestamp)."""
        return (dt - self._UNIX_EPOCH) // datetime.timedelta(seconds=1)

    def _precise_seconds_between(self, start, end) -> float:
        """Carbon: (ts_end - ts_start) + (u_end - u_start) / 1e6."""
        return (self._timestamp(end) - self._timestamp(start)) + (
            end.microsecond - start.microsecond
        ) / 1_000_000

    def _resolve_sutak_anchors(self, eclipse_start_jd, lat, lon, tz, prahars_before):
        event_start = self.sun_service._jd_to_datetime(eclipse_start_jd, tz)
        boundaries = self._build_prahar_boundaries(event_start, lat, lon, tz)
        count = len(boundaries)
        if count < 2:
            return {"start_jd": None, "relaxed_start_jd": None}

        event_ts = self._timestamp(event_start)
        for boundary in boundaries:
            boundary_ts = self._timestamp(boundary)
            if abs(boundary_ts - event_ts) <= 120:
                event_ts = boundary_ts
                break

        containing_index = None
        for idx in range(count - 1):
            segment_start_ts = self._timestamp(boundaries[idx])
            segment_end_ts = self._timestamp(boundaries[idx + 1])
            if event_ts >= segment_start_ts and event_ts < segment_end_ts:
                containing_index = idx
                break

        if containing_index is None and event_ts == self._timestamp(
            boundaries[count - 1]
        ):
            containing_index = count - 2

        if containing_index is None:
            return {"start_jd": None, "relaxed_start_jd": None}

        start_boundary_index = containing_index - prahars_before
        segment_duration_seconds = max(
            0.0,
            self._precise_seconds_between(
                boundaries[containing_index], boundaries[containing_index + 1]
            ),
        )
        relaxed_start = (
            self._add_float_seconds(event_start, -segment_duration_seconds)
            if segment_duration_seconds > 0.0
            else None
        )

        return {
            "start_jd": self._datetime_to_jd(boundaries[start_boundary_index])
            if start_boundary_index >= 0
            else None,
            "relaxed_start_jd": self._datetime_to_jd(relaxed_start)
            if relaxed_start is not None
            else None,
        }

    def _build_prahar_boundaries(self, event_start, lat, lon, tz):
        tzinfo = pytz.timezone(tz)
        current_day = tzinfo.localize(
            datetime.datetime(event_start.year, event_start.month, event_start.day)
        )
        previous_day = current_day - datetime.timedelta(days=1)
        next_day = current_day + datetime.timedelta(days=1)

        previous_sunrise, previous_sunset = self._sunrise_sunset_for_date(
            previous_day, lat, lon, tz
        )
        current_sunrise, current_sunset = self._sunrise_sunset_for_date(
            current_day, lat, lon, tz
        )
        next_sunrise, _ = self._sunrise_sunset_for_date(next_day, lat, lon, tz)

        return [
            *self._prahara_segment_boundaries(previous_sunrise, previous_sunset, 4),
            *self._prahara_segment_boundaries(previous_sunset, current_sunrise, 4),
            *self._prahara_segment_boundaries(current_sunrise, current_sunset, 4),
            *self._prahara_segment_boundaries(current_sunset, next_sunrise, 4),
            next_sunrise,
        ]

    def _prahara_segment_boundaries(self, start, end, parts):
        duration_seconds = self._precise_seconds_between(start, end)
        step_seconds = duration_seconds / parts
        return [
            self._add_float_seconds(start, idx * step_seconds) for idx in range(parts)
        ]

    @staticmethod
    def _round_half_away_from_zero(value: float) -> int:
        """PHP round() to an integer: halves are rounded away from zero."""
        if value >= 0.0:
            return int(math.floor(value + 0.5))
        return int(math.ceil(value - 0.5))

    def _add_float_seconds(self, time, seconds):
        micros = self._round_half_away_from_zero(seconds * 1_000_000)
        return time + datetime.timedelta(microseconds=micros)

    def _sunrise_sunset_for_date(self, date, lat, lon, tz):
        return self.sun_service.get_sunrise_sunset(
            {
                "year": date.year,
                "month": date.month,
                "day": date.day,
                "hour": 0,
                "minute": 0,
                "second": 0,
                "timezone": tz,
                "latitude": lat,
                "longitude": lon,
                "elevation": 0.0,
            }
        )

    def _datetime_to_jd(self, dt):
        utc = dt.astimezone(pytz.UTC)
        hour_decimal = (
            utc.hour
            + utc.minute / 60.0
            + (utc.second + utc.microsecond / 1_000_000) / 3600.0
        )
        return self.jme.julday(utc.year, utc.month, utc.day, hour_decimal)

    def _positive_or_none(self, value):
        return float(value) if value and value > 0 else None

    @staticmethod
    def _coalesce(value, fallback):
        """PHP `??`: the fallback only replaces None."""
        return fallback if value is None else value

    def _max_jd(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        return max(a, b)

    def _min_jd(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        return min(a, b)

    def _calculate_solar_obscuration(self, sep, sun_r, moon_r):
        if sun_r <= 0.0 or moon_r <= 0.0:
            return 0.0

        if sep >= (sun_r + moon_r):
            return 0.0

        if sep <= abs(sun_r - moon_r):
            if moon_r >= sun_r:
                return 1.0
            return min(1.0, (moon_r * moon_r) / (sun_r * sun_r))

        x1 = ((sep * sep) + (sun_r * sun_r) - (moon_r * moon_r)) / (2.0 * sep * sun_r)
        x2 = ((sep * sep) + (moon_r * moon_r) - (sun_r * sun_r)) / (2.0 * sep * moon_r)
        x1 = max(-1.0, min(1.0, x1))
        x2 = max(-1.0, min(1.0, x2))

        part1 = sun_r * sun_r * math.acos(x1)
        part2 = moon_r * moon_r * math.acos(x2)
        radicand = (
            (-sep + sun_r + moon_r)
            * (sep + sun_r - moon_r)
            * (sep - sun_r + moon_r)
            * (sep + sun_r + moon_r)
        )
        part3 = 0.5 * math.sqrt(max(0.0, radicand))
        overlap_area = part1 + part2 - part3
        sun_area = math.pi * sun_r * sun_r

        return max(0.0, min(1.0, overlap_area / sun_area))
