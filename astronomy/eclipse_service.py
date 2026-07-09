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

    def __init__(self, jme_lib=None, sun_service: SunService | None = None):
        self.jme = (
            jme_lib if jme_lib else __import__("astronomy.jme_compat", fromlist=[""])
        )
        self.sun_service = sun_service if sun_service else SunService(self.jme)

    def get_eclipses_for_year(
        self, year: int, lat: float, lon: float, tz: str
    ) -> list[dict[str, Any]]:
        start = self.jme.julday(year, 1, 1, 0.0)
        end = self.jme.julday(year + 1, 1, 1, 0.0)
        events, seen = [], {}
        for series in ["lunar", "solar"]:
            cursor = start - 1e-6
            while cursor < end:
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
                cursor = pick["jd"] + 0.01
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
            self._positive_or_none(tret_loc[8]) if ret_loc > 0 else None
        )
        visibility_end_jd = self._positive_or_none(tret_loc[9]) if ret_loc > 0 else None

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
        dt = self.sun_service._jd_to_datetime(jd_max, tz)
        has_ritual_phase = has_lp or has_lt
        has_native_visibility = (
            visibility_start_jd is not None
            and visibility_end_jd is not None
            and visibility_end_jd > visibility_start_jd
        )
        has_local_contacts = has_native_visibility or has_ritual_phase
        astro_visible = int(attr_loc[8]) == ECLIPSE_VISIBLE or has_ritual_phase
        meets_ritual_magnitude = (
            float(attr[0]) >= self.NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE
        )
        ritual_start = self._max_jd(
            visibility_start_jd, local_contacts["partial_begin_jd"]
        )
        ritual_end = self._min_jd(visibility_end_jd, local_contacts["partial_end_jd"])
        if ritual_start is None or ritual_end is None or ritual_end <= ritual_start:
            ritual_start = local_contacts["partial_begin_jd"]
            ritual_end = local_contacts["partial_end_jd"]
        is_grastodaya = visibility_start_jd is not None
        is_grastasta = visibility_end_jd is not None
        visible_duration = (
            (ritual_end - ritual_start)
            if ritual_start is not None and ritual_end is not None
            else 0.0
        )
        # Grastodaya/Grastasta remain ritual-visible even when the local visible
        # window is shorter than the ordinary 12-minute threshold.
        meets_duration_threshold = (
            is_grastodaya
            or is_grastasta
            or (visible_duration > (12.0 / 1440.0))
        )
        is_penumbral_only = (
            same
            and not has_lp
            and not has_lt
            and local_contacts["penumbral_begin_jd"] is not None
            and local_contacts["penumbral_end_jd"] is not None
        )
        is_visible = (
            same
            and astro_visible
            and has_ritual_phase
            and has_local_contacts
            and meets_ritual_magnitude
            and meets_duration_threshold
            and not is_penumbral_only
        )
        ritual_boundary = self._build_ritual_boundary_payload(
            "Lunar", ritual_start, ritual_end, lat, lon, tz, is_visible
        )
        sutak_prahar_count = self._resolve_sutak_prahar_count("Lunar", ritual_boundary)

        return {
            "type": "Lunar",
            "eclipse_type": self._lunar_type_from_code(ret_flag),
            "global_eclipse_type": self._lunar_type_from_code(ret_flag),
            "local_eclipse_type": "Total"
            if has_lt
            else ("Partial" if has_lp else "Penumbral")
            if same
            else None,
            "date": dt.date().isoformat(),
            "datetime": dt.strftime("%d/%m/%Y %I:%M:%S %p"),
            "jd": jd_max,
            "magnitudes": {
                "umbral": self._zero_int(attr[0]),
                "penumbral": self._zero_int(attr[1]),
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
            "visibility": {
                "visible": is_visible,
                "astronomical_visible": astro_visible,
                "unaided_eye_ritual_visible": is_visible,
                "telescope_only": astro_visible and not is_visible,
                "meets_ritual_magnitude": meets_ritual_magnitude,
                "ritual_magnitude_minimum": self.NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE,
                "local_eclipse_type": "Total"
                if has_lt
                else (
                    "Partial"
                    if has_lp
                    else (
                        "Penumbral"
                        if same
                        and visibility_start_jd is not None
                        and visibility_end_jd is not None
                        else None
                    )
                ),
                "retflag": ret_how,
                "window": self._format_visibility_window(
                    ritual_start if is_visible else None,
                    ritual_end if is_visible else None,
                    tz,
                ),
                "penumbral_window": self._format_visibility_window(
                    visibility_start_jd if is_visible else None,
                    visibility_end_jd if is_visible else None,
                    tz,
                ),
            },
            "sutak": self._sutak(
                ritual_start, ritual_end, sutak_prahar_count, lat, lon, tz, is_visible
            ),
            "ritual_boundary": ritual_boundary,
            "post_eclipse_ritual": self._build_post_eclipse_ritual_payload(
                ritual_end, "Lunar", lat, lon, tz, is_visible, ritual_boundary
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

        astro_visible = int(attr_loc[8]) == ECLIPSE_VISIBLE
        # Ritual magnitude uses local disk magnitude only (not max of global/local).
        local_disk_magnitude = float(attr_loc[0])
        has_visible_disk = local_disk_magnitude > 0.0
        meets_ritual_magnitude = (
            local_disk_magnitude >= self.NIRNAY_SOLAR_ECLIPSE_MINIMUM_MAGNITUDE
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
        visible_duration = (
            (visibility_end - visibility_start) if has_visible_window else 0.0
        )
        meets_duration_threshold = visible_duration > (12.0 / 1440.0)
        is_visible = (
            same
            and astro_visible
            and has_visible_disk
            and has_visible_window
            and meets_ritual_magnitude
            and meets_duration_threshold
        )
        sep = float(attr[2])
        sun_r = float(attr[3]) / 7200.0
        moon_r = float(attr[4]) / 7200.0
        obscuration = self._calculate_solar_obscuration(sep, sun_r, moon_r)
        ritual_boundary = self._build_ritual_boundary_payload(
            "Solar", visibility_start, visibility_end, lat, lon, tz, is_visible
        )

        return {
            "type": "Solar",
            "eclipse_type": self._solar_type_from_code(ret_flag),
            "global_eclipse_type": self._solar_type_from_code(ret_flag),
            "local_eclipse_type": self._solar_type_from_code(ret_loc) if same else None,
            "date": dt.date().isoformat(),
            "datetime": dt.strftime("%d/%m/%Y %I:%M:%S %p"),
            "jd": local_max_jd,
            "magnitudes": {
                "eclipse": self._zero_int(attr[0]),
                "local_eclipse": self._zero_int(local_disk_magnitude),
                "obscuration": self._zero_int(obscuration),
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
            "visibility": {
                "visible": is_visible,
                "astronomical_visible": astro_visible,
                "unaided_eye_ritual_visible": is_visible,
                "telescope_only": astro_visible and not is_visible,
                "meets_ritual_magnitude": meets_ritual_magnitude,
                "ritual_magnitude_minimum": self.NIRNAY_SOLAR_ECLIPSE_MINIMUM_MAGNITUDE,
                "local_eclipse_type": self._solar_type_from_code(ret_loc)
                if same
                else None,
                "retflag": ret_how,
                "window": self._format_visibility_window(
                    visibility_start if is_visible else None,
                    visibility_end if is_visible else None,
                    tz,
                ),
            },
            "sutak": self._sutak(
                visibility_start, visibility_end, 4, lat, lon, tz, is_visible
            ),
            "ritual_boundary": ritual_boundary,
            "post_eclipse_ritual": self._build_post_eclipse_ritual_payload(
                visibility_end, "Solar", lat, lon, tz, is_visible, ritual_boundary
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
            return 0
        value = (to_jd - from_jd) * 86400.0
        return 0 if value == 0 else value

    def _sutak(
        self, start_jd, end_jd, prahars_before, lat, lon, tz, is_visible
    ) -> dict[str, Any]:
        if not is_visible or start_jd is None or end_jd is None:
            return {
                "applicable": False,
                "reason": "Eclipse not visible at location",
                "reason_key": "eclipse_not_visible_at_location",
                "start_jd": None,
                "end_jd": None,
                "start": None,
                "end": None,
                "relaxed_start_jd": None,
                "relaxed_end_jd": None,
                "relaxed_start": None,
                "relaxed_end": None,
                "duration_hours": 0,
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
                "duration_hours": 0,
            }
        return {
            "applicable": True,
            "start_jd": sutak_start,
            "end_jd": end_jd,
            "start": format_date_time(
                self.sun_service._jd_to_datetime(sutak_start, tz)
            ),
            "end": format_date_time(self.sun_service._jd_to_datetime(end_jd, tz)),
            "profile_key": "standard_sutak",
            "profile_name": "standard Sutak",
            "relaxed_start_jd": relaxed_start,
            "relaxed_end_jd": end_jd,
            "relaxed_start": format_date_time(
                self.sun_service._jd_to_datetime(relaxed_start, tz)
            ),
            "relaxed_end": format_date_time(
                self.sun_service._jd_to_datetime(end_jd, tz)
            ),
            "relaxed_profile_key": "sutak_for_children_elderly_sick",
            "relaxed_profile_name": "Sutak for children, elderly, and the sick",
            "duration_hours": (start_jd - sutak_start) * 24.0,
        }

    def _build_ritual_boundary_payload(
        self, eclipse_kind, visible_start_jd, visible_end_jd, lat, lon, tz, is_visible
    ):
        if not is_visible or visible_start_jd is None or visible_end_jd is None:
            return {
                "type": "not_applicable",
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

        start_sunrise_jd = self._datetime_to_jd(start_sunrise)
        end_sunrise_jd = self._datetime_to_jd(end_sunrise)
        start_sunset_jd = self._datetime_to_jd(start_sunset)
        end_sunset_jd = self._datetime_to_jd(end_sunset)
        grast_uday = (
            visible_start_jd < start_sunrise_jd and visible_end_jd > start_sunrise_jd
        )
        grast_ast = visible_start_jd < end_sunset_jd and visible_end_jd > end_sunset_jd

        if grast_uday and grast_ast:
            boundary_type = "grast_uday_and_grast_ast"
        elif grast_uday:
            boundary_type = "grast_uday"
        elif grast_ast:
            boundary_type = "grast_ast"
        else:
            boundary_type = "ordinary_visible_eclipse"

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

        instruction_text = {
            "lunar_grastodaya": (
                "Lunar Grastodaya: 4-prahar vedha applies. Do not eat on the previous day."
            ),
            "solar_grastodaya": (
                "Solar Grastodaya: stop food from previous night. After eclipse release, "
                "bathe and see the pure sun disc before eating."
            ),
            "lunar_grastasta": (
                "Lunar Grastasta: do not eat that night. Break fast after moonrise again."
            ),
            "solar_grastasta": (
                "Solar Grastasta: do not eat that day or following night. Next day after "
                "sunrise, bathe, see pure sun disc, then eat."
            ),
            "ordinary_visible": (
                "Ordinary Eclipse: Observe standard 9-hour (Lunar) or 12-hour (Solar) Sutak."
            ),
        }[instruction_key]

        is_chudamani_yoga = self._is_chudamani_yoga(eclipse_kind, visible_start_jd, tz)

        return {
            "type": boundary_type,
            "instruction_key": instruction_key,
            "scriptural_instructions": instruction_text,
            "grast_uday": grast_uday,
            "grast_ast": grast_ast,
            "is_chudamani_yoga": is_chudamani_yoga,
            "visible_start_jd": visible_start_jd,
            "visible_start": format_date_time(start),
            "visible_end_jd": visible_end_jd,
            "visible_end": format_date_time(end),
            "sunrise_jd": start_sunrise_jd if grast_uday else end_sunrise_jd,
            "sunset_jd": end_sunset_jd if grast_ast else start_sunset_jd,
            "rule": "visible_at_sunrise_or_sunset_boundary",
        }

    def _build_post_eclipse_ritual_payload(
        self,
        visible_end_jd,
        eclipse_kind,
        lat,
        lon,
        tz,
        is_visible,
        ritual_boundary=None,
    ):
        if ritual_boundary is None:
            ritual_boundary = {}
        if not is_visible or visible_end_jd is None:
            return {
                "applicable": False,
                "snana_required": False,
                "fresh_food_after_eclipse": False,
                "ritual_completion_requirement_key": None,
                "ritual_completion_requirement": None,
            }

        starts_after_jd = visible_end_jd
        completion_requirement_key = "snana_after_moksha_then_fresh_food"

        if bool(ritual_boundary.get("grast_ast")):
            if eclipse_kind == "Solar":
                starts_after_jd = self._next_sunrise_after(
                    visible_end_jd, lat, lon, tz
                )
                completion_requirement_key = (
                    "after_next_sunrise_bathe_see_pure_sun_disc_then_eat"
                )
            else:
                starts_after_jd = (
                    self._next_moonrise_after(visible_end_jd, lat, lon, tz)
                    or visible_end_jd
                )
                completion_requirement_key = "after_moonrise_again_then_eat"
        elif bool(ritual_boundary.get("grast_uday")) and eclipse_kind == "Solar":
            completion_requirement_key = "see_pure_sun_disc_after_moksha_then_eat"

        completion_text = {
            "snana_after_moksha_then_fresh_food": (
                "After eclipse release, bathe and take fresh food."
            ),
            "see_pure_sun_disc_after_moksha_then_eat": (
                "After eclipse release, bathe and eat only after seeing the pure sun disc."
            ),
            "after_next_sunrise_bathe_see_pure_sun_disc_then_eat": (
                "After next sunrise, bathe and eat only after seeing the pure sun disc."
            ),
            "after_moonrise_again_then_eat": (
                "Eat only after the moon rises again."
            ),
        }[completion_requirement_key]

        return {
            "applicable": True,
            "snana_required": True,
            "fresh_food_after_eclipse": True,
            "starts_after_jd": starts_after_jd,
            "starts_after": format_date_time(
                self.sun_service._jd_to_datetime(starts_after_jd, tz)
            ),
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
        day_start = tzinfo.localize(
            datetime.datetime(time.year, time.month, time.day)
        )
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

    def _resolve_sutak_anchors(self, eclipse_start_jd, lat, lon, tz, prahars_before):
        event_start = self.sun_service._jd_to_datetime(eclipse_start_jd, tz)
        boundaries = self._build_prahar_boundaries(event_start, lat, lon, tz)
        count = len(boundaries)
        if count < 2:
            return {"start_jd": None, "relaxed_start_jd": None}

        event_ts = int(event_start.timestamp())
        for boundary in boundaries:
            boundary_ts = int(boundary.timestamp())
            if abs(boundary_ts - event_ts) <= 120:
                event_ts = boundary_ts
                break

        containing_index = None
        for idx in range(count - 1):
            segment_start_ts = int(boundaries[idx].timestamp())
            segment_end_ts = int(boundaries[idx + 1].timestamp())
            if event_ts >= segment_start_ts and event_ts < segment_end_ts:
                containing_index = idx
                break

        if containing_index is None and event_ts == int(
            boundaries[count - 1].timestamp()
        ):
            containing_index = count - 2

        if containing_index is None:
            return {"start_jd": None, "relaxed_start_jd": None}

        start_boundary_index = containing_index - prahars_before
        containing_prahara_duration_jd = self._datetime_to_jd(
            boundaries[containing_index + 1]
        ) - self._datetime_to_jd(boundaries[containing_index])

        return {
            "start_jd": self._datetime_to_jd(boundaries[start_boundary_index])
            if start_boundary_index >= 0
            else None,
            "relaxed_start_jd": eclipse_start_jd - containing_prahara_duration_jd,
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
        duration_seconds = (end - start).total_seconds()
        step_seconds = duration_seconds / parts
        return [
            self._add_float_seconds(start, idx * step_seconds) for idx in range(parts)
        ]

    def _add_float_seconds(self, time, seconds):
        micros = int(math.floor(seconds * 1_000_000 + 0.5))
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

    def _zero_int(self, value):
        return 0 if float(value) == 0.0 else value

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
