import datetime
import json
import logging
import os
from typing import Any, Optional

import pytz

from astrology.core import format_date_time
from astrology.enums import CalendarType
from astrology.panchanga.festival_rules import FESTIVALS
from astrology.panchanga.panchang_service import PanchangService

try:
    from config import PANCHANG_SHANNAVATI_PROFILE
except Exception:  # pragma: no cover
    PANCHANG_SHANNAVATI_PROFILE = "dharma_sindhu"
from astronomy.eclipse_service import EclipseService


class OutputGeneratorService:
    """
    Output Generator Service.
    Centralizes all output array building for festivals, eclipses, today's panchang,
    and combined output.
    Ported 1:1 from PHP panchang-core.
    """

    def __init__(
        self, panchang_service: PanchangService, eclipse_service: EclipseService
    ):
        self.panchang_service = panchang_service
        self.eclipse_service = eclipse_service

    def _calendar_type(self, calendar_type: str | None = None) -> str:
        return calendar_type or self.panchang_service.default_calendar_type()

    def generate_festivals(
        self,
        year: int,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calendar_type: str | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        fest_cal = self.panchang_service.get_festival_year_calendar(
            year=year,
            lat=lat,
            lon=lon,
            tz=tz,
            elevation=elevation,
            calculation_at=None,
            calendar_type=calendar_type,
            selection="all",
        )

        meta = {
            "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
            "type": "festivals",
            "year": year,
            "calendar_type": calendar_type.lower(),
            "locale": "en",
            "location": {
                "city": "Bhuj",
                "country": "IN",
                "latitude": lat,
                "longitude": lon,
                "timezone": tz,
                "elevation": int(elevation)
                if elevation == int(elevation)
                else elevation,
            },
        }

        return {
            "meta": meta,
            "festivals": {
                "title": f"Festivals {year} - All festivals for the entire year",
                "year": year,
                "calendar_type": calendar_type.lower(),
                "locale": "en",
                "festival_day_count": fest_cal["festival_day_count"],
                "festival_entry_count": fest_cal["festival_entry_count"],
                "total_festivals": self._catalog_festival_count(),
                "total_vrats": self._catalog_vrat_count(),
                "by_date": fest_cal["by_date"],
            },
        }

    def generate_festivals_only(
        self,
        year: int,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calendar_type: str | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        fest_cal = self.panchang_service.get_festival_year_calendar(
            year=year,
            lat=lat,
            lon=lon,
            tz=tz,
            elevation=elevation,
            calculation_at=None,
            calendar_type=calendar_type,
            selection="festivals",
        )
        by_date = fest_cal["by_date"]
        return {
            "meta": self._festival_meta(
                "festivals_only", year, calendar_type, lat, lon, tz, elevation
            ),
            "festivals": {
                "title": f"Festivals {year} - Named festivals excluding vrat observances",
                "year": year,
                "calendar_type": calendar_type.lower(),
                "locale": "en",
                "festival_day_count": len(by_date),
                "festival_entry_count": sum(
                    len(entries) for entries in by_date.values()
                ),
                "total_festivals": self._catalog_festival_count(),
                "by_date": by_date,
            },
        }

    def generate_vrats(
        self,
        year: int,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calendar_type: str | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        fest_cal = self.panchang_service.get_festival_year_calendar(
            year=year,
            lat=lat,
            lon=lon,
            tz=tz,
            elevation=elevation,
            calculation_at=None,
            calendar_type=calendar_type,
            selection="vrats",
        )
        compacted = self._extract_recurring_weekday_vrats(fest_cal["by_date"])
        by_date = compacted["by_date"]
        return {
            "meta": self._festival_meta(
                "vrats", year, calendar_type, lat, lon, tz, elevation
            ),
            "vrats": {
                "title": f"Vrats {year} - All vrat observances for the entire year",
                "year": year,
                "calendar_type": calendar_type.lower(),
                "vrat_day_count": compacted["dated_day_count"],
                "vrat_entry_count": compacted["dated_entry_count"],
                "total_vrats": self._catalog_vrat_count(),
                "recurring_weekday_vrats": compacted["recurring_weekday_vrats"],
                "by_date": by_date,
            },
        }

    def _festival_meta(
        self,
        type_name: str,
        year: int,
        calendar_type: str,
        lat: float,
        lon: float,
        tz: str,
        elevation: float,
    ) -> dict[str, Any]:
        return {
            "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
            "type": type_name,
            "year": year,
            "calendar_type": calendar_type.lower(),
            "locale": "en",
            "location": {
                "city": "Bhuj",
                "country": "IN",
                "latitude": lat,
                "longitude": lon,
                "timezone": tz,
                "elevation": int(elevation)
                if elevation == int(elevation)
                else elevation,
            },
        }

    def _filter_by_fasting(
        self, by_date: dict[str, Any], fasting: bool
    ) -> dict[str, Any]:
        filtered = {}
        for date, entries in by_date.items():
            kept = [entry for entry in entries if entry.get("fasting") is fasting]
            if kept:
                filtered[date] = kept
        return filtered

    def _count_unique_identities(
        self,
        by_date: dict[str, Any],
        fasting: bool | None = None,
        recurring_entries: list[dict[str, Any]] | None = None,
    ) -> int:
        identities = set()
        for entries in by_date.values():
            for entry in entries:
                if fasting is not None and entry.get("fasting") is not fasting:
                    continue
                name = str(entry.get("name_key") or entry.get("name") or "").strip()
                if name:
                    identities.add(name)
        for entry in recurring_entries or []:
            if fasting is not None and entry.get("fasting") is not fasting:
                continue
            name = str(entry.get("name_key") or entry.get("name") or "").strip()
            if name:
                identities.add(name)
        return len(identities)

    def _catalog_festival_count(self) -> int:
        identities: set[str] = set()
        for key, definition in FESTIVALS.items():
            if definition.get("fasting", False):
                continue
            # Generic Amavasya expands to weekday identities at emit time.
            if key == "Amavasya":
                identities.update(
                    [
                        "Amavasya",
                        "Somavati Amavasya",
                        "Bhaumavati Amavasya",
                        "Shani Amavasya",
                    ]
                )
                continue
            identities.add(str(definition.get("identity_key") or key))
        return len(identities)

    def _catalog_vrat_count(self) -> int:
        identities = set()
        for key, definition in FESTIVALS.items():
            if not definition.get("fasting", False):
                continue
            if key == "Pradosh Vrat":
                identities.update(
                    [
                        "Ravi Pradosh Vrat",
                        "Soma Pradosh Vrat",
                        "Bhauma Pradosh Vrat",
                        "Budha Pradosh Vrat",
                        "Guru Pradosh Vrat",
                        "Shukra Pradosh Vrat",
                        "Shani Pradosh Vrat",
                    ]
                )
                continue
            identities.add(str(definition.get("identity_key") or key))
        return len(identities)

    def _extract_recurring_weekday_vrats(
        self, by_date: dict[str, Any]
    ) -> dict[str, Any]:
        recurring = {}
        compacted = {}
        dated_entry_count = 0
        for date, entries in by_date.items():
            dated_entries = []
            for index, entry in enumerate(entries):
                basis = entry.get("calculation_basis")
                if isinstance(basis, dict) and basis.get("type") == "weekday":
                    key = str(entry.get("name") or f"weekday_{index}")
                    recurring.setdefault(key, entry)
                    continue
                dated_entries.append(entry)
            if dated_entries:
                compacted[date] = dated_entries
                dated_entry_count += len(dated_entries)
        recurring_values = sorted(
            recurring.values(),
            key=lambda entry: (
                int(
                    entry.get("calculation_basis", {})
                    .get("weekday", {})
                    .get("number", 10**9)
                ),
                str(entry.get("name") or ""),
            ),
        )
        return {
            "recurring_weekday_vrats": recurring_values,
            "by_date": compacted,
            "dated_day_count": len(compacted),
            "dated_entry_count": dated_entry_count,
        }

    def generate_eclipses(
        self, start_year: int, end_year: int, lat: float, lon: float, tz: str
    ) -> dict[str, Any]:
        by_year = {}
        flat = []
        for year in range(start_year, end_year + 1):
            events = self.eclipse_service.get_eclipses_for_year(year, lat, lon, tz)
            by_year[str(year)] = events
            flat.extend(events)

        return {
            "meta": {
                "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
                "type": "eclipses",
                "from_year": start_year,
                "to_year": end_year,
                "calendar_type": self._calendar_type(None).lower(),
                "locale": "en",
                "location": {
                    "latitude": lat,
                    "longitude": lon,
                    "timezone": tz,
                },
            },
            "eclipses": {
                "title": f"Eclipses {start_year}-{end_year} - All eclipses for {end_year - start_year + 1} years",
                "from_year": start_year,
                "to_year": end_year,
                "calendar_type": self._calendar_type(None).lower(),
                "locale": "en",
                "total_eclipse_count": len(flat),
                "by_year": by_year,
                "flat": flat,
            },
        }

    def generate_today_panchang(
        self,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calendar_type: str | None = None,
        current_at: datetime.datetime | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        now = current_at or datetime.datetime.now(pytz.timezone(tz))
        if now.tzinfo is None:
            now = pytz.timezone(tz).localize(now)
        else:
            now = now.astimezone(pytz.timezone(tz))
        today_date = now.date()

        today_details = self.panchang_service.get_day_details(
            date=today_date,
            lat=lat,
            lon=lon,
            tz=tz,
            elevation=elevation,
            calculation_at=now,
            calendar_type=calendar_type,
        )
        today_details = dict(today_details)
        festival_calendar = self.panchang_service.get_festival_year_calendar(
            today_date.year, lat, lon, tz, elevation, None, calendar_type
        )
        festival_date = self._effective_panchang_date(today_details, today_date)
        if festival_date.year != today_date.year:
            festival_calendar = self.panchang_service.get_festival_year_calendar(
                festival_date.year, lat, lon, tz, elevation, None, calendar_type
            )
        festivals_for_today = festival_calendar["by_date"].get(
            festival_date.isoformat(), []
        )
        if festival_date != today_date:
            festivals_for_today = json.loads(
                json.dumps(festivals_for_today, ensure_ascii=False)
            )
            for festival in festivals_for_today:
                resolution = festival.get("resolution")
                if isinstance(resolution, dict):
                    resolution["standard_date"] = today_date.isoformat()
                    resolution["observance_date"] = today_date.isoformat()
        today_details["Festivals"] = festivals_for_today
        yesterday_date = festival_date - datetime.timedelta(days=1)
        tomorrow_date = festival_date + datetime.timedelta(days=1)
        today_details["Shannavati_Shraddha"] = (
            self.panchang_service.festival_service.resolve_shannavati_for_date(
                festival_date,
                self.panchang_service.get_festival_snapshot(
                    festival_date, lat, lon, tz, elevation, now, calendar_type
                ),
                self.panchang_service.get_festival_snapshot(
                    tomorrow_date, lat, lon, tz, elevation, now, calendar_type
                ),
                self.panchang_service.get_festival_snapshot(
                    yesterday_date, lat, lon, tz, elevation, now, calendar_type
                ),
                lambda historical_date: self.panchang_service.get_festival_snapshot(
                    historical_date, lat, lon, tz, elevation, now, calendar_type
                ),
                festivals_for_today,
                str(PANCHANG_SHANNAVATI_PROFILE),
            )
        )
        if isinstance(today_details.get("Resolution_Context"), dict):
            for key in (
                "moonrise_jd",
                "moonset_jd",
                "nakshatra_end_jd",
                "nakshatra_index",
                "nakshatra_start_jd",
                "tithi_intervals",
                "moon_sun_elongation_at_sunset_degrees",
                "moon_illumination_at_sunset_percent",
            ):
                today_details["Resolution_Context"].pop(key, None)
        for key in self._today_detail_excluded_keys():
            today_details.pop(key, None)

        muhurta_eval = self.panchang_service.get_daily_muhurta_evaluation(
            date=today_date,
            lat=lat,
            lon=lon,
            tz=tz,
            current_at=now,
            elevation=elevation,
        )
        period_windows = self.panchang_service.get_calendar_period_windows_range(
            from_year=today_date.year,
            from_month=today_date.month,
            to_year=today_date.year,
            to_month=today_date.month,
            lat=lat,
            lon=lon,
            tz=tz,
            elevation=elevation,
            cal_type=calendar_type,
            fields=[],
        )
        today_details = self._normalize_today_details(today_details)

        return {
            "meta": {
                "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
                "type": "today_panchang",
                "calendar_type": calendar_type.lower(),
                "locale": "en",
                "location": {
                    "city": "Bhuj",
                    "country": "IN",
                    "latitude": lat,
                    "longitude": lon,
                    "timezone": tz,
                    "elevation": int(elevation)
                    if elevation == int(elevation)
                    else elevation,
                },
            },
            "today": {
                "title": "Today's Complete Details - Every single data point from the package",
                "input_now": now.isoformat(),
                "date": today_date.isoformat(),
                "details": today_details,
            },
            "muhurta_evaluation": {
                "scope": "transit_only",
                "notes": [
                    "No natal or person-specific inputs are used.",
                    "Evaluation is derived only from current Panchang and transit state for the configured location/time.",
                ],
                **muhurta_eval,
            },
            "calendar_period_windows": period_windows,
        }

    def generate_month_calendar(
        self,
        year: int,
        month: int,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calendar_type: str | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        cal = self.panchang_service.get_month_calendar(
            year, month, lat, lon, tz, elevation, cal_type=calendar_type
        )
        period_windows = self.panchang_service.get_calendar_period_windows_range(
            from_year=year,
            from_month=month,
            to_year=year,
            to_month=month,
            lat=lat,
            lon=lon,
            tz=tz,
            elevation=elevation,
            cal_type=calendar_type,
            fields=[],
        )

        return {
            "meta": {
                "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
                "year": year,
                "month": month,
                "calendar_type": calendar_type.lower(),
                "locale": "en",
                "location": {
                    "latitude": lat,
                    "longitude": lon,
                    "timezone": tz,
                },
            },
            "calendar": cal,
            "calendar_period_windows": period_windows,
        }

    def _normalize_today_details(self, details: dict[str, Any]) -> dict[str, Any]:
        """Shape today details closer to panchang-core public today.json."""
        details = dict(details)
        for key in ("Moonrise_JD", "Moonset_JD"):
            details.pop(key, None)

        sandhya = details.get("Sandhya")
        if isinstance(sandhya, dict):
            normalized_sandhya = {
                k: sandhya[k]
                for k in (
                    "source",
                    "calculation_basis",
                    "fixed_ghati_minutes",
                    "dynamic_night_ghati_seconds",
                    "sandhya_ghatikas",
                )
                if k in sandhya
            }
            normalized_sandhya.update(
                {
                    k: sandhya[k]
                    for k in (
                        "pratah_sandhya",
                        "madhyahna_sandhya",
                        "sayahna_sandhya",
                    )
                    if k in sandhya
                }
            )
            details["Sandhya"] = normalized_sandhya

        return details

    def generate_calendar_period_windows_range(
        self,
        from_year: int,
        from_month: int,
        to_year: int,
        to_month: int,
        lat: float,
        lon: float,
        tz: str,
        fields: list[str] | None = None,
        elevation: float = 0.0,
        calendar_type: str | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        windows = self.panchang_service.get_calendar_period_windows_range(
            from_year,
            from_month,
            to_year,
            to_month,
            lat,
            lon,
            tz,
            fields or [],
            elevation,
            calendar_type,
        )
        return {
            "meta": {
                "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
                "type": "calendar_period_windows",
                "from_year": from_year,
                "from_month": from_month,
                "to_year": to_year,
                "to_month": to_month,
                "calendar_type": calendar_type.lower(),
                "location": {
                    "latitude": lat,
                    "longitude": lon,
                    "timezone": tz,
                    "elevation": int(elevation)
                    if elevation == int(elevation)
                    else elevation,
                },
            },
            "periods": windows,
        }

    def generate_all(
        self,
        festival_year: int,
        eclipse_start_year: int,
        eclipse_end_year: int,
        lat: float,
        lon: float,
        tz: str,
        elevation: float = 0.0,
        calendar_type: str | None = None,
    ) -> dict[str, Any]:
        calendar_type = self._calendar_type(calendar_type)
        output = {}

        fest_out = self.generate_festivals(
            festival_year, lat, lon, tz, elevation, calendar_type
        )
        output[f"festivals_{festival_year}"] = {
            "title": f"Festivals {festival_year} - All festivals for the entire year",
            **fest_out["festivals"],
        }

        ecl_out = self.generate_eclipses(
            eclipse_start_year, eclipse_end_year, lat, lon, tz
        )
        output[f"eclipses_{eclipse_start_year}_{eclipse_end_year}"] = {
            "title": f"Eclipses {eclipse_start_year}-{eclipse_end_year} - All eclipses for {eclipse_end_year - eclipse_start_year + 1} years",
            **ecl_out["eclipses"],
        }

        today_out = self.generate_today_panchang(lat, lon, tz, elevation, calendar_type)
        output["todays_complete_details"] = today_out["today"]
        output["muhurta_evaluation"] = today_out["muhurta_evaluation"]

        return output

    def _build_meta(self, type_str, tz, lat, lon, elev=0.0, cal_type=None, **kwargs):
        cal_type = self._calendar_type(cal_type)
        meta = {
            "generated_at": datetime.datetime.now(pytz.UTC).isoformat(),
            "type": type_str,
            "location": {
                "latitude": lat,
                "longitude": lon,
                "timezone": tz,
            },
        }
        if type_str != "eclipses":
            meta["calendar_type"] = cal_type.lower()
            meta["location"]["elevation"] = elev

        meta.update(kwargs)
        return meta

    def _today_detail_excluded_keys(self) -> list[str]:
        return [
            "Chogadiya_Table",
            "Daylight_Fivefold",
            "Hora_Table",
            "Karana_Windows",
            "Moon_Sign",
            "Moon_Sign_Index",
            "Moon_Phase",
            "Moonrise",
            "Moonrise_Date",
            "Moonrise_ISO",
            "Moonrise_iso",
            "Moonrise_JD",
            "Moonset",
            "Moonset_Date",
            "Moonset_Day_Relation",
            "Moonset_ISO",
            "Moonset_iso",
            "Moonset_JD",
            "Nakshatra_Padas",
            "Nakshatra_Windows",
            "Sun_Sign",
            "Sun_Sign_Index",
            "Tithi_Windows",
            "Yoga_Windows",
        ]

    def _effective_panchang_date(
        self, details: dict[str, Any], fallback: datetime.date
    ) -> datetime.date:
        sunrise = details.get("Sunrise_iso") or details.get("sunrise_dt")
        if isinstance(sunrise, str):
            for fmt in ("%d/%m/%Y %I:%M:%S %p",):
                try:
                    return datetime.datetime.strptime(sunrise, fmt).date()
                except ValueError:
                    pass
            try:
                return datetime.datetime.fromisoformat(sunrise).date()
            except ValueError:
                pass
        return fallback

    def save_output(self, data: dict[str, Any], filename: str, amanta: bool = True):
        folder = "output/panchanga"
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        logger = logging.getLogger(__name__)
        logger.debug("Saved panchanga output: %s", path)
