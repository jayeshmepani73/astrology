import datetime
import math
import re
from collections.abc import Callable
from typing import Any, Optional

from astrology.core import format_date_time
from astrology.enums import Masa, Nakshatra, Paksha, Rasi, Tithi, Vara
from astrology.panchanga.festival_rule_engine import FestivalRuleEngine
from astrology.panchanga.festival_rules import FESTIVALS, TITHI_VRATAS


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

            is_classical = self.uses_classical_resolver(rules)
            is_nakshatra = bool(rules.get("nakshatra_only", False))

            # Month match
            if (
                ("month_amanta" in rules or "month_purnimanta" in rules)
                and not self.month_rule_matches(rules, calendar, name)
                and not self.can_resolve_across_month_boundary(
                    rules, tomorrow.get("Hindu_Calendar", {}), is_classical, name
                )
            ):
                continue

            if is_nakshatra:
                resolved = self.rule_engine.resolve_nakshatra_based_festival(
                    name, rules, date, today, tomorrow
                )
                if (
                    resolved
                    and resolved["observance_date"] == date.isoformat()
                    and name not in added_keys
                ):
                    festivals.append(self.build_festival_payload(name, rules, resolved))
                    added_keys[name] = True
                elif yesterday and name not in added_keys:
                    res_yest = self.rule_engine.resolve_nakshatra_based_festival(
                        name, rules, date - datetime.timedelta(days=1), yesterday, today
                    )
                    if res_yest and res_yest["observance_date"] == date.isoformat():
                        festivals.append(
                            self.build_festival_payload(name, rules, res_yest)
                        )
                        added_keys[name] = True
            elif is_classical:
                resolved = self.rule_engine.resolve_major_festival(
                    name, rules, date, today, tomorrow
                )
                if (
                    resolved
                    and resolved["observance_date"] == date.isoformat()
                    and not self.reject_resolved_festival_for_day(rules, today)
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
                        name, rules, date - datetime.timedelta(days=1), yesterday, today
                    )
                    if (
                        res_yest
                        and res_yest["observance_date"] == date.isoformat()
                        and not self.reject_resolved_festival_for_day(rules, today)
                    ):
                        festivals.append(
                            self.build_festival_payload(name, rules, res_yest)
                        )
                        added_keys[name] = True
            elif self.matches_festival_rules(date, rules, tithi_num, paksha, today):
                festivals.append(self.build_festival_payload(name, rules))
                added_keys[name] = True

        return self._dedupe_alias_festivals(festivals)

    def build_festival_payload(
        self,
        name: str,
        rules: dict[str, Any],
        resolved: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        rules = dict(rules)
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
            name = names.get(day_of_week, "Pradosh Vrat")
            rules["description"] = descriptions.get(
                day_of_week, rules.get("description", "")
            )
            rules["deity"] = "Shiva/Shani" if day_of_week == 6 else "Shiva"
            rules["aliases"] = ["Pradosh Vrat"] + (
                ["Shani Trayodashi"] if day_of_week == 6 else []
            )
        out = {
            "name": name,
            "name_key": name,
            "description": self._normalized_description(rules.get("description")),
            "deity": rules.get("deity"),
            "fasting": rules.get("fasting", False),
            "regions": rules.get("regions", ["Pan-India"]),
            "aliases": self._alias_overrides(name, rules.get("aliases", [])),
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
        return out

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

    def reject_resolved_festival_for_day(
        self, rules: dict[str, Any], today: dict[str, Any]
    ) -> bool:
        if bool(rules.get("require_vaishnava_ekadashi_today", False)):
            vaishnava = (today.get("Ekadashi_Observance") or {}).get(
                "ekadashi_vaishnava"
            ) or {}
            return str(vaishnava.get("fasting_day") or "") != "Today"
        return False

    def _alias_overrides(self, name: str, aliases: list[str]) -> list[str]:
        overrides = {
            "Goga Navami": ["Gugga Naumi", "Shri Goga Navami"],
            "Subrahmanya Shashti (Champa Shashthi)": ["Champa Shashthi"],
        }
        return overrides.get(name, aliases)

    def _dedupe_alias_festivals(
        self, festivals: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        names_to_remove = set()
        for fest in festivals:
            name = fest.get("name", "")
            aliases = fest.get("aliases", []) or []
            for other in festivals:
                other_name = other.get("name", "")
                if name != other_name and other_name in aliases:
                    other_aliases = other.get("aliases", []) or []
                    if name in other_aliases:
                        if len(aliases) < len(other_aliases):
                            names_to_remove.add(other_name)
                    else:
                        names_to_remove.add(other_name)
        return [f for f in festivals if f.get("name", "") not in names_to_remove]

    def _build_calculation_basis(
        self, rules: dict[str, Any], resolved: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        resolved = resolved or {}
        paksha = rules.get("paksha", resolved.get("paksha"))
        nak = rules.get("nakshatra", resolved.get("required_nakshatra"))
        basis = {
            "type": rules.get("type", "tithi"),
            "type_name": self._localized_string(rules.get("type", "tithi")),
            "basis": self._infer_festival_basis(rules),
            "basis_name": self._localized_string(self._infer_festival_basis(rules)),
            "resolver": rules.get("resolver"),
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
            "require_sunrise_vyapini": rules.get("require_sunrise_vyapini"),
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
            "chandra_darshana_visibility_min_lag_minutes": rules.get(
                "chandra_darshana_visibility_min_lag_minutes"
            ),
            "chandra_darshana_visibility_min_elongation_degrees": rules.get(
                "chandra_darshana_visibility_min_elongation_degrees"
            ),
            "chandra_darshana_visibility_hard_elongation_floor_degrees": rules.get(
                "chandra_darshana_visibility_hard_elongation_floor_degrees"
            ),
            "chandra_darshana_visibility_min_illumination_percent": rules.get(
                "chandra_darshana_visibility_min_illumination_percent"
            ),
            "chandra_darshana_visibility_basis": rules.get(
                "chandra_darshana_visibility_basis"
            ),
            "chandra_darshana_visibility_basis_name": self._localized_string(
                rules.get("chandra_darshana_visibility_basis")
            ),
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
            "rule_convention": self._localized_string(rules.get("rule_convention")),
            "rule_convention_key": rules.get("rule_convention"),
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
            out["festival_name_key"] = str(out["festival_name"])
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
        return {
            "target_at_karmakala": "target tithi at karmakala",
            "target_during_observance": "target tithi during observance day",
            "nakshatra_match": "nakshatra match",
            "nakshatra_overlaps_karmakala_window": "nakshatra_overlaps_karmakala_window",
            "nakshatra_and_purnima_match": "nakshatra and Purnima match",
            "target_at_sunrise": "target tithi at sunrise",
            "kshaya_next_day": "kshaya tithi shifted to next day",
            "day_after_parent_festival": "day after parent festival",
            "day_after": "day after parent festival",
            "relative_day_after_parent_festival": "relative day after parent festival",
            "gregorian_fixed_date": "Gregorian fixed date",
            "fixed_date": "fixed date",
            "solar_sankranti": "solar sankranti",
            "derived_vaishnava_ekadashi": "derived Vaishnava observance",
            "derived_mahadvadashi": "derived Mahadwadashi observance",
            "derived_adhika_month_boundary": "derived intercalary month boundary",
            "derived_observance": "derived observance",
            "weekday": "weekday recurrence",
            "weekday_recurrence": "weekday recurrence",
            "weekday_in_lunar_month": "weekday in lunar month",
            "weekday_in_month": "weekday in lunar month",
            "nth_weekday_in_month": "nth weekday in lunar month",
            "weekday_and_tithi": "weekday and tithi",
            "weekday_tithi": "weekday and tithi",
            "moonrise": "moonrise",
            "chandra_darshana_visibility": "sunset to moonset visibility",
            "simplified_modern_crescent_visibility": "simplified modern crescent visibility model",
            "modern_astronomical_heuristic_not_classical": "modern astronomical visibility heuristic; not a classical textual rule",
            "midnight": "Midnight",
            "arunodaya": "arunodaya",
            "pratah_kal": "Pratah Kal",
            "sangava": "sangava",
            "madhyahna": "noon",
            "aparahna": "afternoon",
            "abhijit": "Abhijit",
            "pradosha": "pradosha",
            "nishitha": "nishitha",
            "sunset": "sunset",
            "vijaya_kaal": "Vijaya Kaal",
            "target_covers_full_karmakala": "target covers full karmakala",
            "bhadra_puchha_or_clear_pradosha": "Bhadra Puchha or clear Pradosha",
            "no_bhadra_in_window": "No Bhadra in window",
            "preferred_bhadra_puchha": "preferred Bhadra Puchha",
            "bhadra_clear_for_karmakala": "Bhadra clear for karmakala",
            "rejected_by_bhadra_mukha": "rejected by Bhadra Mukha",
            "rejected_by_bhadra_madhya": "rejected by Bhadra Madhya",
            "rejected_by_weekday_nakshatra_exception": "rejected by weekday-nakshatra exception",
            "rejected_by_chandradarshan_nishedh": "rejected by Chandradarshan prohibition",
            "janmashtami_jayanti_yoga_day1": "Janmashtami Jayanti Yoga on day 1",
            "janmashtami_jayanti_yoga_day2": "Janmashtami Jayanti Yoga on day 2",
            "janmashtami_saptami_viddha_choose_day2": "Janmashtami Saptami Viddha choose day 2",
            "janmashtami_shuddha_rohini_day1": "janmashtami_shuddha_rohini_day1",
            "janmashtami_shuddha_rohini_day2": "Janmashtami Shuddha Rohini day 2",
            "janmashtami_rohini_both_days_choose_day2": "Janmashtami Rohini both days choose day 2",
            "janmashtami_nishitha_only_day1": "Janmashtami Nishitha only day 1",
            "janmashtami_nishitha_day2_or_both": "Janmashtami Nishitha day 2 or both",
            "janmashtami_no_rohini_default_day2": "Janmashtami no Rohini default day 2",
            "janmashtami_no_rohini_fallback_day1": "Janmashtami no Rohini fallback day 1",
            "vijayadashami_vijaya_kaal_only_day1": "Vijayadashami with Vijaya Kaal only on day 1",
            "vijayadashami_vijaya_kaal_only_day2": "Vijayadashami with Vijaya Kaal only on day 2",
            "vijayadashami_both_vijaya_kaal_shravana_day1": "Vijayadashami both Vijaya Kaal Shravana day 1",
            "vijayadashami_both_vijaya_kaal_shravana_day2": "Vijayadashami both Vijaya Kaal Shravana day 2",
            "vijayadashami_both_vijaya_kaal_table_day1": "Vijayadashami both Vijaya Kaal table day 1",
            "vijayadashami_kshaya_shravana_day1": "Vijayadashami Kshaya Shravana day 1",
            "vijayadashami_kshaya_shravana_day2": "Vijayadashami Kshaya Shravana day 2",
            "vijayadashami_kshaya_default_day2": "Vijayadashami Kshaya default day 2",
            "vijayadashami_kshaya_fallback_day1": "Vijayadashami Kshaya fallback day 1",
            "govatsa_pradosha_only_day1": "Govatsa Dwadashi Pradosha only on day 1",
            "govatsa_pradosha_only_day2": "Govatsa Dwadashi Pradosha only on day 2",
            "govatsa_equal_pradosha_choose_day2": "Govatsa equal Pradosha choose day 2",
            "mahashivaratri_nishitha_only_day1": "Mahashivaratri Nishitha only on day 1",
            "mahashivaratri_nishitha_only_day2": "Mahashivaratri Nishitha only on day 2",
            "mahashivaratri_both_full_nishitha_choose_day2": "Maha Shivaratri both full Nishitha choose day 2",
            "mahashivaratri_day1_full_over_day2_partial": "Mahashivaratri Day 1 full Nishitha over Day 2 partial",
            "mahashivaratri_day2_full_over_day1_partial": "Mahashivaratri Day 2 full Nishitha over Day 1 partial",
            "mahashivaratri_day1_longer_overlap": "Mahashivaratri Day 1 longer Nishitha overlap",
            "mahashivaratri_day2_longer_overlap": "Mahashivaratri Day 2 longer Nishitha overlap",
            "ram_navami_vriddhi_ashtami_viddha_reject_day1": "Rama Navami Vriddhi with Ashtami Viddha; reject day 1",
            "ram_navami_vriddhi_choose_day1": "Rama Navami Vriddhi choose day 1",
            "ram_navami_kshaya_choose_combined_day": "Rama Navami Kshaya, choose combined day",
            "ram_navami_shuddha_day1": "Rama Navami Shuddha day 1",
            "ram_navami_shuddha_day2": "Rama Navami Shuddha day 2",
            "holika_lunar_eclipse_shift_to_second_pradosha": "Holika lunar eclipse shift to second Pradosha",
            "holika_lunar_eclipse_perform_on_first_night": "Holika lunar eclipse perform on first night",
            "chandra_darshana_pratipada_visible_after_sunset": "Pratipada visible after sunset before moonset",
            "chandra_darshana_dwitiya_visible_after_sunset": "Dwitiya visible after sunset before moonset",
            "raksha_bandhan_udaya_purnima_3_muhurta": "Raksha Bandhan on Udaya Purnima with at least three muhurtas after sunrise",
            "raksha_bandhan_previous_day_fallback": "Raksha Bandhan previous-day fallback",
            "skanda_sashti_panchami_viddha_evening_match": "Skanda Sashti with Panchami-viddha evening match on day 1",
            "skanda_sashti_shuddha_sunrise_match": "Skanda Sashti with Shashthi at sunrise on day 2",
            "skanda_sashti_evening_day2_match": "Skanda Sashti evening match on day 2",
            "skanda_sashti_fallback_day1": "Skanda Sashti fallback to day 1",
            "generic_shuddha_day1": "Shuddha observance on day 1",
            "generic_shuddha_day2": "Shuddha observance on day 2",
            "generic_vriddhi_viddha_first": "Vriddhi case with first viddha observance",
            "generic_vriddhi_viddha_last": "Vriddhi case with last viddha observance",
            "generic_accept_viddha_day1": "Accepted viddha observance on day 1",
            "generic_accept_viddha_day2": "Accepted viddha observance on day 2",
            "generic_kshaya_fallback_first": "Kshaya fallback to the first day",
            "generic_kshaya_fallback_last": "Kshaya fallback to the last day",
            "vaishnava_ekadashi_today": "Vaishnava Ekadashi resolved for today",
            "Viddha_Ekadashi": "Viddha Ekadashi",
            "adhika_month_begin": "intercalary month begins today",
            "adhika_month_end": "intercalary month ends today",
            "satsangi_ekadashi_standard_fast_guidance": "Satsangi Jeevan Ekadashi guidance: observe the fast with worship, sense control, and night vigil where possible.",
            "satsangi_prabodhini_strict_fast_guidance": "Prabodhini Ekadashi is treated as a principal Chaturmas Ekadashi; stricter fasting is preferred where health permits.",
            "janmashtami_uddhav": "Uddhav/Swaminarayan Janmashtami ritual profile",
            "nara_narayan_arjun_janmotsav": "Nara-Narayan Arjun Janmotsav ritual profile",
            "dharmadev_janmotsav": "Dharmadev Janmotsav ritual profile",
            "hatadi_prabodhini": "Hatadi Prabodhini ritual profile",
            "chandrayan_vrat_satsangi": "Satsangi Chandrayan Vrat ritual profile",
            "kurma_jayanti_satsangi": "Satsangi Kurma Jayanti ritual profile",
            "snanyatra_satsangi": "Satsangi Snanyatra ritual profile",
            "rathyatra_satsangi": "Satsangi Rathyatra ritual profile",
            "hindola_satsangi": "Satsangi Hindola ritual profile",
            "pavitra_satsangi": "Satsangi Pavitra ritual profile",
            "varaha_jayanti_satsangi": "Satsangi Varaha Jayanti ritual profile",
            "dhanurmas_satsangi": "Satsangi Dhanurmas ritual profile",
            "ramnavami_satsangi": "Satsangi Ramnavami ritual profile",
            "parashurama_jayanti_satsangi": "Satsangi Parashurama Jayanti ritual profile",
            "narasimha_jayanti_satsangi": "Satsangi Narasimha Jayanti ritual profile",
            "gangavatar_dasahara_satsangi": "Satsangi Gangavatar Dasahara ritual profile",
            "vijayadashami_satsangi": "Satsangi Vijayadashami ritual profile",
            "sharad_purnima_rasa": "Sharad Purnima Rasa ritual profile",
            "alankar_marjan_satsangi": "Satsangi Alankar Marjan ritual profile",
            "pushpa_dolotsav_satsangi": "Satsangi Pushpa-Dolotsav ritual profile",
            "Swaminarayan Kurma Jayanti rule on Vaishakha Shukla Pratipada": "Swaminarayan Kurma Jayanti rule on Vaishakha Shukla Pratipada",
            "Vaishakha Purnima Kurma Jayanti convention": "Vaishakha Purnima Kurma Jayanti convention",
        }.get(value, value)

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
            "Balarama birth celebration following the classical Garga Samhita tradition observed during Madhyahna": "Balarama birth celebration following the classical Garga Samhita tradition observed during Madhyahna",
            "Birth celebration of Lord Krishna with tradition-aware observance routing": "Birth celebration of Lord Krishna with tradition-aware observance routing",
            "Lord Murugan triumph over Surapadman, calculated through Panchami-viddha evening overlap rules": "Lord Murugan triumph over Surapadman, calculated through Panchami-viddha evening overlap rules",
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
        if f_type == "day_after":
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

        if f_type == "weekday_in_month" and "weekday" in rules:
            return self.month_rule_matches(rules, details.get("Hindu_Calendar", {}))

        if f_type == "nth_weekday_in_month" and "weekday" in rules and "nth" in rules:
            if (date.weekday() + 1) % 7 != int(rules["weekday"]):
                return False
            if math.ceil(date.day / 7) != int(rules["nth"]):
                return False
            return self.month_rule_matches(rules, details.get("Hindu_Calendar", {}))

        # Fixed Date
        if f_type in ["fixed_date", "solar"] and "month" in rules and "day" in rules:
            if rules["month"] != date.month or rules["day"] != date.day:
                return False

        # Sankranti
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

    def uses_classical_resolver(self, rules: dict[str, Any]) -> bool:
        return rules.get("resolver") == "classical"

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
        return re.sub(r"[^A-Za-z]", "", month).lower()

    def month_rule_matches(
        self, rules: dict[str, Any], calendar: dict[str, Any], name: str = ""
    ) -> bool:
        amanta = self.normalize_month_name(
            calendar.get("Month_Amanta_En", calendar.get("Month_Amanta", ""))
        )
        dyn_p = self.get_dynamic_purnimanta(rules, calendar)
        purnimanta = self.normalize_month_name(dyn_p)
        r_am = self.normalize_month_name(str(rules.get("month_amanta", "")))
        r_pm = self.normalize_month_name(str(rules.get("month_purnimanta", "")))
        cal_type = calendar.get("Calendar_Type", "amanta").lower()

        if cal_type == "purnimanta":
            if r_pm:
                return r_pm == purnimanta
            if r_am:
                return r_am == amanta
            return True
        if r_am:
            return r_am == amanta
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
        return self.month_rule_matches(rules, tomorrow_calendar, name)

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
                p_dyn = (
                    Masa(am_idx).name
                    if r_paksha == "Shukla"
                    else Masa((am_idx + 1) % 12).name
                )
                if bool(calendar.get("Is_Adhika", False)) and r_paksha == "Shukla":
                    p_dyn += " (Intercalary)"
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
