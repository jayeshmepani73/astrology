import datetime
import math
import re
from collections.abc import Callable
from typing import Any, Optional

from astrology.core import format_date_time
from astrology.enums import Masa, Nakshatra, Paksha, Rasi, Tithi, Vara
from astrology.panchanga.festival_rule_engine import FestivalRuleEngine
from astrology.panchanga.festival_rules import FESTIVALS, TITHI_VRATAS
from astrology.panchanga.shraddha.shannavati_catalog import ShannavatiCatalog
from astrology.panchanga.shraddha.shannavati_resolver import ShannavatiResolver
from astrology.panchanga.shraddha.shannavati_tradition_profile import (
    ShannavatiTraditionProfile,
)
from astrology.runtime_clock import run_now_utc


class FestivalService:
    """
    Festival Service - Handles resolution of Hindu festivals and daily observances.
    Ported 1:1 from PHP panchang-core's FestivalService.php.
    """

    def __init__(self, rule_engine: FestivalRuleEngine | None = None):
        self.rule_engine = rule_engine if rule_engine else FestivalRuleEngine()
        self.FESTIVALS = FESTIVALS
        self.calendar_type = "amanta"
        self.timezone = "Asia/Kolkata"
        self.shannavati_resolution_cache: dict[str, dict[str, Any]] = {}

    CORE_EN_MONTH_NAMES = [
        "Chaitra",
        "Vaishakha",
        "Jyeshtha",
        "Ashadha",
        "Shravana",
        "Bhadrapada",
        "Ashwin",
        "Kartika",
        "Margashirsha",
        "Pausha",
        "Magha",
        "Phalguna",
    ]

    def resolve_festivals_for_date(
        self,
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None = None,
        fetch_historical: Callable | None = None,
        include_extra_winners: bool = False,
        selection: str = "all",
    ) -> list[dict[str, Any]]:
        festivals = []
        added_keys = {}
        shannavati_membership_ids = None

        tithi = today.get("Tithi")
        if not tithi:
            return []
        tithi_num = int(tithi["index"])
        paksha = tithi["paksha"]
        self.calendar_type = str(
            today.get("Hindu_Calendar", {}).get("Calendar_Type", self.calendar_type)
        ).lower()

        for name, rules in self.expand_festival_rules().items():
            if not self._should_include_festival_rules(rules, selection):
                continue
            if rules.get("resolution_alias_of"):
                continue
            calendar = today.get("Hindu_Calendar", {})
            is_adhika = bool(calendar.get("Is_Adhika", False))
            f_type = str(rules.get("type", "tithi"))

            # Adhika Masa filtering
            adhika_allowed = rules.get("allow_adhika", False) or rules.get(
                "allows_adhika", False
            )
            adhika_only = bool(rules.get("adhika_only", False))

            if f_type == "tithi":
                if is_adhika and not adhika_allowed and not adhika_only:
                    continue
                if not is_adhika and adhika_only:
                    continue

            # Explicit month exclusions (e.g. monthly Hari Jayanti skips Chaitra annual).
            if self.month_rule_excluded(rules, calendar):
                continue

            is_classical = self.uses_classical_resolver(rules)
            is_nakshatra = bool(rules.get("nakshatra_only", False))

            # Month match
            if (
                "month_amanta" in rules
                or "month_purnimanta" in rules
                or rules.get("allowed_months_amanta")
                or rules.get("allowed_months_purnimanta")
            ):
                month_ok = (
                    self.named_amavasya_attributed_month_matches(
                        rules, today, tomorrow, name
                    )
                    if self.is_krishna_amavasya_rule(rules)
                    else (
                        self.month_rule_matches(rules, calendar, name)
                        or self.can_resolve_across_month_boundary(
                            rules,
                            tomorrow.get("Hindu_Calendar", {}),
                            is_classical,
                            name,
                        )
                    )
                )
                if not month_ok:
                    continue

            if is_nakshatra:
                resolved = self.rule_engine.resolve_nakshatra_based_festival(
                    name, rules, date, today, tomorrow
                )
                if (
                    resolved
                    and resolved["observance_date"] == date.isoformat()
                    and name not in added_keys
                    and not self.should_suppress_nakshatra_for_better_sun_sign_candidate(
                        rules, date, today, fetch_historical
                    )
                ):
                    festivals.append(self.build_festival_payload(name, rules, resolved))
                    added_keys[name] = True
                elif yesterday and name not in added_keys:
                    # Do not backfill when today's resolve already chose another day
                    # (e.g. vriddhi_preference=last → tomorrow).
                    if resolved and resolved["observance_date"] != date.isoformat():
                        pass
                    else:
                        res_yest = self.rule_engine.resolve_nakshatra_based_festival(
                            name,
                            rules,
                            date - datetime.timedelta(days=1),
                            yesterday,
                            today,
                        )
                        if (
                            res_yest
                            and res_yest["observance_date"] == date.isoformat()
                            and not self.should_suppress_nakshatra_for_better_sun_sign_candidate(
                                rules, date, today, fetch_historical
                            )
                        ):
                            festivals.append(
                                self.build_festival_payload(name, rules, res_yest)
                            )
                            added_keys[name] = True
            elif is_classical:
                resolved = self.rule_engine.resolve_major_festival(
                    name, rules, date, today, tomorrow, fetch_historical
                )
                if (
                    resolved
                    and resolved["observance_date"] == date.isoformat()
                    and not self.previous_day_already_won_same_pradosh_interval(
                        name, rules, date, today, yesterday, resolved
                    )
                    and not self.reject_resolved_festival_for_day(rules, today)
                    and not self.reject_deepotsav_govardhan_without_preceding_diwali(
                        rules, date, fetch_historical
                    )
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules, resolved))
                    added_keys[name] = True
                elif (
                    yesterday
                    and not bool(rules.get("prefer_growth_before_score", False))
                    and name not in added_keys
                ):
                    res_yest = self.rule_engine.resolve_major_festival(
                        name,
                        rules,
                        date - datetime.timedelta(days=1),
                        yesterday,
                        today,
                        fetch_historical,
                    )
                    if (
                        res_yest
                        and res_yest["observance_date"] == date.isoformat()
                        and not self.reject_resolved_festival_for_day(rules, today)
                        and not self.reject_deepotsav_govardhan_without_preceding_diwali(
                            rules, date, fetch_historical
                        )
                    ):
                        festivals.append(
                            self.build_festival_payload(name, rules, res_yest)
                        )
                        added_keys[name] = True
            elif f_type in {"nth_weekday_in_month", "weekday_in_month"}:
                if (
                    self.matches_weekday_in_lunar_month(
                        date, rules, today, fetch_historical
                    )
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "anvadhan":
                if (
                    self.matches_anvadhan_rule(
                        date, today, tomorrow, yesterday, fetch_historical
                    )
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "day_after_anvadhan":
                day_before_yesterday = (
                    fetch_historical(date - datetime.timedelta(days=2))
                    if fetch_historical is not None
                    else None
                )
                day_after_today = (
                    fetch_historical(date + datetime.timedelta(days=1))
                    if fetch_historical is not None
                    else None
                )
                if (
                    yesterday is not None
                    and self.matches_anvadhan_rule(
                        date - datetime.timedelta(days=1),
                        yesterday,
                        today,
                        day_before_yesterday
                        if isinstance(day_before_yesterday, dict)
                        else None,
                        (
                            lambda lookup_date, cached_day_after_today=day_after_today: (
                                cached_day_after_today
                                if lookup_date == date + datetime.timedelta(days=1)
                                and isinstance(cached_day_after_today, dict)
                                else None
                            )
                        ),
                    )
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "shannavati_membership":
                if shannavati_membership_ids is None:
                    shannavati = self.resolve_shannavati_for_date(
                        date,
                        today,
                        tomorrow,
                        yesterday,
                        fetch_historical,
                        festivals,
                        str(rules.get("shannavati_profile") or "dharma_sindhu"),
                    )
                    shannavati_membership_ids = {
                        str(membership.get("id") or ""): True
                        for membership in (shannavati.get("memberships") or [])
                    }
                membership_id = str(rules.get("shannavati_id") or "")
                membership_prefix = str(rules.get("shannavati_id_prefix") or "")
                matches_membership = (
                    membership_id != "" and membership_id in shannavati_membership_ids
                )
                if not matches_membership and membership_prefix:
                    for candidate_membership_id in shannavati_membership_ids:
                        if str(candidate_membership_id).startswith(membership_prefix):
                            matches_membership = True
                            break
                if matches_membership and name not in added_keys:
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "sheetala_ashtami":
                if (
                    self.matches_sheetala_ashtami_rule(
                        today, tomorrow, yesterday, rules
                    )
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "attukal_pongal":
                if (
                    self.matches_attukal_pongal_rule(today, tomorrow)
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "chapchar_kut":
                if (
                    self.matches_chapchar_kut_rule(date, today, fetch_historical)
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "bhanu_saptami":
                if (
                    self.matches_bhanu_saptami_rule(date, today, tomorrow)
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "kalashtami":
                if (
                    self.matches_kalashtami_rule(today, tomorrow, yesterday)
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif f_type == "solar_sankranti":
                if (
                    self.should_emit_solar_sankranti_today(rules, today, yesterday)
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules))
                    added_keys[name] = True
            elif self.matches_festival_rules(date, rules, tithi_num, paksha, today):
                festivals.append(self.build_festival_payload(name, rules))
                added_keys[name] = True

            if (
                yesterday is not None
                and name not in added_keys
                and self.matches_shifted_vaishnava_ekadashi_name(
                    rules, today, yesterday
                )
            ):
                resolved_shifted = {
                    "festival_name": name,
                    "required_tithi": 11,
                    "paksha": str(
                        rules.get("paksha")
                        or yesterday.get("Tithi", {}).get("paksha", "Shukla")
                    ),
                    "calendar_type": str(
                        today.get("Hindu_Calendar", {}).get("Calendar_Type", "amanta")
                    ),
                    "karmakala_type": str(rules.get("karmakala_type", "arunodaya")),
                    "standard_date": (date - datetime.timedelta(days=1)).isoformat(),
                    "observance_date": date.isoformat(),
                    "observance_note": "Shifted to Dwadashi by Satsangijivan Ekadashi nirnay",
                    "decision": {
                        "winning_reason": "vaishnava_satsangijivan_shifted_named_ekadashi",
                        "ekadashi_selection": (
                            (yesterday.get("Ekadashi_Observance") or {}).get(
                                "ekadashi_vaishnava", {}
                            )
                            or {}
                        ),
                    },
                }
                festivals.append(
                    self.build_festival_payload(name, rules, resolved_shifted)
                )
                added_keys[name] = True

        # Resolve day_after festivals (e.g. Holi after Holika Dahan, Chandan Yatra Begins).
        for item in self.resolve_day_after_festivals(
            date, today, tomorrow, yesterday, fetch_historical, added_keys, selection
        ):
            festivals.append(item["festival"])
            added_keys[item["key"]] = True

        return self._dedupe_alias_festivals(festivals)

    def build_festival_payload(
        self,
        name: str,
        rules: dict[str, Any],
        resolved: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        rules = dict(rules)
        raw_identity = rules.get("identity_key")
        identity_key = (
            raw_identity if isinstance(raw_identity, str) and raw_identity else name
        )
        display_name = name
        if name == "Pradosh Vrat" and resolved and resolved.get("observance_date"):
            day_of_week = (
                datetime.date.fromisoformat(resolved["observance_date"]).weekday() + 1
            ) % 7
            names = {
                0: "Ravi Pradosh Vrat",
                1: "Soma Pradosh Vrat",
                2: "Bhauma Pradosh Vrat",
                3: "Budha Pradosh Vrat",
                4: "Guru Pradosh Vrat",
                5: "Shukra Pradosh Vrat",
                6: "Shani Pradosh Vrat",
            }
            descriptions = {
                0: "Pradosh Vrat falling on a Sunday",
                1: "Pradosh Vrat falling on a Monday",
                2: "Pradosh Vrat falling on a Tuesday",
                3: "Pradosh Vrat falling on a Wednesday",
                4: "Pradosh Vrat falling on a Thursday",
                5: "Pradosh Vrat falling on a Friday",
                6: "Pradosh Vrat falling on a Saturday, highly auspicious for Lord Shiva and Shani",
            }
            weekday_name = names.get(day_of_week)
            rules["description"] = descriptions.get(
                day_of_week, rules.get("description", "")
            )
            rules["deity"] = "Shiva/Shani" if day_of_week == 6 else "Shiva"
            aliases = ["Pradosh Vrat"]
            if weekday_name is not None:
                identity_key = weekday_name
                display_name = weekday_name
                rules["weekday_classifier"] = weekday_name
            if day_of_week == 6:
                aliases.append("Shani Trayodashi")
            rules["aliases"] = aliases

        # Amāvāsyā naming: named → may alias Amavasya; weekday names elevate
        # generic Amavasya only (Mon/Tue/Sat). Never attach Somavati/Shani onto Magha/Darsha.
        if self._is_amavasya_named_observance(name):
            aliases = [str(a) for a in (rules.get("aliases") or [])]
            if name == "Amavasya" and resolved and resolved.get("observance_date"):
                weekday_info = self._amavasya_weekday_classifier(
                    resolved["observance_date"]
                )
                if weekday_info is not None:
                    identity_key = weekday_info["identity"]
                    display_name = weekday_info["identity"]
                    rules["description"] = weekday_info["description"]
                    if weekday_info.get("deity"):
                        rules["deity"] = weekday_info["deity"]
                    aliases = (
                        ["Amavasya", "Amas"]
                        + list(weekday_info.get("extra_aliases") or [])
                        + aliases
                    )
                    rules["weekday_classifier"] = weekday_info["identity"]
                    rules["naming_basis"] = "vaar"
            elif name not in (
                "Amavasya",
                "Darsha Amavasya",
                "Adhika Darsha Amavasya",
            ):
                # Māsa-/event-named may alias → Amavasya.
                # Darsha stays its own technical subset identity.
                aliases.append("Amavasya")
            rules["aliases"] = [
                a
                for a in dict.fromkeys(aliases)
                if a not in (identity_key, display_name)
            ]

        raw_display_name = rules.get("display_name")
        if isinstance(raw_display_name, str) and raw_display_name:
            aliases = list(
                dict.fromkeys(
                    [identity_key, name]
                    + [str(a) for a in (rules.get("aliases") or [])]
                )
            )
            rules["aliases"] = aliases
            display_name = raw_display_name

        out = {
            "name": self._localized_festival_name(display_name),
            "name_key": identity_key,
            "description": self._normalized_description(rules.get("description")),
            "deity": rules.get("deity"),
            "fasting": bool(rules.get("fasting", False)),
            "regions": rules.get("regions", ["Pan-India"]),
            "aliases": self._alias_overrides(
                identity_key, list(rules.get("aliases") or [])
            ),
            "observance_note": resolved.get("observance_note") if resolved else None,
            "calculation_basis": self._build_calculation_basis(rules, resolved),
        }
        if resolved:
            out["resolution"] = self._build_resolution_metadata(resolved)
            if isinstance(resolved.get("decision"), dict):
                out["rules_applied"] = self._localize_decision_metadata(
                    resolved["decision"]
                )
                out = self._with_festival_timing_window(out, resolved)
        return self._strip_english_companion_fields(out)

    def _current_locale(self) -> str:
        try:
            from config import PANCHANGA_LOCALE

            return str(PANCHANGA_LOCALE or "en")
        except Exception:
            return "en"

    def _strip_english_companion_fields(self, payload: Any) -> Any:
        """Remove english_name companion fields from non-English localized payloads."""
        if isinstance(payload, dict):
            out: dict[str, Any] = {}
            for key, value in payload.items():
                if self._current_locale() != "en" and key == "english_name":
                    continue
                out[key] = self._strip_english_companion_fields(value)
            return out
        if isinstance(payload, list):
            return [self._strip_english_companion_fields(v) for v in payload]
        return payload

    def _should_include_festival_rules(
        self, rules: dict[str, Any], selection: str
    ) -> bool:
        normalized = str(selection).lower()
        is_vrat = bool(rules.get("fasting", False))
        if normalized == "all":
            return True
        if normalized == "vrats":
            return is_vrat
        if normalized == "festivals":
            return not is_vrat
        raise ValueError(f"Unknown festival selection: {selection}")

    def default_festival_tradition(self) -> str:
        """Mirror config('panchang.festivals.default_tradition') — panchang-core is Vaishnava."""
        try:
            from config import PANCHANG_DEFAULT_TRADITION

            return str(PANCHANG_DEFAULT_TRADITION or "Vaishnava")
        except Exception:
            try:
                from config import FESTIVAL_DEFAULT_TRADITION

                return str(FESTIVAL_DEFAULT_TRADITION or "Vaishnava")
            except Exception:
                return "Vaishnava"

    def phase_tithi_number_from_details(self, details: dict[str, Any]) -> int:
        """Phase tithi 1..15 (handles Krishna absolute 16..30)."""
        phase = int(
            (details.get("Ekadashi_Observance") or {}).get("phase_tithi_number", 0) or 0
        )
        if 1 <= phase <= 15:
            return phase
        abs_t = int((details.get("Tithi") or {}).get("index", 0) or 0)
        if abs_t <= 0:
            return 0
        return ((abs_t - 1) % 15) + 1

    def reject_resolved_festival_for_day(
        self, rules: dict[str, Any], today: dict[str, Any]
    ) -> bool:
        """Mirror FestivalService::rejectResolvedFestivalForDay (Vaishnava-aware)."""
        tradition = self.default_festival_tradition()
        is_vaishnava_mode = tradition.lower() == "vaishnava"
        rule_tithi = rules.get("tithi", 0)
        rule_tithis = (
            [int(t) for t in rule_tithi if t is not None]
            if isinstance(rule_tithi, list)
            else [int(rule_tithi or 0)]
        )
        is_ekadashi_rule = 11 in rule_tithis and (
            bool(rules.get("fasting", False))
            or bool(rules.get("ekadashi_nirnay_table", False))
        )

        # Named Ekadashi must land on the same civil day as ISKCON / Vaishnava fasting.
        # Only enforce when snapshot has an explicit Vaishnava decision (kshaya may leave it empty).
        if is_vaishnava_mode and is_ekadashi_rule:
            vaishnava = (today.get("Ekadashi_Observance") or {}).get(
                "ekadashi_vaishnava"
            ) or {}
            fasting_day = str(vaishnava.get("fasting_day") or "")
            if fasting_day and fasting_day != "Today":
                return True

        if bool(rules.get("require_vaishnava_ekadashi_today", False)):
            vaishnava = (today.get("Ekadashi_Observance") or {}).get(
                "ekadashi_vaishnava"
            ) or {}
            if str(vaishnava.get("fasting_day") or "") == "Today":
                return False
            parana = (today.get("Ekadashi_Observance") or {}).get("parana")
            phase = self.phase_tithi_number_from_details(today)
            return parana is None or parana == [] or parana == {} or phase != 12

        return False

    def matches_shifted_vaishnava_ekadashi_name(
        self,
        rules: dict[str, Any],
        today: dict[str, Any],
        yesterday: dict[str, Any] | None,
    ) -> bool:
        """Mirror FestivalService::matchesShiftedVaishnavaEkadashiName (PHP)."""
        if yesterday is None:
            return False

        rule_tithi = rules.get("tithi", 0)
        rule_tithis = rule_tithi if isinstance(rule_tithi, list) else [rule_tithi]
        is_ekadashi_rule = 11 in [int(t) for t in rule_tithis if t is not None] and (
            bool(rules.get("fasting", False))
            or bool(rules.get("ekadashi_nirnay_table", False))
            or bool(rules.get("require_vaishnava_ekadashi_today", False))
        )
        if not is_ekadashi_rule:
            return False

        yesterday_vaishnava = (yesterday.get("Ekadashi_Observance") or {}).get(
            "ekadashi_vaishnava", {}
        ) or {}
        yesterday_fasting = str(yesterday_vaishnava.get("fasting_day") or "")
        if yesterday_fasting not in ("Tomorrow_Mahadvadashi", "Tomorrow"):
            return False

        today_phase_tithi = self.phase_tithi_number_from_details(today)
        yesterday_phase_tithi = self.phase_tithi_number_from_details(yesterday)
        if yesterday_phase_tithi != 11 or today_phase_tithi not in (11, 12):
            return False
        if yesterday_fasting == "Tomorrow":
            today_vaishnava = (today.get("Ekadashi_Observance") or {}).get(
                "ekadashi_vaishnava", {}
            ) or {}
            today_is_fast = str(today_vaishnava.get("fasting_day") or "") == "Today"
            if not today_is_fast and today_phase_tithi != 12:
                return False

        yesterday_paksha = str(yesterday.get("Tithi", {}).get("paksha", ""))
        if (
            "paksha" in rules
            or "paksha_amanta" in rules
            or "paksha_purnimanta" in rules
        ):
            rule_paksha = self.resolve_rule_paksha_for_calendar(
                rules, yesterday.get("Hindu_Calendar", {}), "Shukla"
            )
            if rule_paksha == "Both":
                rule_pakshas = ["Shukla", "Krishna"]
            elif isinstance(rule_paksha, list):
                rule_pakshas = rule_paksha
            else:
                rule_pakshas = [rule_paksha]
            if yesterday_paksha not in rule_pakshas:
                return False

        has_month_rule = (
            "month_amanta" in rules
            or "month_purnimanta" in rules
            or bool(rules.get("allowed_months_amanta"))
            or bool(rules.get("allowed_months_purnimanta"))
        )
        if (
            has_month_rule
            and not self.month_rule_matches(rules, yesterday.get("Hindu_Calendar", {}))
            and not self.month_rule_matches(rules, today.get("Hindu_Calendar", {}))
        ):
            return False

        if bool(rules.get("adhika_only", False)):
            return bool(
                today.get("Hindu_Calendar", {}).get("Is_Adhika", False)
            ) or bool(yesterday.get("Hindu_Calendar", {}).get("Is_Adhika", False))

        return True

    def previous_day_already_won_same_pradosh_interval(
        self,
        name: str,
        rules: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        yesterday: dict[str, Any] | None,
        resolved: dict[str, Any],
    ) -> bool:
        """Suppress adjacent duplicate when yesterday already won the same target tithi interval."""
        if yesterday is None:
            return False

        is_pradosh = bool(rules.get("pradosh_truth_table", False)) or (
            hasattr(self.rule_engine, "is_pradosh_rule")
            and self.rule_engine.is_pradosh_rule(rules)
        )
        prefer_first = bool(rules.get("prefer_first_karmakala", False)) or (
            str(rules.get("vriddhi_preference", "")) == "first"
            and bool(rules.get("prefer_growth_before_score", False))
        )
        is_diwali = bool(rules.get("diwali_truth_table", False)) or bool(
            rules.get("darsha_amavasya_aparahna_table", False)
        )
        if not is_pradosh and not prefer_first and not is_diwali:
            return False

        previous_resolved = self.rule_engine.resolve_major_festival(
            name, rules, date - datetime.timedelta(days=1), yesterday, today
        )
        if (
            previous_resolved is None
            or previous_resolved.get("observance_date")
            != (date - datetime.timedelta(days=1)).isoformat()
        ):
            return False

        current_start = resolved.get("target_tithi_start_jd")
        current_end = resolved.get("target_tithi_end_jd")
        previous_start = previous_resolved.get("target_tithi_start_jd")
        previous_end = previous_resolved.get("target_tithi_end_jd")
        if None in (current_start, current_end, previous_start, previous_end):
            return False

        try:
            return (
                abs(float(current_start) - float(previous_start)) < 1e-7
                and abs(float(current_end) - float(previous_end)) < 1e-7
            )
        except (TypeError, ValueError):
            return False

    @staticmethod
    def _is_amavasya_named_observance(name: str) -> bool:
        if name in ("Amavasya", "Darsha Amavasya", "Adhika Darsha Amavasya"):
            return True
        return (
            name.endswith("Amavasya")
            or name.endswith("Amavasai")
            or name == "Aadi Amavasya (Karkidaka Vavu)"
        )

    @staticmethod
    def _amavasya_weekday_classifier(observance_date: str) -> dict[str, Any] | None:
        """Genuine weekday Amavasya names — Monday / Tuesday / Saturday only."""
        try:
            day = datetime.date.fromisoformat(str(observance_date)[:10])
        except ValueError:
            return None
        # Match PHP/Carbon: Sunday=0 … Saturday=6
        day_of_week = (day.weekday() + 1) % 7
        if day_of_week == 1:
            return {
                "identity": "Somavati Amavasya",
                "description": "Amavasya falling on Monday (Somavar), dedicated to Shiva and Parvati; auspicious for marital longevity, holy baths and pitru tarpan.",
                "deity": "Shiva/Parvati",
                "extra_aliases": ["Somvati Amavasya"],
            }
        if day_of_week == 2:
            return {
                "identity": "Bhaumavati Amavasya",
                "description": "Amavasya falling on Tuesday (Mangalvar / Bhauma), associated with Hanuman and Mangal remedies including debt relief.",
                "deity": "Hanuman/Mangal",
                "extra_aliases": ["Bhauma Amavasya"],
            }
        if day_of_week == 6:
            return {
                "identity": "Shani Amavasya",
                "description": "Amavasya falling on Saturday (Shanivar), dedicated to Lord Shani; preferred for Sade Sati / Dhaiya remedies and Saturn-related discipline.",
                "deity": "Shani",
                "extra_aliases": ["Shanichari Amavasya"],
            }
        return None

    def _alias_overrides(self, name: str, aliases: list[str]) -> list[str]:
        overrides = {
            "Goga Navami": ["Gugga Naumi", "Shri Goga Navami"],
            "Subrahmanya Shashti (Champa Shashthi)": ["Champa Shashthi"],
        }
        return overrides.get(name, aliases)

    def _localized_festival_name(self, name: str) -> str:
        """EN display labels aligned with panchang-core Localization Festival map."""
        labels = {
            "Kachchhi Halari Ashadhi Varsharambh": "Kachchhi & Halari Ashadhi New Year",
            "Bhagavat Saptah Prarambh": "Bhagavat Saptah Begins",
            "Bhagavat Saptah Samapt": "Bhagavat Saptah Ends",
        }
        return labels.get(name, name)

    def _dedupe_alias_festivals(
        self, festivals: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """Port of FestivalService::dedupeAliasFestivals (PHP panchang-core)."""
        keys_to_remove: set[int] = set()

        for index, fest in enumerate(festivals):
            name = str(fest.get("name") or "")
            key = str(fest.get("name_key") or name)
            aliases = list(fest.get("aliases") or [])
            fasting = bool(fest.get("fasting", False))

            for other_index, other in enumerate(festivals):
                if index == other_index:
                    continue

                other_name = str(other.get("name") or "")
                other_key = str(other.get("name_key") or other_name)
                other_aliases = list(other.get("aliases") or [])
                other_fasting = bool(other.get("fasting", False))

                # Never collapse festival vs vrat.
                if fasting != other_fasting:
                    continue

                # Same canonical identity twice on one day → drop later payload.
                if key != "" and key == other_key:
                    if index > other_index:
                        keys_to_remove.add(index)
                    continue

                alias_hit = (
                    other_name in aliases
                    or other_key in aliases
                    or name in other_aliases
                    or key in other_aliases
                )
                if not alias_hit:
                    continue

                # Prefer month-named Sankashti over generic family root.
                if (
                    key == "Sankashti Chaturthi"
                    and "Sankashti" in other_key
                    and other_key != key
                ):
                    keys_to_remove.add(index)
                    continue
                if (
                    other_key == "Sankashti Chaturthi"
                    and "Sankashti" in key
                    and key != other_key
                ):
                    keys_to_remove.add(other_index)
                    continue

                self_is_canonical = key == name or (
                    key != "" and key not in other_aliases
                )
                other_is_canonical = other_key == other_name or (
                    other_key != "" and other_key not in aliases
                )

                if self_is_canonical and not other_is_canonical:
                    keys_to_remove.add(other_index)
                elif (not self_is_canonical) and other_is_canonical:
                    keys_to_remove.add(index)
                elif len(aliases) < len(other_aliases):
                    keys_to_remove.add(other_index)
                elif len(other_aliases) < len(aliases):
                    keys_to_remove.add(index)
                elif index > other_index:
                    keys_to_remove.add(index)

        merged = [fest for i, fest in enumerate(festivals) if i not in keys_to_remove]

        has_vinayaka = any(
            str(f.get("name_key") or f.get("name") or "") == "Vinayaka Chaturthi"
            for f in merged
        )
        if has_vinayaka:
            merged = [
                f
                for f in merged
                if str(f.get("name_key") or f.get("name") or "") != "Vinayaki Chaturthi"
            ]

        return merged

    def _build_calculation_basis(
        self, rules: dict[str, Any], resolved: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        resolved = resolved or {}
        paksha = rules.get("paksha", resolved.get("paksha"))
        nak = rules.get("nakshatra", resolved.get("required_nakshatra"))
        family_key = rules.get("family")
        name_classifier = rules.get("name_classifier")
        inherit_from = rules.get("inherit_decision_from")
        document_status = rules.get("document_status")
        tithi_boundary_rule = rules.get("tithi_boundary_rule")

        def _safe_rule_flag(method_name: str) -> bool:
            method = getattr(self.rule_engine, method_name, None)
            if not callable(method):
                return False
            try:
                return bool(method(rules))
            except Exception:
                return False

        is_ekadashi_table = bool(rules.get("ekadashi_nirnay_table")) or _safe_rule_flag(
            "is_ekadashi_nirnay_rule"
        )
        is_pradosh_table = bool(rules.get("pradosh_truth_table")) or _safe_rule_flag(
            "is_pradosh_rule"
        )
        is_sankashti_table = bool(
            rules.get("sankashti_truth_table")
        ) or _safe_rule_flag("is_sankashti_rule")
        basis = {
            "type": rules.get("type", "tithi"),
            "type_name": self._localized_string(rules.get("type", "tithi")),
            "basis": self._infer_festival_basis(rules),
            "basis_name": self._localized_string(self._infer_festival_basis(rules)),
            "resolver": rules.get("resolver"),
            "family": self._localized_string(family_key),
            "family_key": family_key,
            "name_classifier": name_classifier,
            "name_classifier_key": name_classifier,
            "inherit_decision_from": inherit_from,
            "inherit_decision_from_key": inherit_from,
            "document_status": self._localized_string(document_status),
            "document_status_key": document_status,
            "paksha": paksha,
            "paksha_name": self._localized_paksha_name(paksha),
            "paksha_amanta": rules.get("paksha_amanta"),
            "paksha_amanta_name": self._localized_paksha_name(
                rules.get("paksha_amanta")
            ),
            "paksha_purnimanta": rules.get("paksha_purnimanta"),
            "paksha_purnimanta_name": self._localized_paksha_name(
                rules.get("paksha_purnimanta")
            ),
            "karmakala_type": rules.get(
                "karmakala_type", resolved.get("karmakala_type")
            ),
            "karmakala_type_name": self._localized_string(
                rules.get("karmakala_type", resolved.get("karmakala_type"))
            ),
            "ritual_kala_type": rules.get("ritual_kala_type"),
            "ritual_kala_type_name": self._localized_string(
                rules.get("ritual_kala_type")
            ),
            "strict_karmakala": rules.get("strict_karmakala"),
            "strict_dashami_vedha": rules.get("strict_dashami_vedha"),
            "require_sunrise_vyapini": rules.get("require_sunrise_vyapini"),
            "require_previous_tithi_at": rules.get("require_previous_tithi_at"),
            "vriddhi_preference": rules.get("vriddhi_preference"),
            "prefer_first_karmakala": rules.get("prefer_first_karmakala"),
            "prefer_full_karmakala_coverage": rules.get(
                "prefer_full_karmakala_coverage"
            ),
            "prefer_nakshatra": rules.get("prefer_nakshatra"),
            "prefer_nakshatra_window": rules.get("prefer_nakshatra_window"),
            "require_nakshatra_window": rules.get("require_nakshatra_window"),
            "avoid_bhadra_mukha": rules.get("avoid_bhadra_mukha"),
            "prefer_bhadra_puchha": rules.get("prefer_bhadra_puchha"),
            "chandradarshan_nishedh": rules.get("chandradarshan_nishedh"),
            "chandra_darshana_visibility_model": rules.get(
                "chandra_darshana_visibility_model"
            ),
            "chandra_darshana_visibility_model_name": self._localized_string(
                rules.get("chandra_darshana_visibility_model")
            ),
            "chandra_darshana_visibility_basis": rules.get(
                "chandra_darshana_visibility_basis"
            ),
            "chandra_darshana_visibility_basis_name": self._localized_string(
                rules.get("chandra_darshana_visibility_basis")
            ),
            "ekadashi_nirnay_table": True if is_ekadashi_table else None,
            "pradosh_truth_table": True if is_pradosh_table else None,
            "sankashti_truth_table": True if is_sankashti_table else None,
            "vinayaki_chaturthi_truth_table": rules.get(
                "vinayaki_chaturthi_truth_table"
            ),
            "masik_janmashtami_truth_table": rules.get("masik_janmashtami_truth_table"),
            "weekday_classifier_after_resolution": rules.get(
                "weekday_classifier_after_resolution"
            ),
            "weekday_classifier": (
                self._localized_festival_name(rules["weekday_classifier"])
                if isinstance(rules.get("weekday_classifier"), str)
                else None
            ),
            "weekday_classifier_key": rules.get("weekday_classifier"),
            "naming_basis": rules.get("naming_basis"),
            "naming_basis_name": self._localized_string(rules.get("naming_basis")),
            "ekadesha_coverage_allowed": rules.get("ekadesha_coverage_allowed"),
            "deepotsav_sequence": rules.get("deepotsav_sequence"),
            "location_sensitive": rules.get("location_sensitive"),
            "sect_specific": rules.get("sect_specific"),
            "tradition_profile": self._localized_string(rules.get("tradition_profile")),
            "tradition_profile_key": rules.get("tradition_profile"),
            "ritual_profile": self._localized_string(rules.get("ritual_profile")),
            "ritual_profile_key": rules.get("ritual_profile"),
            "worship_profile": self._localized_string(rules.get("worship_profile")),
            "worship_profile_key": rules.get("worship_profile"),
            "fasting_guidance": self._localized_string(
                rules.get("fasting_guidance_key")
            ),
            "fasting_guidance_key": rules.get("fasting_guidance_key"),
            "tithi_options": rules.get("tithi_options"),
            "prefer_higher_tithi_option": rules.get("prefer_higher_tithi_option"),
            "rule_convention": self._localized_string(rules.get("rule_convention")),
            "rule_convention_key": rules.get("rule_convention"),
            "tithi_boundary_rule": tithi_boundary_rule,
            "tithi_boundary_rule_name": self._localized_string(
                f"tithi_boundary_{tithi_boundary_rule}" if tithi_boundary_rule else None
            ),
            "dual_day_rule": self._localized_string(rules.get("dual_day_rule")),
            "dual_day_rule_key": rules.get("dual_day_rule"),
            "govatsa_equal_pradosha_preference": rules.get(
                "govatsa_equal_pradosha_preference"
            ),
            "vijaya_kaal_primary": rules.get("vijaya_kaal_primary"),
            "gujarati_special_case": rules.get("gujarati_special_case"),
            "after_sunset_next_day_punya_rule": rules.get(
                "after_sunset_next_day_punya_rule"
            ),
            "reject_anumati_purnima": rules.get("reject_anumati_purnima"),
            "preferred_nakshatra": self._localized_nakshatra_name(nak)
            if isinstance(nak, str) and nak
            else None,
            "preferred_nakshatra_key": rules.get("nakshatra"),
            "nakshatra_only": rules.get("nakshatra_only"),
            "adhika": self._format_adhika_rule(rules),
            "parent_festival": rules.get("parent_festival"),
            "parent_festival_key": rules.get("parent_festival"),
            "calendar_rule": self._format_calendar_rule_metadata(
                rules.get("calendar_rule")
            ),
            "astronomy_rule": self._format_astronomy_rule_metadata(
                rules.get("astronomy_rule")
            ),
            "resolution_policy": self._format_resolution_policy_metadata(
                rules.get("resolution_policy")
            ),
            "ritual_layers": self._format_ritual_layers_metadata(
                rules.get("ritual_layers")
            ),
            "source_refs": rules.get("source_refs"),
            "source_evidence": rules.get("source_evidence"),
            "unresolved_conditions": rules.get("unresolved_conditions"),
        }
        tithi = rules.get("tithi", resolved.get("required_tithi"))
        if tithi is not None:
            basis["tithi"] = self._format_tithi_rule(tithi, paksha)
        if "month_amanta" in rules or "month_purnimanta" in rules:
            calendar_type = (
                "purnimanta"
                if str(self.calendar_type).lower() == "purnimanta"
                else "amanta"
            )
            field = (
                "month_purnimanta" if calendar_type == "purnimanta" else "month_amanta"
            )
            fallback = (
                "month_amanta" if field == "month_purnimanta" else "month_purnimanta"
            )
            month = rules.get(field) or rules.get(fallback)
            basis["month"] = {
                "calendar_type": calendar_type,
                "value": month,
                "value_key": month,
                "name": month,
            }
        if "rashi" in rules:
            idx = int(rules["rashi"])
            sign = Rasi(idx)
            basis["solar_rashi"] = {
                "index": idx,
                "number": idx + 1,
                "name": sign.get_name(),
                "english_name": sign.name,
                "symbol": self._rasi_symbol(idx),
            }
        if nak:
            basis["nakshatra"] = (
                self._localized_nakshatra_name(nak) if isinstance(nak, str) else nak
            )
            basis["nakshatra_key"] = nak
        if "month" in rules and "day" in rules:
            basis["fixed_date"] = {"month": rules["month"], "day": rules["day"]}
        if "weekday" in rules:
            number = int(rules["weekday"])
            basis["weekday"] = {
                "number": number,
                "name": Vara(number).get_name(),
                "english_name": Vara(number).get_name(),
            }
        if rules.get("type") == "day_after":
            basis["relative_day"] = {
                "days_after": rules.get("days_after", 1),
                "parent_festival": rules.get("parent_festival"),
                "parent_festival_key": rules.get("parent_festival"),
                "parent_festival_name": rules.get("parent_festival"),
            }
        return self._filter_empty_metadata(basis)

    def _format_calendar_rule_metadata(
        self, rule: dict[str, Any] | None
    ) -> dict[str, Any] | None:
        if not isinstance(rule, dict) or not rule:
            return None
        paksha = rule.get("paksha")
        paksha_amanta = rule.get("paksha_amanta")
        paksha_purnimanta = rule.get("paksha_purnimanta")
        return self._filter_empty_metadata(
            {
                "tithi": self._format_tithi_rule(rule.get("tithi"), paksha),
                "paksha": paksha,
                "paksha_name": self._localized_paksha_name(paksha),
                "paksha_amanta": paksha_amanta,
                "paksha_amanta_name": self._localized_paksha_name(paksha_amanta),
                "paksha_purnimanta": paksha_purnimanta,
                "paksha_purnimanta_name": self._localized_paksha_name(
                    paksha_purnimanta
                ),
                "month_amanta": rule.get("month_amanta"),
                "month_amanta_name": rule.get("month_amanta"),
                "month_purnimanta": rule.get("month_purnimanta"),
                "month_purnimanta_name": rule.get("month_purnimanta"),
            }
        )

    def _format_astronomy_rule_metadata(
        self, rule: dict[str, Any] | None
    ) -> dict[str, Any] | None:
        if not isinstance(rule, dict) or not rule:
            return None
        nak = rule.get("nakshatra")
        return self._filter_empty_metadata(
            {
                "nakshatra": self._localized_nakshatra_name(nak)
                if isinstance(nak, str) and nak
                else nak,
                "nakshatra_key": nak,
                "require_sunrise_vyapini": rule.get("require_sunrise_vyapini"),
                "sunrise_reference": rule.get("sunrise_reference"),
                "sunrise_reference_name": self._localized_string(
                    rule.get("sunrise_reference")
                ),
            }
        )

    def _format_resolution_policy_metadata(
        self, policy: dict[str, Any] | None
    ) -> dict[str, Any] | None:
        if not isinstance(policy, dict) or not policy:
            return None
        return self._filter_empty_metadata(
            {
                "vriddhi_preference": policy.get("vriddhi_preference"),
                "kshaya_policy": policy.get("kshaya_policy"),
                "kshaya_policy_name": self._localized_string(
                    policy.get("kshaya_policy")
                ),
                "dual_day_rule": policy.get("dual_day_rule"),
                "dual_day_rule_name": self._localized_string(
                    policy.get("dual_day_rule")
                ),
            }
        )

    def _format_ritual_layers_metadata(
        self, layers: list[Any] | None
    ) -> list[dict[str, Any]] | None:
        if not isinstance(layers, list) or not layers:
            return None
        formatted: list[dict[str, Any]] = []
        for layer in layers:
            if not isinstance(layer, str) or not layer:
                continue
            formatted.append({"key": layer, "name": self._localized_string(layer)})
        return formatted or None

    def _build_resolution_metadata(self, resolved: dict[str, Any]) -> dict[str, Any]:
        allowed = [
            "festival_name",
            "required_tithi",
            "required_nakshatra",
            "paksha",
            "karmakala_type",
            "tithi_at_karmakala_today",
            "tithi_at_karmakala_tomorrow",
            "tithi_coverage_seconds_today",
            "tithi_coverage_seconds_tomorrow",
            "tithi_at_sunrise_today",
            "tithi_at_sunrise_tomorrow",
            "is_tithi_vriddhi",
            "is_tithi_kshaya",
            "target_tithi_start_jd",
            "target_tithi_end_jd",
            "standard_date",
            "observance_date",
            "observance_note",
            "decision",
        ]
        out = {k: resolved[k] for k in allowed if k in resolved}
        if "festival_name" in out:
            raw_name = str(out["festival_name"])
            out["festival_name_key"] = raw_name
            out["festival_name"] = self._localized_festival_name(raw_name)
            out["festival_name_localized"] = out["festival_name"]
        if "paksha" in out:
            out["paksha_name"] = self._localized_paksha_name(out["paksha"])
        if "karmakala_type" in out:
            out["karmakala_type_name"] = self._localized_string(out["karmakala_type"])
        if "required_nakshatra" in out:
            raw = str(out["required_nakshatra"])
            out["required_nakshatra_key"] = raw
            out["required_nakshatra"] = self._localized_nakshatra_name(raw)
            out["required_nakshatra_name"] = out["required_nakshatra"]
        if isinstance(out.get("decision"), dict):
            out["decision"] = self._localize_decision_metadata(out["decision"])
        return self._filter_empty_metadata(out)

    def _with_festival_timing_window(
        self, festival: dict[str, Any], resolved: dict[str, Any]
    ) -> dict[str, Any]:
        visibility_window = resolved.get("visibility_window")
        if not isinstance(visibility_window, dict):
            return festival

        start_jd = visibility_window.get("start_jd")
        end_jd = visibility_window.get("end_jd")
        if start_jd is None or end_jd is None:
            return festival

        start_jd = float(start_jd)
        end_jd = float(end_jd)
        if end_jd <= start_jd:
            return festival

        if not self.timezone:
            return festival

        start = self._jd_to_local_datetime(start_jd)
        end = self._jd_to_local_datetime(end_jd)
        seconds = max(0.0, (end_jd - start_jd) * 86400.0)
        start_display = self._format_festival_window_time(start)
        end_display = self._format_festival_window_time(end)
        window = {
            "type": "moon_visibility",
            "type_name": self._localized_string("chandra_darshana_visibility"),
            "display": f"{start_display} to {end_display}",
            "start": start_display,
            "end": end_display,
            "start_iso": format_date_time(start),
            "end_iso": format_date_time(end),
            "start_jd": start_jd,
            "end_jd": end_jd,
            "duration_seconds": seconds,
            "duration_minutes": seconds / 60.0,
            "duration_min": self._format_festival_duration(seconds),
        }
        festival["visibility_window"] = window
        festival["observance_window"] = dict(window)
        return festival

    def _format_festival_window_time(self, value: datetime.datetime) -> str:
        return value.strftime("%I:%M %p")

    def _jd_to_local_datetime(self, jd: float) -> datetime.datetime:
        import pytz

        unix_seconds = (jd - 2440587.5) * 86400.0
        whole_seconds = int(unix_seconds)
        microseconds = int(round((unix_seconds - whole_seconds) * 1_000_000))
        if microseconds >= 1_000_000:
            whole_seconds += 1
            microseconds -= 1_000_000
        elif microseconds < 0:
            whole_seconds -= 1
            microseconds += 1_000_000

        return (
            datetime.datetime.fromtimestamp(whole_seconds, tz=datetime.UTC)
            .replace(microsecond=microseconds)
            .astimezone(pytz.timezone(self.timezone))
        )

    def _format_festival_duration(self, seconds: float) -> str:
        rounded = int(round(seconds))
        hours = rounded // 3600
        minutes = (rounded % 3600) // 60
        remaining_seconds = rounded % 60
        parts = []
        if hours > 0:
            parts.append(f"{hours}h")
        if minutes > 0 or (hours > 0 and remaining_seconds > 0):
            parts.append(f"{minutes}m")
        if remaining_seconds > 0 or not parts:
            parts.append(f"{remaining_seconds}s")
        return " ".join(parts)

    def _format_tithi_rule(self, rule_tithi: Any, paksha: Any) -> dict[str, Any]:
        numbers = [
            int(x)
            for x in (rule_tithi if isinstance(rule_tithi, list) else [rule_tithi])
        ]
        paksha_name = paksha if isinstance(paksha, str) and paksha else None
        absolute = [
            (n + 15 if paksha_name == "Krishna" and n <= 15 else n) for n in numbers
        ]
        return self._filter_empty_metadata(
            {
                "numbers": numbers,
                "paksha": paksha_name,
                "paksha_name": self._localized_paksha_name(paksha_name),
                "absolute_numbers": absolute,
                "names": [
                    Tithi(n).get_name() if 1 <= n <= 30 else None for n in absolute
                ],
            }
        )

    def _format_adhika_rule(self, rules: dict[str, Any]) -> dict[str, Any] | None:
        if not any(
            k in rules for k in ("allow_adhika", "allows_adhika", "adhika_only")
        ):
            return None
        return self._filter_empty_metadata(
            {
                "allow_adhika": rules.get("allow_adhika"),
                "allows_adhika": rules.get("allows_adhika"),
                "adhika_only": rules.get("adhika_only"),
            }
        )

    def _localize_decision_metadata(self, decision: dict[str, Any]) -> dict[str, Any]:
        decision = dict(decision)
        if "winning_reason" in decision:
            raw = str(decision["winning_reason"])
            decision["winning_reason_key"] = raw
            decision["winning_reason"] = self._localized_string(raw)
            decision["winning_reason_name"] = decision["winning_reason"]
        if "parent_festival" in decision:
            raw = str(decision["parent_festival"])
            decision["parent_festival_key"] = raw
            decision["parent_festival_name"] = raw
        if "nakshatra_name" in decision:
            raw = str(decision["nakshatra_name"])
            decision["nakshatra_name_key"] = raw
            decision["nakshatra_name"] = self._localized_nakshatra_name(raw)
            decision["nakshatra_name_localized"] = decision["nakshatra_name"]
        if decision.get("preferred_nakshatra") is not None:
            raw = str(decision["preferred_nakshatra"])
            decision["preferred_nakshatra_key"] = raw
            decision["preferred_nakshatra"] = self._localized_nakshatra_name(raw)
            decision["preferred_nakshatra_name"] = decision["preferred_nakshatra"]
        if isinstance(decision.get("bhadra_decision"), dict):
            bhadra = dict(decision["bhadra_decision"])
            if bhadra.get("reason") is not None:
                raw = str(bhadra["reason"])
                bhadra["reason_key"] = raw
                bhadra["reason"] = self._localized_string(raw)
                bhadra["reason_name"] = bhadra["reason"]
            decision["bhadra_decision"] = bhadra
        return self._normalize_whole_floats(decision)

    def _normalize_whole_floats(self, data: Any) -> Any:
        return self._normalize_whole_floats_with_key(data)

    def _normalize_whole_floats_with_key(
        self, data: Any, key: str | None = None
    ) -> Any:
        if (
            isinstance(data, float)
            and data.is_integer()
            and key
            not in {
                "minimum_post_sunrise_purnima_seconds",
                "minimum_post_sunrise_purnima_minutes",
                "day_muhurta_seconds",
                "day_muhurta_minutes",
                "dinamana_seconds",
            }
        ):
            return int(data)
        if isinstance(data, dict):
            return {
                k: self._normalize_whole_floats_with_key(v, k) for k, v in data.items()
            }
        if isinstance(data, list):
            return [self._normalize_whole_floats_with_key(v, key) for v in data]
        return data

    def _localized_paksha_name(self, paksha: Any) -> str | None:
        if not isinstance(paksha, str) or not paksha:
            return None
        if paksha == "Shukla":
            return Paksha.Shukla.get_name()
        if paksha == "Krishna":
            return Paksha.Krishna.get_name()
        return self._localized_string(paksha)

    def _localized_nakshatra_name(self, nakshatra: str) -> str:
        return {"Dhanishtha": "Dhanishta", "Svati": "Swati", "Ashvini": "Ashwini"}.get(
            nakshatra, nakshatra
        )

    def _localized_string(self, value: Any) -> str | None:
        if not isinstance(value, str) or not value:
            return None
        try:
            from astrology.panchanga.pc_string_en import PC_STRING_EN
        except Exception:  # pragma: no cover
            PC_STRING_EN = {}
        # Prefer panchang-core Localization String/en map for exact output parity.
        if value in PC_STRING_EN:
            return PC_STRING_EN[value]
        # Keys absent from Localization stay as raw keys (PHP Localization::translate passthrough).
        return value

    def _normalized_description(self, description: Any) -> Any:
        if not isinstance(description, str):
            return description
        mapped = {
            "Sankashti Chaturthi falling during an Adhika Maas (intercalary month)": "Sankashti Chaturthi falling during the intercalary month",
            "Monthly Janmashtami occurring in Adhika Maas": "Monthly Janmashtami occurring in the intercalary month",
            "Kalashtami occurring in Adhika Maas": "Kalashtami occurring in the intercalary month",
            "Special Ekadashi occurring ONLY during Adhik Maas": "Special Ekadashi occurring only during the intercalary month",
            "Special Ekadashi occurring ONLY during Adhik Maas Krishna Paksha": "Special Ekadashi occurring only during the intercalary month's Dark Half",
            "Krishna Ramalakshmana Dwadashi occurring in Adhika Maas": "Krishna Ramalakshmana Dwadashi occurring in the intercalary month",
            "Masik Shivaratri occurring in Adhika Maas": "Masik Shivaratri occurring in the intercalary month",
            "Sun enters Mithuna": "Sun enters Gemini",
            "Sun enters Kumbha": "Sun enters Aquarius",
            "Chandra Darshana occurring in Adhika Maas": "Chandra Darshana occurring in the intercalary month",
            "Darsha Amavasya occurring in Adhika Maas": "Darsha Amavasya occurring in the intercalary month",
            "Purnima Vrat occurring in Adhika Maas": "Purnima Vrat occurring in the intercalary month",
            "Conclusion of Purushottam Maas, the intercalary lunar month dedicated to Lord Vishnu": "Conclusion of the intercalary lunar month dedicated to Lord Vishnu",
            "Beginning of Purushottam Maas, the intercalary lunar month dedicated to Lord Vishnu": "Beginning of the intercalary lunar month dedicated to Lord Vishnu",
            "Harvest festival, Sun enters Makara": "Harvest festival, Sun enters Capricorn",
            "Pilgrimage fair at Gangasagar during Makara Sankranti": "Pilgrimage fair at Gangasagar during Capricorn ingress",
            "Krishna Paksha appearance day of Kurma avatar": "Dark Half appearance day of Kurma avatar",
            "Krishna Paksha appearance day of Narasimha avatar": "Dark Half appearance day of Narasimha avatar",
            "Krishna Paksha day dedicated to Bhishma Pitamaha": "Dark Half day dedicated to Bhishma Pitamaha",
            "Purnima occurring in Jyeshtha Adhika Maas": "Purnima occurring in intercalary Jyeshtha",
            "Vaishakha Purnima vrata associated with Buddha Purnima and related lunar observances": "Vaishakha Purnima vrata associated with Buddha Purnima and related lunar observances",
            "Commemorates Kurma avatar appearance during Samudra Manthana": "Commemorates Kurma avatar appearance during Samudra Manthana",
            "Vaishakha Purnima convention associating Kurma Jayanti with a later calendrical observance": "Vaishakha Purnima convention associating Kurma Jayanti with a later calendrical observance",
            "Balarama birth celebration following the classical Garga Samhita tradition observed during Madhyahna": "Balarama birth celebration following the classical Garga Samhita tradition observed during Madhyahna",
            "Birth celebration of Lord Krishna with tradition-aware observance routing": "Birth celebration of Lord Krishna with tradition-aware observance routing",
            "Lord Murugan triumph over Surapadman, calculated through Panchami-viddha evening overlap rules": "Lord Murugan triumph over Surapadman, calculated through Panchami-viddha evening overlap rules",
            # Exact PC output strings for derived observances
            "Vaishnava / ISKCON Ekadashi fasting day resolved from sunrise and Arunodaya rules": "Vaishnava / ISKCON Ekadashi fasting day observed with devotion to Lord Vishnu",
            "Chandra Darshana marks the first visible crescent moon after Amavasya.": "First sighting of the moon after Amavasya",
            "Mahadwadashi fasting day derived from Vaishnava Ekadashi observance rules when fast shifts to Dwadashi": "Mahadwadashi fasting day observed in the Vaishnava Ekadashi tradition",
            "Skanda Sashti celebrates Lord Murugan's victory over Surapadman with devotion, worship and vrata observance": "Skanda Sashti celebrates Lord Murugan's victory over Surapadman with devotion, worship and vrata observance.",
        }.get(description, description)
        replacements = {
            "Sun enters Meena": "Sun enters Pisces",
            "Sun enters Vrishabha": "Sun enters Taurus",
            "Sun enters Karka": "Sun enters Cancer",
            "Sun enters Simha": "Sun enters Leo",
            "Sun enters Kanya": "Sun enters Virgo",
            "Sun enters Tula": "Sun enters Libra",
            "Sun enters Vrischika": "Sun enters Scorpio",
            "Sun enters Dhanu": "Sun enters Sagittarius",
            "Chaitra (Vasant) Navaratri": "Chaitra (Spring) Navaratri",
            "before Madhyahna": "before midday",
            "Krishna Paksha": "Dark Half",
            "occurring in Adhika Maas": "occurring in the intercalary month",
        }
        for old, new in replacements.items():
            mapped = mapped.replace(old, new)
        return mapped

    def _rasi_symbol(self, idx: int) -> str:
        return ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"][
            idx
        ]

    def _filter_empty_metadata(self, data: Any) -> Any:
        return self._filter_empty_metadata_with_key(data)

    def _filter_empty_metadata_with_key(self, data: Any, key: str | None = None) -> Any:
        if (
            isinstance(data, float)
            and data.is_integer()
            and key
            not in {
                "minimum_post_sunrise_purnima_seconds",
                "minimum_post_sunrise_purnima_minutes",
                "day_muhurta_seconds",
                "day_muhurta_minutes",
                "dinamana_seconds",
            }
        ):
            return int(data)
        if isinstance(data, dict):
            out = {}
            for child_key, value in data.items():
                value = self._filter_empty_metadata_with_key(value, child_key)
                if (
                    value is not None
                    and value != "None"
                    and value != []
                    and value != {}
                ):
                    out[child_key] = value
            return out
        if isinstance(data, list):
            return [self._filter_empty_metadata_with_key(v, key) for v in data]
        return data

    def _infer_festival_basis(self, rules: dict[str, Any]) -> str:
        if rules.get("nakshatra_only"):
            return "nakshatra"
        return {
            "solar_sankranti": "solar",
            "solar": "solar",
            "fixed_date": "gregorian_fixed_date",
            "derived_vaishnava_ekadashi": "derived_observance",
            "derived_mahadvadashi": "derived_observance",
            "derived_adhika_month_boundary": "derived_observance",
            "weekday": "weekday_recurrence",
            "weekday_in_month": "weekday_in_lunar_month",
            "weekday_tithi": "weekday_and_tithi",
            "day_after": "relative_day_after_parent_festival",
        }.get(str(rules.get("type", "tithi")), "tithi")

    def get_daily_observances(self, today: dict[str, Any]) -> list[dict[str, Any]]:
        obs = []
        tithi_idx = today.get("Tithi", {}).get("index", 0)
        paksha = str(today.get("Tithi", {}).get("paksha", ""))
        paksha_name = str(today.get("Tithi", {}).get("paksha_name", ""))
        phase = ((tithi_idx - 1) % 15) + 1
        if phase in TITHI_VRATAS:
            rule = TITHI_VRATAS[phase]
            benefit = rule.get("benefit", "")
            if phase == 15:
                benefit = rule.get(
                    "purnima_benefit" if paksha == "Shukla" else "amavasya_benefit", ""
                )
            obs.append(
                {
                    "name": rule["vrata"],
                    "deity": rule["deity"],
                    "benefit": benefit,
                    "paksha": paksha,
                    "paksha_name": paksha_name,
                }
            )
        return obs

    def resolve_rule_paksha_for_calendar(
        self,
        rules: dict[str, Any],
        calendar: dict[str, Any],
        fallback_paksha: str = "Shukla",
    ) -> Any:
        try:
            from config import PANCHANGA_CALENDAR_TYPE

            cal_val = str(PANCHANGA_CALENDAR_TYPE)
        except Exception:
            cal_val = "Amanta"

        calendar_type = str(calendar.get("Calendar_Type", cal_val)).lower()
        if calendar_type == "purnimanta" and "paksha_purnimanta" in rules:
            return rules["paksha_purnimanta"]
        if calendar_type != "purnimanta" and "paksha_amanta" in rules:
            return rules["paksha_amanta"]
        return rules.get("paksha", fallback_paksha)

    def matches_festival_rules(
        self,
        date: datetime.date,
        rules: dict[str, Any],
        tithi_num: int,
        paksha: str,
        details: dict[str, Any],
    ) -> bool:
        f_type = rules.get("type", "tithi")
        if f_type in {
            "day_after",
            "anvadhan",
            "day_after_anvadhan",
            "sheetala_ashtami",
            "attukal_pongal",
            "chapchar_kut",
            "bhanu_saptami",
            "kalashtami",
            "solar_sankranti",
            "shannavati_membership",
        }:
            return False

        # Adhika check
        if f_type == "tithi":
            is_a = bool(details.get("Hindu_Calendar", {}).get("Is_Adhika", False))
            a_only = bool(rules.get("adhika_only", False))
            a_allow = rules.get("allows_adhika", False) or rules.get(
                "allow_adhika", False
            )
            if is_a and not a_only and not a_allow:
                return False
            if not is_a and a_only:
                return False

        # Tithi check
        if "tithi" in rules:
            target = rules["tithi"]
            targets = target if isinstance(target, list) else [target]
            matched = False
            rule_paksha = self.resolve_rule_paksha_for_calendar(
                rules, details.get("Hindu_Calendar", {}), "Shukla"
            )
            for t in targets:
                if tithi_num == t:
                    matched = True
                    break
                if rule_paksha == "Both" and tithi_num == (t + 15):
                    matched = True
                    break
            if not matched:
                return False

        # Paksha check
        if (
            "paksha" in rules
            or "paksha_amanta" in rules
            or "paksha_purnimanta" in rules
        ):
            rp = self.resolve_rule_paksha_for_calendar(
                rules, details.get("Hindu_Calendar", {}), "Shukla"
            )
            rps = (
                ["Shukla", "Krishna"]
                if rp == "Both"
                else (rp if isinstance(rp, list) else [rp])
            )
            if paksha not in rps:
                return False

        # Weekday check
        if "weekday" in rules and (date.weekday() + 1) % 7 != rules["weekday"]:
            return False

        # Month check
        if (
            "month_amanta" in rules or "month_purnimanta" in rules
        ) and not self.month_rule_matches(rules, details.get("Hindu_Calendar", {})):
            return False

        # Fixed Date
        if f_type in ["fixed_date", "solar"] and "month" in rules and "day" in rules:
            if rules["month"] != date.month or rules["day"] != date.day:
                return False

        # Sankranti (plain rashi match only — after-sunset rule uses
        # should_emit_solar_sankranti_today on the dedicated branch).
        if f_type == "solar_sankranti" and "rashi" in rules:
            if (
                details.get("Resolution_Context", {}).get("sankranti_rashi")
                != rules["rashi"]
            ):
                return False

        # Nakshatra
        if (
            "nakshatra" in rules
            and details.get("Nakshatra", {}).get("name") != rules["nakshatra"]
        ):
            return False

        return True

    def should_emit_solar_sankranti_today(
        self,
        rules: dict[str, Any],
        today_details: dict[str, Any],
        yesterday_details: dict[str, Any] | None,
    ) -> bool:
        """Mirror FestivalRelativeDaySupport::shouldEmitSolarSankrantiToday."""
        target_rashi = int(rules.get("rashi", -1))
        if target_rashi < 0:
            return False

        after_sunset_rule = bool(rules.get("after_sunset_next_day_punya_rule", False))
        today_ctx = today_details.get("Resolution_Context") or {}
        today_rashi = today_ctx.get("sankranti_rashi")
        today_matches = today_rashi is not None and int(today_rashi) == target_rashi

        if not after_sunset_rule:
            return today_matches

        if today_matches and self._is_sankranti_after_sunset(today_details):
            return False

        if yesterday_details is not None:
            y_ctx = yesterday_details.get("Resolution_Context") or {}
            y_rashi = y_ctx.get("sankranti_rashi")
            if (
                y_rashi is not None
                and int(y_rashi) == target_rashi
                and self._is_sankranti_after_sunset(yesterday_details)
            ):
                return True

        return today_matches and not self._is_sankranti_after_sunset(today_details)

    def _is_sankranti_after_sunset(self, details: dict[str, Any]) -> bool:
        ctx = details.get("Resolution_Context") or {}
        sankranti_jd = ctx.get("sankranti_jd")
        sunset_jd = ctx.get("sunset_jd")
        try:
            if sankranti_jd is None or sunset_jd is None:
                return False
            return float(sankranti_jd) > float(sunset_jd) + 1e-9
        except (TypeError, ValueError):
            return False

    def resolve_day_after_festivals(
        self,
        date: datetime.date,
        today_details: dict[str, Any],
        tomorrow_details: dict[str, Any],
        yesterday_details: dict[str, Any] | None,
        fetch_historical_snapshot: Callable | None,
        added_festival_keys: dict[str, Any] | list[Any],
        selection: str = "all",
    ) -> list[dict[str, Any]]:
        """Resolve day_after festivals relative to an already-observed parent."""
        results: list[dict[str, Any]] = []

        for name, rules in self.expand_festival_rules().items():
            if str(rules.get("type", "")) != "day_after":
                continue
            if not self._should_include_festival_rules(rules, selection):
                continue

            parent_name = str(rules.get("parent_festival", ""))
            days_after = int(rules.get("days_after", 1))
            if not parent_name:
                continue

            expected_parent_date = (
                date if days_after == 0 else date - datetime.timedelta(days=days_after)
            )
            parent_found = False
            parent_observance_date: str | None = None

            # Prefer already-resolved parent keys, then solar-aware parent match.
            if days_after == 0:
                parent_found = (
                    self.resolved_festival_keys_contain_parent(
                        added_festival_keys, parent_name
                    )
                    or self.snapshot_contains_festival_name(today_details, parent_name)
                    or self.parent_observance_matches_date(
                        parent_name, date, fetch_historical_snapshot
                    )
                    is not None
                )
                parent_observance_date = date.isoformat()
            else:
                parent_observance_date = self.parent_observance_matches_date(
                    parent_name, expected_parent_date, fetch_historical_snapshot
                )
                parent_found = (
                    parent_observance_date == expected_parent_date.isoformat()
                )

            if not parent_found:
                continue

            key = f"day_after:{name}:{date.isoformat()}"
            if isinstance(added_festival_keys, dict):
                if key in added_festival_keys or name in added_festival_keys:
                    continue
            elif key in added_festival_keys or name in added_festival_keys:
                continue

            if days_after == 0:
                observance_note = f"Linked to {parent_name} on the same observance day."
                winning_reason = "same_day_linked_parent_festival"
            else:
                observance_note = f"Observed {days_after} day(s) after {parent_name}"
                winning_reason = "day_after_parent_festival"

            resolved = {
                "festival_name": name,
                "standard_date": date.isoformat(),
                "observance_date": date.isoformat(),
                "observance_note": observance_note,
                "decision": {
                    "winning_reason": winning_reason,
                    "parent_festival": parent_name,
                    "parent_observance_date": parent_observance_date
                    or expected_parent_date.isoformat(),
                    "days_after": days_after,
                    "winning_score": 1000,
                },
            }
            festival = self.build_festival_payload(name, rules, resolved)
            results.append(
                {
                    "festival": festival,
                    "meta": {"winning_score": 1000, "is_day_after": True},
                    "key": key,
                }
            )

        return results

    def parent_observance_matches_date(
        self,
        parent_name: str,
        candidate_date: datetime.date,
        fetch_historical_snapshot: Callable | None,
        reject_weaker_adjacent_duplicate: bool = True,
    ) -> str | None:
        """Mirror PHP parentObservanceMatchesDate for solar + classical parents."""
        if fetch_historical_snapshot is None:
            return None
        parent_rules = self.FESTIVALS.get(parent_name)
        if parent_rules is None:
            return None

        parent_snapshot = fetch_historical_snapshot(candidate_date)
        parent_tomorrow = fetch_historical_snapshot(
            candidate_date + datetime.timedelta(days=1)
        )
        parent_yesterday = fetch_historical_snapshot(
            candidate_date - datetime.timedelta(days=1)
        )
        if not isinstance(parent_snapshot, dict) or not isinstance(
            parent_tomorrow, dict
        ):
            return None

        parent_calendar = parent_snapshot.get("Hindu_Calendar") or {}
        # PHP requires month match first so annual parents (e.g. Krishna Janmashtami
        # → Nand Mahotsav) do not fire every Krishna Ashtami month.
        if not self.month_rule_matches(parent_rules, parent_calendar, parent_name):
            return None

        parent_type = str(parent_rules.get("type", "tithi"))
        if parent_type == "solar_sankranti":
            y_snap = parent_yesterday if isinstance(parent_yesterday, dict) else None
            if self.should_emit_solar_sankranti_today(
                parent_rules, parent_snapshot, y_snap
            ):
                return candidate_date.isoformat()
            return None

        # Classical / nakshatra parents: use the engine resolver (PHP path).
        if self.uses_classical_resolver(parent_rules) or bool(
            parent_rules.get("nakshatra_only", False)
        ):
            yday = candidate_date - datetime.timedelta(days=1)
            if bool(parent_rules.get("nakshatra_only", False)):
                resolved = self.rule_engine.resolve_nakshatra_based_festival(
                    parent_name,
                    parent_rules,
                    candidate_date,
                    parent_snapshot,
                    parent_tomorrow,
                )
                resolved_yest = (
                    self.rule_engine.resolve_nakshatra_based_festival(
                        parent_name,
                        parent_rules,
                        yday,
                        parent_yesterday,
                        parent_snapshot,
                    )
                    if isinstance(parent_yesterday, dict)
                    else None
                )
            else:
                resolved = self.rule_engine.resolve_major_festival(
                    parent_name,
                    parent_rules,
                    candidate_date,
                    parent_snapshot,
                    parent_tomorrow,
                    fetch_historical_snapshot,
                )
                resolved_yest = (
                    self.rule_engine.resolve_major_festival(
                        parent_name,
                        parent_rules,
                        yday,
                        parent_yesterday,
                        parent_snapshot,
                        fetch_historical_snapshot,
                    )
                    if isinstance(parent_yesterday, dict)
                    else None
                )

            if (
                resolved is not None
                and str(resolved.get("observance_date", ""))
                == candidate_date.isoformat()
            ):
                if (
                    reject_weaker_adjacent_duplicate
                    and self._parent_previous_day_stronger(
                        parent_name,
                        parent_rules,
                        candidate_date,
                        parent_yesterday
                        if isinstance(parent_yesterday, dict)
                        else None,
                        parent_snapshot,
                        resolved,
                        fetch_historical_snapshot,
                    )
                ):
                    return None
                return candidate_date.isoformat()

            if (
                resolved_yest is not None
                and str(resolved_yest.get("observance_date", ""))
                == candidate_date.isoformat()
            ):
                return candidate_date.isoformat()
            return None

        tithi = parent_snapshot.get("Tithi") or {}
        if not tithi and parent_type not in {"solar_sankranti", "fixed_date", "solar"}:
            return None
        absolute_tithi = int(tithi.get("index", 0) or 0)
        paksha = str(tithi.get("paksha", "Shukla"))
        relative_tithi = absolute_tithi - 15 if absolute_tithi > 15 else absolute_tithi
        tithi_for_matching = (
            relative_tithi if parent_rules.get("paksha") is not None else absolute_tithi
        )
        if self.matches_festival_rules(
            candidate_date, parent_rules, tithi_for_matching, paksha, parent_snapshot
        ):
            return candidate_date.isoformat()
        return None

    def _parent_previous_day_stronger(
        self,
        parent_name: str,
        parent_rules: dict[str, Any],
        candidate_date: datetime.date,
        parent_yesterday: dict[str, Any] | None,
        parent_snapshot: dict[str, Any],
        resolved: dict[str, Any],
        fetch_historical_snapshot: Callable | None,
    ) -> bool:
        """Mirror previousDayHasStrongerParentResolution (simplified score compare)."""
        if parent_yesterday is None or fetch_historical_snapshot is None:
            return False
        yday = candidate_date - datetime.timedelta(days=1)
        if bool(parent_rules.get("nakshatra_only", False)):
            previous = self.rule_engine.resolve_nakshatra_based_festival(
                parent_name, parent_rules, yday, parent_yesterday, parent_snapshot
            )
        else:
            previous = self.rule_engine.resolve_major_festival(
                parent_name,
                parent_rules,
                yday,
                parent_yesterday,
                parent_snapshot,
                fetch_historical_snapshot,
            )
        if previous is None:
            return False
        if str(previous.get("observance_date", "")) != yday.isoformat():
            return False
        prev_score = int(
            (previous.get("decision") or {}).get("winning_score", -1) or -1
        )
        cur_score = int((resolved.get("decision") or {}).get("winning_score", -1) or -1)
        return prev_score > cur_score

    def check_day_after_parent(
        self, parent_name: str, snapshot: dict[str, Any]
    ) -> bool:
        parent_rules = self.FESTIVALS.get(parent_name)
        if parent_rules is None or not snapshot:
            return False
        if str(parent_rules.get("type", "")) == "solar_sankranti":
            # Without yesterday context after-sunset shift cannot be applied here.
            return self.should_emit_solar_sankranti_today(parent_rules, snapshot, None)
        tithi = snapshot.get("Tithi")
        if not tithi:
            return False
        absolute_tithi = int(tithi.get("index", 0) or 0)
        paksha = tithi.get("paksha", "Shukla")
        relative_tithi = absolute_tithi - 15 if absolute_tithi > 15 else absolute_tithi
        tithi_for_matching = (
            relative_tithi if parent_rules.get("paksha") is not None else absolute_tithi
        )
        # Date is only used for weekday/fixed-date checks; tithi/paksha drive matching.
        return self.matches_festival_rules(
            run_now_utc().date(),
            parent_rules,
            tithi_for_matching,
            str(paksha),
            snapshot,
        )

    def parent_festival_name_set(self, parent_name: str) -> list[str]:
        names = [parent_name]
        parent = self.FESTIVALS.get(parent_name) or {}
        for alias in parent.get("aliases") or []:
            names.append(str(alias))
        traditions = parent.get("traditions") or {}
        if isinstance(traditions, dict):
            tradition_items = traditions.values()
        else:
            tradition_items = traditions
        for tradition in tradition_items:
            if not isinstance(tradition, dict):
                continue
            variant = str(tradition.get("variant_name", "") or "")
            if variant:
                names.append(variant)
            for alias in tradition.get("aliases") or []:
                names.append(str(alias))
        return [n for n in dict.fromkeys(names) if n]

    def resolved_festival_keys_contain_parent(
        self, added_festival_keys: dict[str, Any] | list[Any], parent_name: str
    ) -> bool:
        name_set = self.parent_festival_name_set(parent_name)
        if isinstance(added_festival_keys, dict):
            for name in name_set:
                if name in added_festival_keys:
                    return True
            return False
        for name in name_set:
            if name in added_festival_keys:
                return True
        return False

    def snapshot_contains_festival_name(
        self, snapshot: dict[str, Any], parent_name: str
    ) -> bool:
        names = self.parent_festival_name_set(parent_name)
        for festival in snapshot.get("Festivals") or []:
            if not isinstance(festival, dict):
                continue
            festival_name = str(
                festival.get("name")
                or (festival.get("resolution") or {}).get("festival_name")
                or ""
            )
            if festival_name and festival_name in names:
                return True
            for alias in festival.get("aliases") or []:
                if str(alias) in names:
                    return True
        return False

    def uses_classical_resolver(self, rules: dict[str, Any]) -> bool:
        # Engine-backed resolvers (generic classical + named special decision tables).
        return str(rules.get("resolver", "")) in {"classical", "phuldolotsava"}

    def normalize_month_name(self, month: str) -> str:
        month = month.strip()
        if not month:
            return ""
        month = re.sub(r"\s*\(.*?\)\s*", "", month)
        m = {
            "Ā": "A",
            "ā": "a",
            "Ī": "I",
            "ī": "i",
            "Ū": "U",
            "ū": "u",
            "Ṛ": "Ri",
            "ṛ": "ri",
            "Ṝ": "Ri",
            "ṝ": "ri",
            "Ḷ": "Li",
            "ḷ": "li",
            "Ḍ": "D",
            "ḍ": "d",
            "Ṭ": "T",
            "ṭ": "t",
            "Ṅ": "N",
            "ṅ": "n",
            "Ñ": "N",
            "ñ": "n",
            "Ṇ": "N",
            "ṇ": "n",
            "Ś": "Sh",
            "ś": "sh",
            "Ṣ": "Sh",
            "ṣ": "sh",
            "Ḥ": "H",
            "ḥ": "h",
            "ṁ": "m",
            "ṃ": "m",
        }
        for k, v in m.items():
            month = month.replace(k, v)
        normalized = re.sub(r"[^A-Za-z]", "", month).lower()
        return {
            "ashwin": "ashvina",
            "ashwina": "ashvina",
        }.get(normalized, normalized)

    def reject_deepotsav_govardhan_without_preceding_diwali(
        self,
        rules: dict[str, Any],
        date: datetime.date,
        fetch_historical: Callable[[datetime.date], dict[str, Any]] | None,
    ) -> bool:
        """Reject Govardhan/Bali without a nearby locked Deepavali civil day.

        Mirrors FestivalRelativeDaySupport::rejectDeepotsavGovardhanWithoutPrecedingDiwali.
        Returns True when the candidate must be rejected.
        """
        if fetch_historical is None:
            return False
        if str(rules.get("deepotsav_sequence", "")) != "govardhan_annakut":
            return False

        lookback_days = int(rules.get("deepotsav_preceding_diwali_days", 4))
        for offset in range(lookback_days + 1):
            prior_date = date - datetime.timedelta(days=offset)
            prior_details = fetch_historical(prior_date)
            prior_tomorrow_details = fetch_historical(
                prior_date + datetime.timedelta(days=1)
            )
            if not isinstance(prior_details, dict) or not isinstance(
                prior_tomorrow_details, dict
            ):
                continue

            prior_calendar = prior_details.get("Hindu_Calendar") or {}
            prior_tomorrow_calendar = prior_tomorrow_details.get("Hindu_Calendar") or {}

            for diwali_name, diwali_rules in self.FESTIVALS.items():
                if not bool(diwali_rules.get("lock_deepavali_civil_day", False)):
                    continue
                if self.month_rule_excluded(diwali_rules, prior_calendar):
                    continue

                month_ok = self.month_rule_matches(
                    diwali_rules, prior_calendar, diwali_name
                ) or self.can_resolve_across_month_boundary(
                    diwali_rules,
                    prior_tomorrow_calendar,
                    self.uses_classical_resolver(diwali_rules),
                    diwali_name,
                )
                if not month_ok:
                    continue

                resolved = self.rule_engine.resolve_major_festival(
                    diwali_name,
                    diwali_rules,
                    prior_date,
                    prior_details,
                    prior_tomorrow_details,
                    fetch_historical,
                )
                if (
                    resolved is not None
                    and str(resolved.get("observance_date", ""))
                    == prior_date.isoformat()
                ):
                    return False

        return True

    def month_rule_excluded(
        self, rules: dict[str, Any], calendar: dict[str, Any]
    ) -> bool:
        """Reject rules explicitly excluded for the active lunar month (PHP monthRuleExcluded)."""
        amanta = self.normalize_month_name(
            str(calendar.get("Month_Amanta_En", calendar.get("Month_Amanta", "")))
        )
        dyn_p = self.get_dynamic_purnimanta(rules, calendar)
        purnimanta = self.normalize_month_name(dyn_p)
        cal_type = str(calendar.get("Calendar_Type", "amanta")).lower()

        excluded_amanta = [
            self.normalize_month_name(str(m))
            for m in (rules.get("excluded_months_amanta") or [])
        ]
        excluded_purnimanta = [
            self.normalize_month_name(str(m))
            for m in (rules.get("excluded_months_purnimanta") or [])
        ]
        excluded_amanta = [m for m in excluded_amanta if m]
        excluded_purnimanta = [m for m in excluded_purnimanta if m]

        if cal_type == "purnimanta" and excluded_purnimanta:
            return purnimanta != "" and purnimanta in excluded_purnimanta

        if excluded_amanta:
            return amanta != "" and amanta in excluded_amanta

        return bool(excluded_purnimanta) and purnimanta in excluded_purnimanta

    def month_rule_matches(
        self, rules: dict[str, Any], calendar: dict[str, Any], name: str = ""
    ) -> bool:
        amanta = self.normalize_month_name(
            str(calendar.get("Month_Amanta_En", calendar.get("Month_Amanta", "")))
        )
        dyn_p = self.get_dynamic_purnimanta(rules, calendar)
        purnimanta = self.normalize_month_name(dyn_p)
        r_am = (
            self.normalize_month_name(str(rules["month_amanta"]))
            if "month_amanta" in rules
            else ""
        )
        r_pm = (
            self.normalize_month_name(str(rules["month_purnimanta"]))
            if "month_purnimanta" in rules
            else ""
        )
        cal_type = str(calendar.get("Calendar_Type", "amanta")).lower()

        allowed_amanta = [
            m
            for m in (
                self.normalize_month_name(str(month))
                for month in (rules.get("allowed_months_amanta") or [])
            )
            if m
        ]
        allowed_purnimanta = [
            m
            for m in (
                self.normalize_month_name(str(month))
                for month in (rules.get("allowed_months_purnimanta") or [])
            )
            if m
        ]

        if str(rules.get("family", "")) == "phuldolotsava" and allowed_amanta:
            return amanta != "" and amanta in allowed_amanta

        if cal_type == "purnimanta" and not bool(
            rules.get("force_amanta_month", False)
        ):
            if allowed_purnimanta:
                return purnimanta != "" and purnimanta in allowed_purnimanta
            if r_pm:
                return r_pm == purnimanta
            if allowed_amanta:
                return amanta != "" and amanta in allowed_amanta
            if r_am:
                return r_am == amanta
            return True

        # Default: amanta
        if allowed_amanta:
            return amanta != "" and amanta in allowed_amanta
        if r_am:
            return r_am == amanta
        if allowed_purnimanta:
            return purnimanta != "" and purnimanta in allowed_purnimanta
        if r_pm:
            return r_pm == purnimanta
        return True

    def can_resolve_across_month_boundary(
        self,
        rules: dict[str, Any],
        tomorrow_calendar: dict[str, Any],
        is_classical: bool,
        name: str = "",
    ) -> bool:
        if not is_classical or not tomorrow_calendar:
            return False
        karmakala_type = str(rules.get("karmakala_type", "sunrise"))
        if karmakala_type in {"sunrise", "arunodaya"}:
            return False
        if self.is_krishna_amavasya_rule(rules):
            return False
        return self.month_rule_matches(rules, tomorrow_calendar, name)

    def is_krishna_amavasya_rule(self, rules: dict[str, Any]) -> bool:
        paksha = str(rules.get("paksha", "")).lower()
        tithi_value = rules.get("tithi", 0)
        if isinstance(tithi_value, list):
            tithi_value = tithi_value[0] if tithi_value else 0
        try:
            tithi = int(tithi_value)
        except (TypeError, ValueError):
            return False
        return paksha == "krishna" and tithi == 15

    def is_amavasya_at_sunrise(self, details: dict[str, Any]) -> bool:
        tithi = details.get("Tithi") or {}
        try:
            idx = int(tithi.get("index", tithi.get("Number", 0)))
        except (TypeError, ValueError):
            idx = 0
        paksha = str(tithi.get("paksha", tithi.get("Paksha", ""))).lower()
        return idx == 30 or (idx == 15 and paksha == "krishna")

    def day_carries_amavasya(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        if self.is_amavasya_at_sunrise(today) or self.is_amavasya_at_sunrise(tomorrow):
            return True
        tom_tithi = tomorrow.get("Tithi") or {}
        try:
            idx = int(tom_tithi.get("index", tom_tithi.get("Number", 0)))
        except (TypeError, ValueError):
            idx = 0
        paksha = str(tom_tithi.get("paksha", tom_tithi.get("Paksha", ""))).lower()
        return idx == 1 and paksha == "shukla"

    def named_amavasya_attributed_month_matches(
        self,
        rules: dict[str, Any],
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        name: str = "",
    ) -> bool:
        if not self.is_krishna_amavasya_rule(rules):
            return False
        if not self.day_carries_amavasya(today, tomorrow):
            return False
        return self.month_rule_matches(rules, today.get("Hindu_Calendar", {}), name)

    def matches_anvadhan_rule(
        self,
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None,
        fetch_historical: Callable | None,
    ) -> bool:
        if self.is_anvadhan_late_purnima_transition_day(today, tomorrow):
            return True

        if self.matches_anvadhan_purnima_anchor(date, today, tomorrow):
            is_adhika = bool(
                (today.get("Hindu_Calendar") or {}).get("Is_Adhika", False)
            )
            previous_also_purnima = yesterday is not None and (
                self.matches_anvadhan_purnima_anchor(
                    date - datetime.timedelta(days=1), yesterday, today
                )
                or self.is_anvadhan_late_purnima_transition_day(yesterday, today)
            )
            after_tomorrow = (
                fetch_historical(date + datetime.timedelta(days=2))
                if fetch_historical is not None
                else None
            )
            next_also_purnima = isinstance(
                after_tomorrow, dict
            ) and self.matches_anvadhan_purnima_anchor(
                date + datetime.timedelta(days=1), tomorrow, after_tomorrow
            )
            return (not next_also_purnima) if is_adhika else (not previous_also_purnima)

        if self.is_anvadhan_darsha_sunrise_day(today) and yesterday is not None:
            if self.should_move_anvadhan_darsha_to_sunrise_day(yesterday, today):
                return True
            if self.should_prefer_anvadhan_darsha_transition_day(yesterday, today):
                return False

        if not self.matches_anvadhan_darsha_anchor(date, today, tomorrow):
            return False

        if self.should_move_anvadhan_darsha_to_sunrise_day(today, tomorrow):
            return False

        if self.should_prefer_anvadhan_darsha_transition_day(today, tomorrow):
            return True

        after_tomorrow = (
            fetch_historical(date + datetime.timedelta(days=2))
            if fetch_historical is not None
            else None
        )
        next_also_darsha = (
            isinstance(after_tomorrow, dict)
            and self.matches_anvadhan_darsha_anchor(
                date + datetime.timedelta(days=1), tomorrow, after_tomorrow
            )
            and not self.should_move_anvadhan_darsha_to_sunrise_day(
                tomorrow, after_tomorrow
            )
        )
        return not next_also_darsha

    @staticmethod
    def get_shannavati_nominal_count() -> int:
        return ShannavatiCatalog.nominal_count()

    @staticmethod
    def get_shannavati_nominal_ids() -> list[str]:
        return ShannavatiCatalog.nominal_canonical_ids()

    def resolve_shannavati_for_date(
        self,
        date: datetime.date,
        today_details: dict[str, Any],
        tomorrow_details: dict[str, Any],
        yesterday_details: dict[str, Any] | None = None,
        fetch_historical: Callable | None = None,
        resolved_festivals: list[dict[str, Any]] | None = None,
        profile: ShannavatiTraditionProfile
        | str = ShannavatiTraditionProfile.DHARMA_SINDHU,
    ) -> dict[str, Any]:
        resolved_festivals = resolved_festivals or []
        if isinstance(profile, str):
            try:
                profile = ShannavatiTraditionProfile(profile.strip().lower())
            except ValueError:
                profile = ShannavatiTraditionProfile.DHARMA_SINDHU

        ctx = today_details.get("Resolution_Context") or {}
        calendar = today_details.get("Hindu_Calendar") or {}
        resolved_sankranti_rashi = None
        for festival in resolved_festivals:
            basis = festival.get("calculation_basis") or {}
            if basis.get("type") != "solar_sankranti":
                continue
            rashi = (basis.get("solar_rashi") or {}).get("index")
            try:
                rashi_index = int(rashi)
            except (TypeError, ValueError):
                continue
            if 0 <= rashi_index <= 11:
                resolved_sankranti_rashi = rashi_index
                break

        cache_key = "|".join(
            [
                date.isoformat(),
                profile.value,
                str(calendar.get("Calendar_Type") or "amanta"),
                str(ctx.get("observer_latitude") or ""),
                str(ctx.get("observer_longitude") or ""),
                str(ctx.get("observer_elevation_m") or ""),
                str(ctx.get("observer_timezone") or ""),
                "no-sankranti"
                if resolved_sankranti_rashi is None
                else f"sankranti-{resolved_sankranti_rashi}",
            ]
        )
        if cache_key in self.shannavati_resolution_cache:
            return self.shannavati_resolution_cache[cache_key]

        result = ShannavatiResolver(self.rule_engine).resolve_for_date(
            date,
            today_details,
            tomorrow_details,
            yesterday_details,
            fetch_historical,
            profile,
            resolved_festivals,
        )
        if len(self.shannavati_resolution_cache) >= 512:
            keys = list(self.shannavati_resolution_cache.keys())[-256:]
            self.shannavati_resolution_cache = {
                key: self.shannavati_resolution_cache[key] for key in keys
            }
        self.shannavati_resolution_cache[cache_key] = result
        return result

    def matches_weekday_in_lunar_month(
        self,
        date: datetime.date,
        rules: dict[str, Any],
        today: dict[str, Any],
        fetch_historical: Callable | None,
    ) -> bool:
        if "weekday" not in rules or (date.weekday() + 1) % 7 != int(rules["weekday"]):
            return False
        if not self.month_rule_matches(rules, today.get("Hindu_Calendar") or {}):
            return False
        if rules.get("type") == "weekday_in_month":
            return True
        if "nth" not in rules or fetch_historical is None:
            return False
        target_nth = int(rules["nth"])
        weekday = int(rules["weekday"])
        count = 0
        for offset in range(45):
            scan_date = date - datetime.timedelta(days=offset)
            snapshot = today if offset == 0 else fetch_historical(scan_date)
            if not isinstance(snapshot, dict):
                return False
            if not self.month_rule_matches(rules, snapshot.get("Hindu_Calendar") or {}):
                break
            if (scan_date.weekday() + 1) % 7 == weekday:
                count += 1
        return count == target_nth

    def matches_sheetala_ashtami_rule(
        self,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None,
        rules: dict[str, Any],
    ) -> bool:
        if not self.month_rule_matches(rules, today.get("Hindu_Calendar") or {}):
            return False
        if self.is_sheetala_saptami_viddha_day(today, tomorrow):
            return True
        if self.tithi_paksha(today) != "Krishna" or self.tithi_phase(today) != 8:
            return False
        return yesterday is None or not self.is_sheetala_saptami_viddha_day(
            yesterday, today
        )

    def is_sheetala_saptami_viddha_day(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        if (
            self.tithi_paksha(today) != "Krishna"
            or self.tithi_phase(today) != 7
            or self.tithi_paksha(tomorrow) != "Krishna"
            or self.tithi_phase(tomorrow) != 8
        ):
            return False
        ashtami_start_jd = self.tithi_end_jd(today)
        today_aparahna = self.karmakala_window_jd_from_details(today, "aparahna")
        sunset_jd = (today.get("Resolution_Context") or {}).get("sunset_jd")
        if (
            ashtami_start_jd is None
            or today_aparahna is None
            or not isinstance(sunset_jd, (int, float))
        ):
            return False
        return ashtami_start_jd > today_aparahna["end_jd"] and ashtami_start_jd < float(
            sunset_jd
        )

    def matches_kalashtami_rule(
        self,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None,
    ) -> bool:
        if self.is_adhika_day(today):
            return False
        if self.is_kalashtami_transition_day(today, tomorrow):
            return True
        if self.tithi_paksha(today) != "Krishna" or self.tithi_phase(today) != 8:
            return False
        return yesterday is None or (
            self.tithi_phase(yesterday) != 8
            and not self.is_kalashtami_transition_day(yesterday, today)
        )

    def is_kalashtami_transition_day(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        if (
            self.tithi_paksha(today) != "Krishna"
            or self.tithi_phase(today) != 7
            or self.tithi_paksha(tomorrow) != "Krishna"
        ):
            return False
        if self.tithi_phase(tomorrow) == 8:
            return self.is_sheetala_saptami_viddha_day(today, tomorrow)
        if self.tithi_phase(tomorrow) != 9:
            return False
        ashtami_start_jd = self.tithi_end_jd(today)
        navami_start_jd = (tomorrow.get("Resolution_Context") or {}).get(
            "tithi_start_jd"
        )
        next_sunrise_jd = (today.get("Resolution_Context") or {}).get("next_sunrise_jd")
        return (
            ashtami_start_jd is not None
            and isinstance(navami_start_jd, (int, float))
            and isinstance(next_sunrise_jd, (int, float))
            and ashtami_start_jd < float(next_sunrise_jd)
            and float(navami_start_jd) <= float(next_sunrise_jd)
        )

    def matches_attukal_pongal_rule(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        if not self.sun_sign_rule_matches(10, today):
            return False
        if str((today.get("Nakshatra") or {}).get("name", "")) == "Purva Phalguni":
            if self.tithi_paksha(today) != "Krishna":
                return True
            return self.tithi_phase(today) != 1
        return (
            self.tithi_paksha(today) == "Shukla"
            and self.tithi_phase(today) == 15
            and str((tomorrow.get("Nakshatra") or {}).get("name", ""))
            == "Purva Phalguni"
            and self.tithi_paksha(tomorrow) == "Krishna"
            and self.tithi_phase(tomorrow) == 1
            and self.sun_sign_rule_matches(10, tomorrow)
        )

    def matches_chapchar_kut_rule(
        self,
        date: datetime.date,
        today: dict[str, Any],
        fetch_historical: Callable | None,
    ) -> bool:
        if date.month != 3 or date.weekday() != 4:
            return False
        first_friday = date.replace(day=1)
        while first_friday.weekday() != 4:
            first_friday += datetime.timedelta(days=1)
        first_details = (
            today
            if date == first_friday
            else fetch_historical(first_friday)
            if fetch_historical is not None
            else None
        )
        if not isinstance(first_details, dict):
            return False
        first_month = self.normalize_month_name(
            str(
                (first_details.get("Hindu_Calendar") or {}).get(
                    "Month_Amanta_En",
                    (first_details.get("Hindu_Calendar") or {}).get("Month_Amanta", ""),
                )
            )
        )
        first_is_phalguna = first_month == "phalguna"
        if date == first_friday:
            return not first_is_phalguna
        return date == first_friday + datetime.timedelta(days=7) and first_is_phalguna

    def matches_bhanu_saptami_rule(
        self, date: datetime.date, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        if (date.weekday() + 1) % 7 != 0 or self.tithi_paksha(today) != "Shukla":
            return False
        if self.tithi_phase(today) == 7:
            return True
        if self.tithi_phase(today) != 6 or self.tithi_phase(tomorrow) != 7:
            return False
        saptami_start_jd = self.tithi_end_jd(today)
        sunset_jd = (today.get("Resolution_Context") or {}).get("sunset_jd")
        return (
            saptami_start_jd is not None
            and isinstance(sunset_jd, (int, float))
            and saptami_start_jd < float(sunset_jd)
        )

    def matches_anvadhan_purnima_anchor(
        self, date: datetime.date, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        rules = {
            "type": "tithi",
            "resolver": "classical",
            "paksha": "Shukla",
            "tithi": 15,
            "allow_adhika": True,
            "karmakala_type": "sunrise",
            "strict_karmakala": True,
            "purnima_vrat_18_ghadi_rule": True,
        }
        resolved = self.rule_engine.resolve_major_festival(
            "Anvadhan Purnima Anchor", rules, date, today, tomorrow
        )
        return (
            resolved is not None and resolved.get("observance_date") == date.isoformat()
        )

    def matches_anvadhan_darsha_anchor(
        self, date: datetime.date, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        rules = {
            "type": "tithi",
            "resolver": "classical",
            "paksha": "Krishna",
            "tithi": 15,
            "allow_adhika": True,
            "karmakala_type": "aparahna",
            "darsha_amavasya_aparahna_table": True,
            "vriddhi_preference": "first",
            "kshaya_preference": "first",
        }
        resolved = self.rule_engine.resolve_major_festival(
            "Anvadhan Darsha Anchor", rules, date, today, tomorrow
        )
        return (
            resolved is not None and resolved.get("observance_date") == date.isoformat()
        )

    def is_anvadhan_late_purnima_transition_day(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        if (
            self.tithi_paksha(today) != "Shukla"
            or self.tithi_phase(today) != 14
            or not self.is_anvadhan_purnima_sunrise_day(tomorrow)
        ):
            return False

        purnima_start_jd = self.tithi_end_jd(today)
        purnima_end_jd = self.tithi_end_jd(tomorrow)
        today_ctx = today.get("Resolution_Context") or {}
        sunset_jd = today_ctx.get("sunset_jd")
        if (
            purnima_start_jd is None
            or purnima_end_jd is None
            or not isinstance(sunset_jd, (int, float))
        ):
            return False
        if bool((today.get("Hindu_Calendar") or {}).get("Is_Adhika", False)):
            return False
        if purnima_start_jd >= float(sunset_jd):
            return False
        return not self.interval_covers_full_karmakala(
            purnima_start_jd, purnima_end_jd, tomorrow, "aparahna"
        )

    def is_anvadhan_purnima_sunrise_day(self, details: dict[str, Any]) -> bool:
        return (
            self.tithi_paksha(details) == "Shukla" and self.tithi_phase(details) == 15
        )

    def should_move_anvadhan_darsha_to_sunrise_day(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        amavasya_end_jd = self.tithi_end_jd(tomorrow)
        if (
            not self.is_anvadhan_darsha_transition_pair(today, tomorrow)
            or amavasya_end_jd is None
        ):
            return False

        tomorrow_madhyahna = self.karmakala_window_jd_from_details(
            tomorrow, "madhyahna"
        )
        tomorrow_aparahna = self.karmakala_window_jd_from_details(tomorrow, "aparahna")
        if tomorrow_madhyahna is None or tomorrow_aparahna is None:
            return False

        return (
            amavasya_end_jd >= tomorrow_madhyahna["start_jd"]
            and amavasya_end_jd < tomorrow_aparahna["start_jd"]
        )

    def should_prefer_anvadhan_darsha_transition_day(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        amavasya_start_jd = self.tithi_end_jd(today)
        amavasya_end_jd = self.tithi_end_jd(tomorrow)
        if (
            not self.is_anvadhan_darsha_transition_pair(today, tomorrow)
            or amavasya_start_jd is None
            or amavasya_end_jd is None
        ):
            return False

        today_aparahna = self.karmakala_window_jd_from_details(today, "aparahna")
        tomorrow_aparahna = self.karmakala_window_jd_from_details(tomorrow, "aparahna")
        if today_aparahna is None or tomorrow_aparahna is None:
            return False

        return (
            amavasya_start_jd < today_aparahna["start_jd"]
            and amavasya_end_jd > tomorrow_aparahna["start_jd"]
        )

    def is_anvadhan_darsha_transition_pair(
        self, today: dict[str, Any], tomorrow: dict[str, Any]
    ) -> bool:
        return (
            self.tithi_paksha(today) == "Krishna"
            and self.tithi_phase(today) == 14
            and self.is_anvadhan_darsha_sunrise_day(tomorrow)
        )

    def is_anvadhan_darsha_sunrise_day(self, details: dict[str, Any]) -> bool:
        return (
            self.tithi_paksha(details) == "Krishna" and self.tithi_phase(details) == 15
        )

    def tithi_paksha(self, details: dict[str, Any]) -> str:
        return str((details.get("Tithi") or {}).get("paksha", ""))

    def tithi_phase(self, details: dict[str, Any]) -> int:
        tithi = details.get("Tithi") or {}
        try:
            value = int(tithi.get("phase_index", tithi.get("index", 0)))
        except (TypeError, ValueError):
            return 0
        return ((value - 1) % 15) + 1 if value > 0 else 0

    def tithi_end_jd(self, details: dict[str, Any]) -> float | None:
        ctx = details.get("Resolution_Context") or {}
        value = ctx.get("tithi_end_jd")
        if value is None:
            value = (details.get("Tithi") or {}).get("end_jd")
        return float(value) if isinstance(value, (int, float)) else None

    def is_adhika_day(self, details: dict[str, Any]) -> bool:
        return bool((details.get("Hindu_Calendar") or {}).get("Is_Adhika", False))

    def sun_sign_rule_matches(self, expected: int, details: dict[str, Any]) -> bool:
        try:
            return int(details.get("Sun_Sign_Index")) == expected
        except (TypeError, ValueError):
            sun_lon = details.get("sun_sunrise_lon")
            if isinstance(sun_lon, (int, float)):
                normalized = float(sun_lon) % 360.0
                if normalized < 0.0:
                    normalized += 360.0
                return int(normalized // 30.0) == expected
            return False

    def purnima_affinity_score(
        self, details: dict[str, Any], rules: dict[str, Any]
    ) -> int:
        tithi = details.get("Tithi") or {}
        paksha = str(tithi.get("paksha") or "")
        index = int(tithi.get("index") or 0)
        phase = index - 15 if index > 15 else index
        if paksha == "Shukla" and phase == 15:
            return 100
        if (
            paksha == "Shukla"
            and phase == 14
            and bool(rules.get("allow_shukla_chaturdashi_purnima_eve"))
        ):
            return 90
        if paksha == "Krishna" and phase == 1:
            return 50
        if paksha == "Krishna" and phase == 2:
            return 40
        return 10

    def snapshot_has_required_nakshatra_at_sunrise(
        self, details: dict[str, Any], required_nakshatra: str
    ) -> bool:
        nak = details.get("Nakshatra") or details.get("Nakshatra_At_Sunrise") or {}
        name = str(nak.get("name") or "")
        return bool(name) and name.casefold() == required_nakshatra.casefold()

    def should_suppress_nakshatra_for_better_sun_sign_candidate(
        self,
        rules: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        fetch_historical: Callable | None,
    ) -> bool:
        """Tamil Arudra: one winner per continuous solar Dhanu window."""
        if not bool(rules.get("prefer_best_purnima_affinity_in_sun_sign")):
            return False
        if fetch_historical is None or "sun_sign" not in rules:
            return False
        required_sun_sign = int(rules["sun_sign"])
        if not self.sun_sign_rule_matches(required_sun_sign, today):
            return False
        required_nakshatra = str(rules.get("nakshatra") or "")
        if not required_nakshatra:
            return False
        vriddhi_preference = str(rules.get("vriddhi_preference") or "")
        candidates: dict[str, dict[str, Any]] = {}

        for direction in (-1, 1):
            start_offset = 0 if direction == -1 else 1
            for offset in range(start_offset, 41):
                day_offset = -offset if direction == -1 else offset
                candidate_date = date + datetime.timedelta(days=day_offset)
                snapshot = (
                    today if day_offset == 0 else fetch_historical(candidate_date)
                )
                if not isinstance(snapshot, dict) or not snapshot:
                    break
                if not self.sun_sign_rule_matches(required_sun_sign, snapshot):
                    if day_offset == 0:
                        return False
                    break
                if not self.snapshot_has_required_nakshatra_at_sunrise(
                    snapshot, required_nakshatra
                ):
                    if day_offset == 0:
                        return False
                    continue
                ymd = candidate_date.isoformat()
                candidates[ymd] = {
                    "date": ymd,
                    "score": self.purnima_affinity_score(snapshot, rules),
                }

        if not candidates:
            return False

        dates = sorted(candidates.keys())
        collapsed: dict[str, dict[str, Any]] = {}
        run: list[str] = []

        def flush_run() -> None:
            nonlocal run
            if not run:
                return
            pick = run[-1] if vriddhi_preference == "last" else run[0]
            collapsed[pick] = candidates[pick]
            run = []

        prev: str | None = None
        for ymd in dates:
            if prev is not None:
                prev_dt = datetime.date.fromisoformat(prev)
                cur_dt = datetime.date.fromisoformat(ymd)
                if prev_dt + datetime.timedelta(days=1) != cur_dt:
                    flush_run()
            run.append(ymd)
            prev = ymd
        flush_run()

        best_score: int | None = None
        best_date: str | None = None
        for ymd, row in collapsed.items():
            score = int(row["score"])
            if (
                best_score is None
                or score > best_score
                or (score == best_score and ymd > str(best_date))
            ):
                best_score = score
                best_date = ymd

        return best_date is not None and best_date != date.isoformat()

    def karmakala_window_jd_from_details(
        self, details: dict[str, Any], karmakala_type: str
    ) -> dict[str, float] | None:
        try:
            return self.rule_engine.karmakala_window_jd(
                karmakala_type, details.get("Resolution_Context") or {}
            )
        except Exception:
            return None

    def interval_covers_full_karmakala(
        self,
        start_jd: float,
        end_jd: float,
        details: dict[str, Any],
        karmakala_type: str,
    ) -> bool:
        window = self.karmakala_window_jd_from_details(details, karmakala_type)
        if window is None:
            return False
        return start_jd <= window["start_jd"] and end_jd >= window["end_jd"]

    def get_dynamic_purnimanta(
        self, rules: dict[str, Any], calendar: dict[str, Any]
    ) -> str:
        base = calendar.get("Month_Purnimanta_En", calendar.get("Month_Purnimanta", ""))
        resolved_paksha = self.resolve_rule_paksha_for_calendar(rules, calendar, "")
        if resolved_paksha != "" and "Amanta_Index" in calendar:
            rp = resolved_paksha
            rps = [rp] if not isinstance(rp, list) else rp
            if len(rps) == 1:
                r_paksha = rps[0]
                am_idx = int(calendar["Amanta_Index"])
                p_idx = am_idx if r_paksha == "Shukla" else (am_idx + 1) % 12
                p_dyn = (
                    self.CORE_EN_MONTH_NAMES[p_idx]
                    if 0 <= p_idx < len(self.CORE_EN_MONTH_NAMES)
                    else str(base)
                )
                if bool(calendar.get("Is_Adhika", False)) and r_paksha == "Shukla":
                    p_dyn += " (Adhika)"
                return p_dyn
        return base

    def expand_festival_rules(self) -> dict[str, dict[str, Any]]:
        expanded = {}
        for name, rules in self.FESTIVALS.items():
            traditions = rules.get("traditions")
            if not isinstance(traditions, dict):
                expanded[name] = rules
                continue

            base_rules = dict(rules)
            if "traditions" in base_rules:
                del base_rules["traditions"]

            for tradition_key, tradition_rules in traditions.items():
                if not isinstance(tradition_rules, dict):
                    continue

                variant_name = tradition_rules["variant_name"]
                variant_aliases = [
                    str(alias) for alias in tradition_rules.get("aliases", [])
                ]

                effective_tradition_rules = dict(tradition_rules)
                if "variant_name" in effective_tradition_rules:
                    del effective_tradition_rules["variant_name"]
                if "aliases" in effective_tradition_rules:
                    del effective_tradition_rules["aliases"]

                effective_rules = dict(base_rules)
                effective_rules.update(effective_tradition_rules)

                if variant_aliases:
                    seen = set()
                    effective_rules["aliases"] = [
                        x for x in variant_aliases if not (x in seen or seen.add(x))
                    ]

                effective_rules["merged_tradition_key"] = str(tradition_key)
                expanded[variant_name] = effective_rules

        return expanded

    def get_festival_count(self) -> int:
        return len(self.expand_festival_rules())
