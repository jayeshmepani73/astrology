import datetime
import math
import re
from collections.abc import Callable
from typing import Any, Optional

from astrology.enums import Nakshatra, Paksha, Rasi, Tithi, Vara


class FestivalRuleEngine:
    """
    Festival Rule Engine - Resolves Hindu/Sanatan observance days by karmakala precedence,
    tithi continuity, and nakshatra constraints.
    Ported 1:1 from PHP panchang-core.
    """

    SUPPORTED_KARMAKALA_TYPES = [
        "abhijit",
        "aparahna",
        "arunodaya",
        "chandra_darshana_visibility",
        "daytime",
        "madhyahna",
        "moonrise",
        "nishitha",
        "pradosha",
        "prathama_ratri",
        "pratah_first_third",
        "pratah_kal",
        "purvahna",
        "sangava",
        "sayankala",
        "sunrise",
        "sunset",
        "vijaya_kaal",
    ]

    NAKSHATRA_NUMBERS = {
        "Ashwini": 1,
        "Bharani": 2,
        "Krittika": 3,
        "Rohini": 4,
        "Mrigashira": 5,
        "Ardra": 6,
        "Punarvasu": 7,
        "Pushya": 8,
        "Ashlesha": 9,
        "Magha": 10,
        "Purva Phalguni": 11,
        "Uttara Phalguni": 12,
        "Hasta": 13,
        "Chitra": 14,
        "Swati": 15,
        "Vishakha": 16,
        "Anuradha": 17,
        "Jyeshtha": 18,
        "Mula": 19,
        "Purva Ashadha": 20,
        "Uttara Ashadha": 21,
        "Shravana": 22,
        "Dhanishta": 23,
        "Shatabhisha": 24,
        "Purva Bhadrapada": 25,
        "Uttara Bhadrapada": 26,
        "Revati": 27,
    }
    RAKSHA_BANDHAN_UDAYA_PURNIMA_THRESHOLD_MUHURTAS = 3.0

    def resolve_major_festival(
        self,
        festival_name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        self.assert_valid_festival_rule(festival_name, rule)
        if not self.is_executable_resolver_profile(rule):
            return None

        ctx_today = today.get("Resolution_Context", {})
        ctx_tomorrow = tomorrow.get("Resolution_Context", {})
        if not ctx_today or not ctx_tomorrow:
            return None

        # Check if this is a nakshatra-only based festival (no tithi requirement)
        if rule.get("nakshatra_only"):
            return self.resolve_nakshatra_festival(
                festival_name, rule, date, today, tomorrow
            )

        if bool(rule.get("chandra_darshana_visibility", False)):
            return self.resolve_chandra_darshana_festival(
                festival_name, rule, date, today, tomorrow
            )

        current_paksha = today.get("Tithi", {}).get("paksha", "Shukla")
        rule_paksha = self.resolve_rule_paksha(
            rule, today.get("Hindu_Calendar", {}), current_paksha
        )

        if rule_paksha == "Both":
            paksha = current_paksha
        elif isinstance(rule_paksha, list):
            paksha = (
                current_paksha
                if current_paksha in rule_paksha
                else (rule_paksha[0] if rule_paksha else "Shukla")
            )
        else:
            paksha = str(rule_paksha)

        configured_tithi = int(rule.get("tithi", 0))
        tithi_opts = rule.get("tithi_options") or []
        rule_tithi_options = []
        for v in tithi_opts:
            try:
                val = int(v)
                if val > 0:
                    rule_tithi_options.append(val)
            except (ValueError, TypeError):
                continue

        required_tithis = []
        candidates_tithis = (
            [configured_tithi] if configured_tithi > 0 else []
        ) + rule_tithi_options
        for t in candidates_tithis:
            if t > 0 and t not in required_tithis:
                required_tithis.append(t)

        if not required_tithis:
            return None

        required_tithi = (
            configured_tithi if configured_tithi > 0 else required_tithis[0]
        )
        today_abs = int(ctx_today.get("tithi_index_abs", 0))
        tomorrow_abs = int(ctx_tomorrow.get("tithi_index_abs", 0))

        target_intervals = self.derive_target_intervals(
            required_tithis, paksha, today_abs, tomorrow_abs, ctx_today, ctx_tomorrow
        )
        if not target_intervals:
            return None

        karmakala_type = self.normalize_karmakala_type(
            str(rule.get("karmakala_type", "sunrise"))
        )
        vriddhi_preference = str(
            rule.get(
                "vriddhi_preference", "first" if karmakala_type == "sunrise" else "last"
            )
        )
        kshaya_preference = str(rule.get("kshaya_preference", "first"))
        strict_karmakala = bool(
            rule.get("strict_karmakala", karmakala_type != "sunrise")
        )
        prefer_first_karmakala = bool(rule.get("prefer_first_karmakala", False))
        prefer_growth_before_score = bool(rule.get("prefer_growth_before_score", False))
        prefer_nakshatra = bool(rule.get("prefer_nakshatra", False))
        required_weekday = rule.get("weekday")

        best_resolution = None

        for interval_spec in target_intervals:
            target_interval = interval_spec["interval"]
            candidate_required_tithi = interval_spec["tithi"]

            tithi_at_sunrise_today = self.is_target_at_point(
                float(ctx_today.get("sunrise_jd", 0.0)), target_interval
            )
            tithi_at_sunrise_tomorrow = self.is_target_at_point(
                float(ctx_tomorrow.get("sunrise_jd", 0.0)), target_interval
            )
            vriddhi = tithi_at_sunrise_today and tithi_at_sunrise_tomorrow
            kshaya = not tithi_at_sunrise_today and not tithi_at_sunrise_tomorrow

            candidates = [
                self.build_candidate(
                    date, today, target_interval, karmakala_type, 0, rule
                ),
                self.build_candidate(
                    date + datetime.timedelta(days=1),
                    tomorrow,
                    target_interval,
                    karmakala_type,
                    1,
                    rule,
                ),
            ]
            special_winner = self.resolve_special_festival_candidate(
                rule, candidates, today, target_interval
            )
            exclusive_truth_table = self.uses_exclusive_truth_table(rule)
            if special_winner is None and exclusive_truth_table:
                continue

            force_ekadashi_kshaya_next_day = kshaya and kshaya_preference == "last"

            if special_winner is not None:
                winner = special_winner
            elif force_ekadashi_kshaya_next_day:
                winner = candidates[1]
                winner["reason"] = "kshaya_next_day"
                winner["score"] = max(int(winner.get("score", 0)), 1100)
            else:
                eligible = [c for c in candidates if c["target_during_observance"]]
                if not eligible:
                    continue

                filtered = eligible
                if strict_karmakala:
                    at_karmakala = [c for c in filtered if c["target_at_karmakala"]]
                    if not at_karmakala and bool(
                        rule.get("require_karmakala_match", False)
                    ):
                        continue
                    if at_karmakala:
                        filtered = at_karmakala

                forbidden_prev_tithi_karmakala = rule.get("forbid_previous_tithi_at")
                if (
                    isinstance(forbidden_prev_tithi_karmakala, str)
                    and forbidden_prev_tithi_karmakala
                ):
                    without_forbidden_carry = [
                        c
                        for c in filtered
                        if not c["prev_tithi_at_forbidden_karmakala"]
                    ]
                    if without_forbidden_carry:
                        filtered = without_forbidden_carry

                required_prev_tithi_karmakala = rule.get("require_previous_tithi_at")
                if (
                    isinstance(required_prev_tithi_karmakala, str)
                    and required_prev_tithi_karmakala
                ):
                    with_required_carry = [
                        c for c in filtered if c["prev_tithi_at_required_point"]
                    ]
                    if not with_required_carry:
                        continue
                    filtered = with_required_carry

                matching_weekday = [c for c in filtered if c["weekday_matches"]]
                if matching_weekday:
                    filtered = matching_weekday
                elif required_weekday is not None:
                    continue

                if prefer_nakshatra:
                    matching_nakshatra = [c for c in filtered if c["nakshatra_matches"]]
                    if matching_nakshatra:
                        filtered = matching_nakshatra

                filtered = [c for c in filtered if not c["rule_rejected"]]
                if not filtered:
                    continue

                # Sort candidates using the logic from compareCandidates
                from functools import cmp_to_key

                def compare_candidates_func(left, right, vriddhi=vriddhi, kshaya=kshaya):
                    if prefer_growth_before_score:
                        growth = self.compare_growth_preference(
                            left,
                            right,
                            vriddhi,
                            kshaya,
                            vriddhi_preference,
                            kshaya_preference,
                        )
                        if growth != 0:
                            return growth

                    if left["score"] != right["score"]:
                        return -1 if left["score"] > right["score"] else 1

                    if (
                        prefer_first_karmakala
                        and left["target_at_karmakala"]
                        and right["target_at_karmakala"]
                    ):
                        return -1 if left["day_offset"] < right["day_offset"] else 1

                    if vriddhi:
                        if vriddhi_preference == "last":
                            return -1 if left["day_offset"] > right["day_offset"] else 1
                        return -1 if left["day_offset"] < right["day_offset"] else 1

                    if kshaya:
                        if kshaya_preference == "last":
                            return -1 if left["day_offset"] > right["day_offset"] else 1
                        return -1 if left["day_offset"] < right["day_offset"] else 1

                    if left["target_at_karmakala"] != right["target_at_karmakala"]:
                        return (
                            -1
                            if left["target_at_karmakala"]
                            > right["target_at_karmakala"]
                            else 1
                        )

                    if left["target_at_sunrise"] != right["target_at_sunrise"]:
                        return (
                            -1
                            if left["target_at_sunrise"] > right["target_at_sunrise"]
                            else 1
                        )

                    return -1 if left["day_offset"] < right["day_offset"] else 1

                filtered.sort(key=cmp_to_key(compare_candidates_func))
                winner = filtered[0]

            resolution = {
                "winner": winner,
                "candidates": candidates,
                "target_interval": target_interval,
                "required_tithi": candidate_required_tithi,
                "tithi_at_sunrise_today": tithi_at_sunrise_today,
                "tithi_at_sunrise_tomorrow": tithi_at_sunrise_tomorrow,
                "vriddhi": vriddhi,
                "kshaya": kshaya,
                "score": int(winner.get("score", 0)),
            }

            if (
                best_resolution is None
                or self.compare_resolved_festival_outcome(resolution, best_resolution)
                < 0
            ):
                best_resolution = resolution

        if best_resolution is None:
            return None

        winner = best_resolution["winner"]
        candidates = best_resolution["candidates"]
        target_interval = best_resolution["target_interval"]
        required_tithi = best_resolution["required_tithi"]
        tithi_at_sunrise_today = best_resolution["tithi_at_sunrise_today"]
        tithi_at_sunrise_tomorrow = best_resolution["tithi_at_sunrise_tomorrow"]
        vriddhi = best_resolution["vriddhi"]
        kshaya = best_resolution["kshaya"]
        score = best_resolution["score"]

        observance_note = None
        today_str = date.isoformat()
        tomorrow_str = (date + datetime.timedelta(days=1)).isoformat()
        standard_date = winner["date"]

        localized_paksha = self.localized_paksha(paksha)
        localized_karmakala = self.localized_karmakala(karmakala_type)

        if (
            winner["day_offset"] == 0
            and not tithi_at_sunrise_today
            and tithi_at_sunrise_tomorrow
        ):
            standard_date = tomorrow_str
            observance_note = f"Exception: Standard {localized_paksha} tithi {required_tithi} falls on {tomorrow_str} at sunrise, but due to tradition/ritual requiring {localized_karmakala} presence, it is celebrated on {today_str}."
        elif (
            winner["day_offset"] == 1
            and tithi_at_sunrise_today
            and not tithi_at_sunrise_tomorrow
        ):
            standard_date = today_str
            observance_note = f"Exception: Standard {localized_paksha} tithi {required_tithi} falls on {today_str} at sunrise, but due to tradition/ritual requiring {localized_karmakala} presence, observance shifts to {tomorrow_str}."
        elif kshaya:
            standard_date = today_str
            if winner["date"] != standard_date:
                observance_note = f"Exception: {localized_paksha} tithi {required_tithi} is Kshaya (no sunrise). Observance shifts to {winner['date']} due to {localized_karmakala} rules."
        elif vriddhi:
            standard_date = today_str
            if winner["date"] != standard_date:
                observance_note = f"Exception: {localized_paksha} tithi {required_tithi} is Vriddhi (spans two sunrises). Observance shifts to {winner['date']} due to {localized_karmakala} rules."

        return {
            "festival_name": festival_name,
            "required_tithi": required_tithi,
            "paksha": paksha,
            "karmakala_type": karmakala_type,
            "tithi_at_karmakala_today": candidates[0]["target_at_karmakala"],
            "tithi_at_karmakala_tomorrow": candidates[1]["target_at_karmakala"],
            "tithi_coverage_seconds_today": candidates[0][
                "target_window_overlap_seconds"
            ],
            "tithi_coverage_seconds_tomorrow": candidates[1][
                "target_window_overlap_seconds"
            ],
            "tithi_at_sunrise_today": tithi_at_sunrise_today,
            "tithi_at_sunrise_tomorrow": tithi_at_sunrise_tomorrow,
            "is_tithi_vriddhi": vriddhi,
            "is_tithi_kshaya": kshaya,
            "target_tithi_start_jd": target_interval["start_jd"],
            "target_tithi_end_jd": target_interval["end_jd"],
            "standard_date": standard_date,
            "observance_date": winner["date"],
            "observance_note": observance_note,
            "decision": {
                "strict_karmakala": strict_karmakala,
                "require_karmakala_match": rule.get("require_karmakala_match"),
                "vriddhi_preference": vriddhi_preference,
                "kshaya_preference": kshaya_preference,
                "preferred_nakshatra": rule.get("nakshatra"),
                "winning_reason": winner["reason"],
                "winning_score": winner["score"],
                "winning_window_overlap_seconds": winner[
                    "target_window_overlap_seconds"
                ],
                "winning_window_coverage_ratio": winner["target_window_coverage_ratio"],
                "bhadra_decision": winner["bhadra_decision"],
                "rule_rejection_reason": winner["rule_rejection_reason"],
                "raksha_bandhan_selection": winner.get("raksha_bandhan_selection"),
            },
        }

    def resolve_nakshatra_based_festival(
        self,
        festival_name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        return self.resolve_nakshatra_festival(
            festival_name, rule, date, today, tomorrow
        )

    def resolve_nakshatra_festival(
        self,
        festival_name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        ctxToday = today.get("Resolution_Context", {})
        ctxTomorrow = tomorrow.get("Resolution_Context", {})
        if not ctxToday or not ctxTomorrow:
            return None

        required_nakshatra = str(rule.get("nakshatra", ""))
        if not required_nakshatra:
            return None

        required_nakshatra_number = self.resolve_nakshatra_number(required_nakshatra)
        karmakala_type = str(rule.get("karmakala_type", "sunrise"))
        today_nakshatra_number = self.resolve_snapshot_nakshatra_number(
            today.get("Nakshatra", {})
        )
        tomorrow_nakshatra_number = self.resolve_snapshot_nakshatra_number(
            tomorrow.get("Nakshatra", {})
        )
        today_nakshatra_window = self.nakshatra_window_overlap_seconds(
            today, required_nakshatra, karmakala_type
        )
        tomorrow_nakshatra_window = self.nakshatra_window_overlap_seconds(
            tomorrow, required_nakshatra, karmakala_type
        )
        require_nakshatra_window = bool(rule.get("require_nakshatra_window", False))

        if (
            required_nakshatra_number is not None
            and today_nakshatra_number is not None
            and tomorrow_nakshatra_number is not None
        ):
            nakshatra_today_match = today_nakshatra_number == required_nakshatra_number
            nakshatra_tomorrow_match = (
                tomorrow_nakshatra_number == required_nakshatra_number
            )
        else:
            nakshatra_today = str(today.get("Nakshatra", {}).get("name", ""))
            nakshatra_tomorrow = str(tomorrow.get("Nakshatra", {}).get("name", ""))
            nakshatra_today_match = (
                required_nakshatra.lower() == nakshatra_today.lower()
            )
            nakshatra_tomorrow_match = (
                required_nakshatra.lower() == nakshatra_tomorrow.lower()
            )

        if require_nakshatra_window:
            nakshatra_today_match = today_nakshatra_window > 0.0
            nakshatra_tomorrow_match = tomorrow_nakshatra_window > 0.0
        else:
            nakshatra_today_match = (
                nakshatra_today_match or today_nakshatra_window > 0.0
            )
            nakshatra_tomorrow_match = (
                nakshatra_tomorrow_match or tomorrow_nakshatra_window > 0.0
            )

        if not nakshatra_today_match and not nakshatra_tomorrow_match:
            return None

        # Check month constraint
        allowed_months = list(rule.get("allowed_months_amanta", []))
        if allowed_months:
            calendar_today = today.get("Hindu_Calendar", {})
            calendar_tomorrow = tomorrow.get("Hindu_Calendar", {})
            month_today = str(
                calendar_today.get(
                    "Month_Amanta_En", calendar_today.get("Month_Amanta", "")
                )
            )
            month_tomorrow = str(
                calendar_tomorrow.get(
                    "Month_Amanta_En", calendar_tomorrow.get("Month_Amanta", "")
                )
            )

            month_today_norm = self.normalize_month_name(month_today)
            month_tomorrow_norm = self.normalize_month_name(month_tomorrow)
            allowed_months_norm = [self.normalize_month_name(m) for m in allowed_months]

            month_today_match = month_today_norm in allowed_months_norm
            month_tomorrow_match = month_tomorrow_norm in allowed_months_norm

            if nakshatra_today_match and not month_today_match:
                nakshatra_today_match = False
            if nakshatra_tomorrow_match and not month_tomorrow_match:
                nakshatra_tomorrow_match = False

            if not nakshatra_today_match and not nakshatra_tomorrow_match:
                return None

        allowed_sun_signs = (
            [int(rule["sun_sign"])]
            if "sun_sign" in rule
            else [int(s) for s in rule.get("allowed_sun_signs", [])]
        )
        if allowed_sun_signs:
            sun_sign_today = today.get("Sun_Sign_Index")
            sun_sign_tomorrow = tomorrow.get("Sun_Sign_Index")
            sun_today_match = (
                sun_sign_today is not None and int(sun_sign_today) in allowed_sun_signs
            )
            sun_tomorrow_match = (
                sun_sign_tomorrow is not None
                and int(sun_sign_tomorrow) in allowed_sun_signs
            )

            if nakshatra_today_match and not sun_today_match:
                nakshatra_today_match = False
            if nakshatra_tomorrow_match and not sun_tomorrow_match:
                nakshatra_tomorrow_match = False

            if not nakshatra_today_match and not nakshatra_tomorrow_match:
                return None

        requires_purnima = bool(rule.get("requires_purnima", False))
        if requires_purnima:
            tithi_today = today.get("Tithi", {})
            tithi_tomorrow = tomorrow.get("Tithi", {})
            paksha_today = str(tithi_today.get("paksha", ""))
            tithi_index_today = int(tithi_today.get("index", 0))
            paksha_tomorrow = str(tithi_tomorrow.get("paksha", ""))
            tithi_index_tomorrow = int(tithi_tomorrow.get("index", 0))

            is_purnima_today = paksha_today == "Shukla" and tithi_index_today == 15
            is_purnima_tomorrow = (
                paksha_tomorrow == "Shukla" and tithi_index_tomorrow == 15
            )

            if nakshatra_today_match and is_purnima_today:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    date,
                    karmakala_type,
                    required_nakshatra,
                    "nakshatra_and_purnima_match",
                    today_nakshatra_window,
                )
            if nakshatra_tomorrow_match and is_purnima_tomorrow:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    date + datetime.timedelta(days=1),
                    karmakala_type,
                    required_nakshatra,
                    "nakshatra_and_purnima_match",
                    tomorrow_nakshatra_window,
                )
            return None

        if nakshatra_today_match:
            return self.build_nakshatra_result(
                festival_name,
                rule,
                date,
                karmakala_type,
                required_nakshatra,
                "nakshatra_overlaps_karmakala_window"
                if today_nakshatra_window > 0.0
                else "nakshatra_match",
                today_nakshatra_window,
            )
        return self.build_nakshatra_result(
            festival_name,
            rule,
            date + datetime.timedelta(days=1),
            karmakala_type,
            required_nakshatra,
            "nakshatra_overlaps_karmakala_window"
            if tomorrow_nakshatra_window > 0.0
            else "nakshatra_match",
            tomorrow_nakshatra_window,
        )

    def build_nakshatra_result(
        self,
        festival_name: str,
        rule: dict[str, Any],
        observance_date: datetime.date,
        karmakala_type: str,
        nakshatra_name: str,
        reason: str,
        nakshatra_window_overlap_seconds: float = 0.0,
    ) -> dict[str, Any]:
        return {
            "festival_name": festival_name,
            "required_nakshatra": nakshatra_name,
            "karmakala_type": karmakala_type,
            "standard_date": observance_date.isoformat(),
            "observance_date": observance_date.isoformat(),
            "observance_note": None,
            "decision": {
                "nakshatra_based": True,
                "nakshatra_name": nakshatra_name,
                "winning_reason": reason,
                "winning_nakshatra_window_overlap_seconds": nakshatra_window_overlap_seconds,
            },
        }

    def nakshatra_window_overlap_seconds(
        self, details: dict[str, Any], required_nakshatra: str, karmakala_type: str
    ) -> float:
        ctx = details.get("Resolution_Context", {})
        if not ctx:
            return 0.0
        window = self.karmakala_window_jd(karmakala_type, ctx)
        max_overlap = 0.0
        for interval in details.get("Nakshatra_Windows", []) or []:
            if not isinstance(interval, dict):
                continue
            name = str(interval.get("name") or interval.get("nakshatra") or "")
            if not name or name.lower() != required_nakshatra.lower():
                continue
            start = self.extract_jd(
                interval.get("start_jd")
                if "start_jd" in interval
                else (interval.get("start") or {})
            )
            end = self.extract_jd(
                interval.get("end_jd")
                if "end_jd" in interval
                else (interval.get("end") or {})
            )
            if start is None or end is None or end <= start:
                continue
            max_overlap = max(
                max_overlap,
                self.interval_overlap_seconds(
                    {"start_jd": start, "end_jd": end}, window
                ),
            )
        return max_overlap

    def derive_target_interval(
        self,
        target_abs: int,
        today_abs: int,
        tomorrow_abs: int,
        ctx_today: dict[str, Any],
        ctx_tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        if today_abs == target_abs:
            return {
                "start_jd": float(ctx_today.get("tithi_start_jd", 0.0)),
                "end_jd": float(ctx_today.get("tithi_end_jd", 0.0)),
            }
        if tomorrow_abs == target_abs:
            return {
                "start_jd": float(ctx_tomorrow.get("tithi_start_jd", 0.0)),
                "end_jd": float(ctx_tomorrow.get("tithi_end_jd", 0.0)),
            }

        # Transition e.g., 30 -> 1
        today_plus_one = (today_abs % 30) + 1
        if today_plus_one == target_abs:
            target_end = float(
                ctx_tomorrow.get(
                    "prev_tithi_end_jd",
                    ctx_tomorrow.get(
                        "tithi_start_jd", ctx_tomorrow.get("tithi_end_jd", 0.0)
                    ),
                )
            )
            return {
                "start_jd": float(ctx_today.get("tithi_end_jd", 0.0)),
                "end_jd": target_end,
            }
        return None

    def derive_target_intervals(
        self,
        required_tithis: list[int],
        paksha: str,
        today_abs: int,
        tomorrow_abs: int,
        ctx_today: dict[str, Any],
        ctx_tomorrow: dict[str, Any],
    ) -> list[dict[str, Any]]:
        intervals = []
        for tithi in required_tithis:
            target_abs = (15 + tithi) if paksha == "Krishna" else tithi
            interval = self.derive_target_interval(
                target_abs, today_abs, tomorrow_abs, ctx_today, ctx_tomorrow
            )
            if interval is None:
                continue
            intervals.append(
                {
                    "tithi": tithi,
                    "interval": interval,
                }
            )
        return intervals

    def assert_valid_festival_rule(self, name: str, rule: dict[str, Any]) -> None:
        kala = self.normalize_karmakala_type(str(rule.get("karmakala_type", "sunrise")))
        if kala not in self.SUPPORTED_KARMAKALA_TYPES:
            raise ValueError(f"Unknown karmakala_type '{kala}' for {name}")

        for field in ["vriddhi_preference", "kshaya_preference"]:
            if field in rule and rule[field] not in ["first", "last"]:
                raise ValueError(f"Invalid {field} for {name}")

    def is_executable_resolver_profile(self, rule: dict[str, Any]) -> bool:
        resolver_compatibility = str(rule.get("resolver_compatibility", "full"))
        if resolver_compatibility in ("", "full"):
            return True
        return bool(rule.get("allow_partial_resolver_execution", False))

    def normalize_karmakala_type(self, type_str: str) -> str:
        if type_str in ("nishita", "midnight"):
            return "nishitha"
        if type_str == "sayahna":
            return "sayankala"
        if type_str == "pratah":
            return "pratah_kal"
        return type_str

    def compare_resolved_festival_outcome(
        self, left: dict[str, Any], right: dict[str, Any]
    ) -> int:
        if left["score"] != right["score"]:
            return -1 if left["score"] > right["score"] else 1
        if left["required_tithi"] != right["required_tithi"]:
            return -1 if left["required_tithi"] < right["required_tithi"] else 1
        return -1 if left["winner"]["day_offset"] < right["winner"]["day_offset"] else 1

    def resolve_rule_paksha(
        self,
        rule: dict[str, Any],
        calendar: dict[str, Any],
        fallback_paksha: str = "Shukla",
    ) -> Any:
        try:
            from config import PANCHANGA_CALENDAR_TYPE

            cal_val = str(PANCHANGA_CALENDAR_TYPE)
        except Exception:
            cal_val = "Amanta"

        calendar_type = str(calendar.get("Calendar_Type", cal_val)).lower()
        if calendar_type == "purnimanta" and "paksha_purnimanta" in rule:
            return rule["paksha_purnimanta"]

        if calendar_type != "purnimanta" and "paksha_amanta" in rule:
            return rule["paksha_amanta"]

        return rule.get("paksha", fallback_paksha)

    def resolve_chandra_darshana_festival(
        self,
        festival_name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        today_candidate = self.build_chandra_darshana_candidate(
            date, today, tomorrow, 0, rule
        )
        if today_candidate is not None:
            return self.build_chandra_darshana_result(
                festival_name, rule, today_candidate
            )

        tomorrow_candidate = self.build_chandra_darshana_candidate(
            date + datetime.timedelta(days=1), tomorrow, None, 1, rule
        )
        if tomorrow_candidate is not None:
            return self.build_chandra_darshana_result(
                festival_name, rule, tomorrow_candidate
            )

        return None

    def build_chandra_darshana_candidate(
        self,
        date: datetime.date,
        details: dict[str, Any],
        next_details: dict[str, Any] | None,
        day_offset: int,
        rule: dict[str, Any],
    ) -> dict[str, Any] | None:
        visibility_window = self.chandra_darshana_visibility_window(details)
        if visibility_window is None:
            return None

        moon_visibility_seconds = max(
            0.0, (visibility_window["end_jd"] - visibility_window["start_jd"]) * 86400.0
        )
        visibility_assessment = self.assess_chandra_darshana_visibility(
            details, moon_visibility_seconds, rule
        )
        if not bool(visibility_assessment["visible"]):
            return None

        for target_tithi in (1, 2):
            target_interval = self.derive_snapshot_tithi_interval(
                target_tithi, "Shukla", details, next_details
            )
            if target_interval is None:
                continue

            overlap_seconds = self.interval_overlap_seconds(
                target_interval, visibility_window
            )
            ctx = details.get("Resolution_Context", {})
            sunrise_jd = float(ctx.get("sunrise_jd", 0.0))
            sunset_jd = float(ctx.get("sunset_jd", 0.0))
            target_at_sunrise = sunrise_jd > 0.0 and self.is_target_at_point(
                sunrise_jd, target_interval
            )
            target_daylight_overlap_seconds = (
                self.interval_overlap_seconds(
                    target_interval, {"start_jd": sunrise_jd, "end_jd": sunset_jd}
                )
                if sunrise_jd > 0.0 and sunset_jd > sunrise_jd
                else 0.0
            )

            if overlap_seconds <= 0.0 and target_daylight_overlap_seconds <= 0.0:
                continue

            return {
                "date": date.isoformat(),
                "day_offset": day_offset,
                "required_tithi": target_tithi,
                "target_interval": target_interval,
                "visibility_window": visibility_window,
                "target_at_sunrise": target_at_sunrise,
                "target_at_karmakala": overlap_seconds > 0.0,
                "target_window_overlap_seconds": overlap_seconds,
                "target_daylight_overlap_seconds": target_daylight_overlap_seconds,
                "moon_visibility_seconds": moon_visibility_seconds,
                "visibility_assessment": visibility_assessment,
                "reason": (
                    "chandra_darshana_pratipada_visible_after_sunset"
                    if target_tithi == 1
                    else "chandra_darshana_dwitiya_visible_after_sunset"
                ),
            }

        return None

    def build_chandra_darshana_result(
        self, festival_name: str, rule: dict[str, Any], winner: dict[str, Any]
    ) -> dict[str, Any]:
        target_interval = winner["target_interval"]
        visibility_window = winner["visibility_window"]
        overlap_seconds = float(winner["target_window_overlap_seconds"])
        daylight_overlap_seconds = float(
            winner.get("target_daylight_overlap_seconds", 0.0)
        )
        moon_visibility_seconds = float(winner["moon_visibility_seconds"])

        return {
            "festival_name": festival_name,
            "required_tithi": int(winner["required_tithi"]),
            "paksha": "Shukla",
            "karmakala_type": str(
                rule.get("karmakala_type", "chandra_darshana_visibility")
            ),
            "tithi_at_karmakala_today": winner["day_offset"] == 0
            and overlap_seconds > 0.0,
            "tithi_at_karmakala_tomorrow": winner["day_offset"] == 1
            and overlap_seconds > 0.0,
            "tithi_coverage_seconds_today": overlap_seconds
            if winner["day_offset"] == 0
            else 0.0,
            "tithi_coverage_seconds_tomorrow": overlap_seconds
            if winner["day_offset"] == 1
            else 0.0,
            "tithi_at_sunrise_today": winner["day_offset"] == 0
            and bool(winner["target_at_sunrise"]),
            "tithi_at_sunrise_tomorrow": winner["day_offset"] == 1
            and bool(winner["target_at_sunrise"]),
            "is_tithi_vriddhi": False,
            "is_tithi_kshaya": False,
            "target_tithi_start_jd": float(target_interval["start_jd"]),
            "target_tithi_end_jd": float(target_interval["end_jd"]),
            "standard_date": str(winner["date"]),
            "observance_date": str(winner["date"]),
            "observance_note": None,
            "visibility_window": {
                "start_jd": float(visibility_window["start_jd"]),
                "end_jd": float(visibility_window["end_jd"]),
                "start_iso": str(visibility_window["start_iso"]),
                "end_iso": str(visibility_window["end_iso"]),
            },
            "decision": {
                "strict_karmakala": True,
                "require_karmakala_match": True,
                "vriddhi_preference": None,
                "kshaya_preference": None,
                "preferred_nakshatra": None,
                "winning_reason": str(winner["reason"]),
                "winning_score": 1500
                + min(240, int(math.floor(overlap_seconds / 60.0))),
                "winning_window_overlap_seconds": overlap_seconds,
                "winning_window_coverage_ratio": min(
                    1.0, overlap_seconds / moon_visibility_seconds
                )
                if moon_visibility_seconds > 0.0
                else 0.0,
                "target_tithi_daylight_overlap_seconds": daylight_overlap_seconds,
                "moon_visibility_start_jd": float(visibility_window["start_jd"]),
                "moon_visibility_end_jd": float(visibility_window["end_jd"]),
                "moon_visibility_seconds": moon_visibility_seconds,
                "visibility_assessment": winner.get("visibility_assessment", {}),
                "bhadra_decision": {
                    "applicable": False,
                    "rejected": False,
                    "preferred": False,
                    "reason": None,
                },
                "rule_rejection_reason": None,
            },
        }

    def chandra_darshana_visibility_window(
        self, details: dict[str, Any]
    ) -> dict[str, Any] | None:
        ctx = details.get("Resolution_Context", {})
        sunset_jd = float(ctx.get("sunset_jd", 0.0))
        next_sunrise_jd = float(ctx.get("next_sunrise_jd", 0.0))
        moonset_jd = self._truncate_jd_to_second(
            self.extract_jd(details.get("Moonset_JD", details.get("Moonset")))
            or self.extract_jd(ctx.get("moonset_jd"))
        )

        if (
            sunset_jd <= 0.0
            or next_sunrise_jd <= sunset_jd
            or moonset_jd is None
            or moonset_jd <= sunset_jd
        ):
            return None

        end_jd = min(moonset_jd, next_sunrise_jd)
        if end_jd <= sunset_jd:
            return None

        return {
            "start_jd": sunset_jd,
            "end_jd": end_jd,
            "start": ctx.get("sunset_iso"),
            "end": details.get("Moonset_ISO"),
            "start_iso": ctx.get("sunset_iso"),
            "end_iso": details.get("Moonset_ISO"),
        }

    def derive_snapshot_tithi_interval(
        self,
        target_tithi: int,
        paksha: str,
        details: dict[str, Any],
        next_details: dict[str, Any] | None,
    ) -> dict[str, float] | None:
        target_abs = 15 + target_tithi if paksha == "Krishna" else target_tithi
        ctx = details.get("Resolution_Context", {})
        if not ctx:
            return None

        current_abs = int(ctx.get("tithi_index_abs", 0))
        if current_abs == target_abs:
            return {
                "start_jd": float(ctx.get("tithi_start_jd", 0.0)),
                "end_jd": float(ctx.get("tithi_end_jd", 0.0)),
            }

        next_abs = (current_abs % 30) + 1
        if next_abs != target_abs:
            return None

        start_jd = float(ctx.get("tithi_end_jd", 0.0))
        if start_jd <= 0.0:
            return None

        next_ctx = (
            next_details.get("Resolution_Context", {})
            if isinstance(next_details, dict)
            else {}
        )
        end_jd = (
            float(next_ctx.get("tithi_end_jd", 0.0))
            if next_ctx and int(next_ctx.get("tithi_index_abs", 0)) == target_abs
            else float(ctx.get("next_sunrise_jd", 0.0))
        )
        if end_jd <= start_jd:
            return None
        return {"start_jd": start_jd, "end_jd": end_jd}

    def assess_chandra_darshana_visibility(
        self,
        details: dict[str, Any],
        moon_visibility_seconds: float,
        rule: dict[str, Any],
    ) -> dict[str, Any]:
        ctx = details.get("Resolution_Context", {})
        elongation = float(ctx.get("moon_sun_elongation_at_sunset_degrees", 0.0))
        illumination_percent = float(
            ctx.get("moon_illumination_at_sunset_percent", 0.0)
        )
        lag_minutes = moon_visibility_seconds / 60.0

        min_lag_minutes = float(
            rule.get("chandra_darshana_visibility_min_lag_minutes", 38.0)
        )
        min_elongation_degrees = float(
            rule.get("chandra_darshana_visibility_min_elongation_degrees", 9.0)
        )
        hard_elongation_floor_degrees = float(
            rule.get("chandra_darshana_visibility_hard_elongation_floor_degrees", 7.0)
        )
        min_illumination_percent = float(
            rule.get("chandra_darshana_visibility_min_illumination_percent", 0.8)
        )

        passes_hard_elongation_floor = elongation >= hard_elongation_floor_degrees
        passes_lag = lag_minutes >= min_lag_minutes
        passes_elongation = elongation >= min_elongation_degrees
        passes_illumination = illumination_percent >= min_illumination_percent

        return {
            "model": "simplified_modern_crescent_visibility",
            "visible": passes_hard_elongation_floor
            and passes_lag
            and (passes_elongation or passes_illumination),
            "lag_minutes": lag_minutes,
            "elongation_degrees": elongation,
            "illumination_percent": illumination_percent,
            "min_lag_minutes": min_lag_minutes,
            "min_elongation_degrees": min_elongation_degrees,
            "hard_elongation_floor_degrees": hard_elongation_floor_degrees,
            "min_illumination_percent": min_illumination_percent,
            "passes_lag": passes_lag,
            "passes_elongation": passes_elongation,
            "passes_hard_elongation_floor": passes_hard_elongation_floor,
            "passes_illumination": passes_illumination,
            "basis": "modern_astronomical_heuristic_not_classical",
        }

    def build_candidate(
        self,
        date: datetime.date,
        details: dict[str, Any],
        target_interval: dict[str, Any],
        karmakala_type: str,
        day_offset: int,
        rule: dict[str, Any],
    ) -> dict[str, Any]:
        ctx = details.get("Resolution_Context", {})
        moonrise_jd = self.extract_jd(
            details.get("Moonrise_JD") or details.get("Moonrise")
        )
        if moonrise_jd is not None:
            ctx = dict(ctx)
            ctx["moonrise_jd"] = moonrise_jd
        karmakala_jd = self.karmakala_jd(karmakala_type, ctx)
        karmakala_window = self.karmakala_window_jd(karmakala_type, ctx)
        sunrise_jd = float(ctx.get("sunrise_jd", 0.0))
        sunset_jd = float(ctx.get("sunset_jd", 0.0))
        next_sunrise_jd = float(ctx.get("next_sunrise_jd", 0.0))
        dinamana_seconds = (
            max(0.0, (sunset_jd - sunrise_jd) * 86400.0)
            if sunset_jd > sunrise_jd
            else 0.0
        )
        ratrimana_seconds = (
            max(0.0, (next_sunrise_jd - sunset_jd) * 86400.0)
            if next_sunrise_jd > sunset_jd
            else 0.0
        )
        prev_tithi_end_jd = float(ctx.get("prev_tithi_end_jd", 0.0))
        nakshatra_name = str(details.get("Nakshatra", {}).get("name", ""))
        required_nakshatra = str(rule.get("nakshatra", ""))
        required_weekday = rule.get("weekday")

        target_window_overlap_seconds = self.interval_overlap_seconds(
            target_interval, karmakala_window
        )
        target_at_sunrise = self.is_target_at_point(sunrise_jd, target_interval)
        target_at_karmakala_point = (
            target_at_sunrise
            if bool(rule.get("require_sunrise_vyapini", False))
            else self.is_target_at_point(karmakala_jd, target_interval)
        )
        target_at_karmakala = target_at_karmakala_point or (
            target_window_overlap_seconds > 0.0
            and not bool(rule.get("require_sunrise_vyapini", False))
        )
        target_during_observance = (target_interval["start_jd"] < next_sunrise_jd) and (
            target_interval["end_jd"] > sunrise_jd
        )
        forbidden_prev_tithi_at = rule.get("forbid_previous_tithi_at")
        forbidden_prev_tithi_jd = (
            self.karmakala_jd(forbidden_prev_tithi_at, ctx)
            if isinstance(forbidden_prev_tithi_at, str) and forbidden_prev_tithi_at
            else None
        )
        prev_tithi_at_forbidden_point = (
            isinstance(forbidden_prev_tithi_jd, float)
            and prev_tithi_end_jd > forbidden_prev_tithi_jd
        )
        required_prev_tithi_at = rule.get("require_previous_tithi_at")
        required_prev_tithi_jd = (
            self.karmakala_jd(required_prev_tithi_at, ctx)
            if isinstance(required_prev_tithi_at, str) and required_prev_tithi_at
            else None
        )
        prev_tithi_at_required_point = (
            isinstance(required_prev_tithi_jd, float)
            and prev_tithi_end_jd > required_prev_tithi_jd
        )

        score = 0
        reason = "target_during_observance"

        if target_at_karmakala:
            score += 1000
            reason = "target_at_karmakala"
            score += min(240, int(math.floor(target_window_overlap_seconds / 60.0)))
        elif target_at_sunrise:
            score += 700
            reason = "target_at_sunrise"
        elif target_during_observance:
            score += 300

        if bool(rule.get("prefer_growth_before_score", False)):
            if rule.get("vriddhi_preference") == "last":
                score += day_offset * 500
            elif rule.get("vriddhi_preference") == "first":
                score -= day_offset * 500

        karmakala_window_duration_seconds = max(
            0.0, (karmakala_window["end_jd"] - karmakala_window["start_jd"]) * 86400.0
        )
        target_window_coverage_ratio = (
            min(1.0, target_window_overlap_seconds / karmakala_window_duration_seconds)
            if karmakala_window_duration_seconds > 0.0
            else 0.0
        )
        if (
            bool(rule.get("prefer_full_karmakala_coverage", False))
            and target_window_coverage_ratio >= 0.999
        ):
            score += 300
            reason = "target_covers_full_karmakala"

        bhadra_decision = self.bhadra_decision(details, karmakala_window, rule)
        if bhadra_decision["rejected"]:
            score -= 10000
        elif bhadra_decision["preferred"]:
            score += 180
            reason = "bhadra_puchha_or_clear_pradosha"

        # Carbon weekday maps 0 (Mon) -> 6 (Sun). Rule weekday uses 0 (Sun) -> 6 (Sat)
        # Python weekday maps 0 (Mon) -> 6 (Sun).
        py_weekday = date.weekday()
        carbon_weekday = (py_weekday + 1) % 7  # 0 (Sun) to 6 (Sat)

        if required_weekday is not None and int(required_weekday) == carbon_weekday:
            score += 150

        prefer_weekdays = [int(w) for w in rule.get("prefer_weekdays", [])]
        preferred_weekday_matches = (
            bool(prefer_weekdays) and carbon_weekday in prefer_weekdays
        )
        if preferred_weekday_matches:
            score += 100

        if required_nakshatra and required_nakshatra.lower() == nakshatra_name.lower():
            score += 125

        rule_rejection_reason = self.rule_rejection_reason(date, details, rule) or (
            bhadra_decision["reason"] if bhadra_decision["rejected"] else None
        )
        if rule_rejection_reason is not None:
            score -= 10000

        if prev_tithi_end_jd > karmakala_jd:
            score -= 50

        return {
            "date": date.isoformat(),
            "day_offset": day_offset,
            "target_at_karmakala": target_at_karmakala,
            "target_at_sunrise": target_at_sunrise,
            "target_during_observance": target_during_observance,
            "weekday_matches": required_weekday is None
            or int(required_weekday) == carbon_weekday,
            "preferred_weekday_matches": preferred_weekday_matches,
            "nakshatra_matches": required_nakshatra != ""
            and required_nakshatra.lower() == nakshatra_name.lower(),
            "prev_tithi_at_karmakala": prev_tithi_end_jd > karmakala_jd,
            "prev_tithi_at_sunrise": prev_tithi_end_jd > sunrise_jd,
            "prev_tithi_at_forbidden_karmakala": prev_tithi_at_forbidden_point,
            "prev_tithi_at_required_point": prev_tithi_at_required_point,
            "target_window_start_jd": karmakala_window["start_jd"],
            "target_window_end_jd": karmakala_window["end_jd"],
            "sunrise_jd": sunrise_jd,
            "sunset_jd": sunset_jd,
            "next_sunrise_jd": next_sunrise_jd,
            "dinamana_seconds": dinamana_seconds,
            "ratrimana_seconds": ratrimana_seconds,
            "day_muhurta_seconds": dinamana_seconds / 15.0,
            "night_muhurta_seconds": ratrimana_seconds / 15.0,
            "day_normalized_division_seconds": dinamana_seconds / 30.0,
            "night_normalized_division_seconds": ratrimana_seconds / 30.0,
            "target_interval_start_jd": target_interval["start_jd"],
            "target_interval_end_jd": target_interval["end_jd"],
            "target_window_overlap_seconds": target_window_overlap_seconds,
            "target_window_duration_seconds": karmakala_window_duration_seconds,
            "target_window_coverage_ratio": target_window_coverage_ratio,
            "bhadra_decision": bhadra_decision,
            "rule_rejected": rule_rejection_reason is not None,
            "rule_rejection_reason": rule_rejection_reason,
            "score": score,
            "reason": reason,
        }

    def is_target_at_point(self, jd: float, target_interval: dict[str, Any]) -> bool:
        return target_interval["start_jd"] <= jd < target_interval["end_jd"]

    def karmakala_jd(self, type_str: str, ctx: dict[str, Any]) -> float:
        window = self.karmakala_window_jd(type_str, ctx)
        return (window["start_jd"] + window["end_jd"]) / 2.0

    def karmakala_window_jd(
        self, type_str: str, ctx: dict[str, Any]
    ) -> dict[str, float]:
        type_str = self.normalize_karmakala_type(type_str)
        sunrise = float(ctx.get("sunrise_jd", 0.0))
        sunset = float(ctx.get("sunset_jd", 0.0))
        nextSunrise = float(ctx.get("next_sunrise_jd", 0.0))
        moonrise = (
            float(ctx.get("moonrise_jd"))
            if ctx.get("moonrise_jd") is not None
            else None
        )
        dayDuration = sunset - sunrise
        nightDuration = nextSunrise - sunset
        dayMuhurta = dayDuration / 15.0
        nightMuhurta = nightDuration / 15.0
        fixedGhati = 24.0 / 1440.0

        if type_str == "sunrise":
            return {"start_jd": sunrise, "end_jd": sunrise}
        if type_str == "arunodaya":
            return {"start_jd": sunrise - (4.0 * fixedGhati), "end_jd": sunrise}
        if type_str == "purvahna":
            return {"start_jd": sunrise, "end_jd": sunrise + (dayDuration / 2.0)}
        if type_str == "pratah_kal":
            return {"start_jd": sunrise, "end_jd": sunrise + (dayDuration / 5.0)}
        if type_str == "pratah_first_third":
            return {"start_jd": sunrise, "end_jd": sunrise + (dayDuration / 15.0)}
        if type_str == "sangava":
            return {
                "start_jd": sunrise + (dayDuration / 5.0),
                "end_jd": sunrise + (dayDuration * 2.0 / 5.0),
            }
        if type_str == "madhyahna":
            return {
                "start_jd": sunrise + (dayDuration * 2.0 / 5.0),
                "end_jd": sunrise + (dayDuration * 3.0 / 5.0),
            }
        if type_str == "daytime":
            return {"start_jd": sunrise, "end_jd": sunset}
        if type_str == "abhijit":
            return {
                "start_jd": sunrise + (7.0 * dayMuhurta),
                "end_jd": sunrise + (8.0 * dayMuhurta),
            }
        if type_str == "aparahna":
            return {
                "start_jd": sunrise + (dayDuration * 3.0 / 5.0),
                "end_jd": sunrise + (dayDuration * 4.0 / 5.0),
            }
        if type_str == "vijaya_kaal":
            return {
                "start_jd": sunrise + (10.0 * dayMuhurta),
                "end_jd": sunrise + (11.0 * dayMuhurta),
            }
        if type_str == "sayankala":
            return {"start_jd": sunrise + (dayDuration * 4.0 / 5.0), "end_jd": sunset}
        if type_str == "sunset":
            return {
                "start_jd": sunset - (1.0 * fixedGhati),
                "end_jd": sunset + (2.0 * fixedGhati),
            }
        if type_str == "prathama_ratri":
            return {"start_jd": sunset, "end_jd": sunset + (nightDuration / 2.0)}
        if type_str == "nishitha":
            return {
                "start_jd": sunset + (nightDuration / 2.0) - (nightMuhurta / 2.0),
                "end_jd": sunset + (nightDuration / 2.0) + (nightMuhurta / 2.0),
            }
        if type_str == "moonrise":
            if moonrise is not None:
                return {"start_jd": moonrise, "end_jd": moonrise}
            raise ValueError(
                "Moonrise karmakala requested but moonrise_jd is unavailable in festival context."
            )
        if type_str == "pradosha":
            return {"start_jd": sunset, "end_jd": sunset + (6.0 * fixedGhati)}
        raise ValueError(f"Unknown karmakala_type '{type_str}' in festival resolver.")

    def interval_overlap_seconds(
        self, target_interval: dict[str, float], window: dict[str, float]
    ) -> float:
        start = max(float(target_interval["start_jd"]), float(window["start_jd"]))
        end = min(float(target_interval["end_jd"]), float(window["end_jd"]))
        return max(0.0, (end - start) * 86400.0)

    def compare_growth_preference(
        self,
        left: dict[str, Any],
        right: dict[str, Any],
        vriddhi: bool,
        kshaya: bool,
        vriddhi_preference: str,
        kshaya_preference: str,
    ) -> int:
        if vriddhi:
            if vriddhi_preference == "last":
                return (
                    -1
                    if right["day_offset"] > left["day_offset"]
                    else (1 if right["day_offset"] < left["day_offset"] else 0)
                )
            return (
                -1
                if left["day_offset"] < right["day_offset"]
                else (1 if left["day_offset"] > right["day_offset"] else 0)
            )
        if kshaya:
            if kshaya_preference == "last":
                return (
                    -1
                    if right["day_offset"] > left["day_offset"]
                    else (1 if right["day_offset"] < left["day_offset"] else 0)
                )
            return (
                -1
                if left["day_offset"] < right["day_offset"]
                else (1 if left["day_offset"] > right["day_offset"] else 0)
            )
        return 0

    def resolve_special_festival_candidate(
        self,
        rule: dict[str, Any],
        candidates: list[dict[str, Any]],
        today: dict[str, Any],
        target_interval: dict[str, Any],
    ) -> dict[str, Any] | None:
        if bool(rule.get("holika_lunar_eclipse_exception", False)):
            return self.resolve_holika_lunar_eclipse_exception(candidates, today)
        if bool(rule.get("janmashtami_truth_table", False)):
            return self.resolve_janmashtami_truth_table(
                candidates, today, target_interval
            )
        if bool(rule.get("vijayadashami_truth_table", False)):
            return self.resolve_vijayadashami_truth_table(candidates)
        if bool(rule.get("govatsa_truth_table", False)):
            return self.resolve_govatsa_truth_table(candidates)
        if bool(rule.get("mahashivaratri_truth_table", False)):
            return self.resolve_mahashivaratri_truth_table(candidates)
        if bool(rule.get("diwali_truth_table", False)):
            return self.resolve_diwali_truth_table(candidates)
        if bool(rule.get("panchami_viddha_allowed", False)):
            return self.resolve_skanda_sashti_truth_table(candidates)
        if bool(rule.get("raksha_bandhan_truth_table", False)):
            return self.resolve_raksha_bandhan_truth_table(candidates, target_interval)
        if bool(rule.get("ashtami_viddha_rejection", False)):
            return self.resolve_ram_navami_truth_table(
                candidates, today, target_interval
            )
        if bool(rule.get("trayodashi_viddha_rejection", False)) or bool(
            rule.get("previous_tithi_viddha_rejection", False)
        ):
            return self.resolve_generic_viddha_rejection_table(
                candidates,
                bool(rule.get("kshaya_accept_previous_tithi_vedha", False)),
                str(rule.get("vriddhi_preference", "last")),
                str(rule.get("kshaya_preference", "first")),
            )
        return None

    def uses_exclusive_truth_table(self, rule: dict[str, Any]) -> bool:
        return any(
            bool(rule.get(flag, False))
            for flag in (
                "janmashtami_truth_table",
                "vijayadashami_truth_table",
                "govatsa_truth_table",
                "mahashivaratri_truth_table",
                "diwali_truth_table",
                "panchami_viddha_allowed",
                "raksha_bandhan_truth_table",
                "ashtami_viddha_rejection",
                "trayodashi_viddha_rejection",
                "previous_tithi_viddha_rejection",
            )
        )

    def resolve_skanda_sashti_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0]
        day2 = candidates[1]

        day1_starts_before_sunset = day1["target_interval_start_jd"] < day1["sunset_jd"]
        day1_is_panchami_at_sunrise_day = not day1["target_at_sunrise"]

        if (
            day1["target_during_observance"]
            and day1["target_at_karmakala"]
            and not day1["rule_rejected"]
            and day1_is_panchami_at_sunrise_day
            and day1_starts_before_sunset
        ):
            return self.mark_special_winner(
                day1, "skanda_sashti_panchami_viddha_evening_match"
            )
        if (
            day2["target_at_sunrise"]
            and day2["target_during_observance"]
            and not day2["rule_rejected"]
        ):
            return self.mark_special_winner(day2, "skanda_sashti_shuddha_sunrise_match")
        if day2["target_at_karmakala"] and not day2["rule_rejected"]:
            return self.mark_special_winner(day2, "skanda_sashti_evening_day2_match")
        return (
            self.mark_special_winner(day1, "skanda_sashti_fallback_day1")
            if day1["target_during_observance"] and not day1["rule_rejected"]
            else None
        )

    def resolve_generic_viddha_rejection_table(
        self,
        candidates: list[dict[str, Any]],
        kshaya_accept_viddha: bool,
        vriddhi_preference: str,
        kshaya_preference: str,
    ) -> dict[str, Any]:
        day1 = candidates[0]
        day2 = candidates[1]

        day1_vyapti = day1["target_window_overlap_seconds"] > 0
        day2_vyapti = day2["target_window_overlap_seconds"] > 0

        day1_viddha = bool(day1.get("prev_tithi_at_sunrise", False))
        day2_viddha = bool(day2.get("prev_tithi_at_sunrise", False))

        if day1_vyapti and not day1_viddha:
            return self.mark_special_winner(day1, "generic_shuddha_day1")

        if day2_vyapti and not day2_viddha:
            return self.mark_special_winner(day2, "generic_shuddha_day2")

        if day1_vyapti and day2_vyapti:
            if vriddhi_preference == "first":
                return self.mark_special_winner(day1, "generic_vriddhi_viddha_first")
            return self.mark_special_winner(day2, "generic_vriddhi_viddha_last")

        if day1_vyapti:
            if kshaya_accept_viddha:
                return self.mark_special_winner(day1, "generic_accept_viddha_day1")
        elif day2_vyapti and kshaya_accept_viddha:
            return self.mark_special_winner(day2, "generic_accept_viddha_day2")

        if kshaya_preference == "first":
            return self.mark_special_winner(day1, "generic_kshaya_fallback_first")

        return self.mark_special_winner(day2, "generic_kshaya_fallback_last")

    def resolve_holika_lunar_eclipse_exception(
        self, candidates: list[dict[str, Any]], today: dict[str, Any]
    ) -> dict[str, Any] | None:
        if not self.lunar_eclipse_on_day(today):
            return None
        if candidates[1]["target_at_karmakala"] and not candidates[1]["rule_rejected"]:
            return self.mark_special_winner(
                candidates[1], "holika_lunar_eclipse_shift_to_second_pradosha"
            )
        if (
            candidates[0]["target_during_observance"]
            and not candidates[0]["rule_rejected"]
        ):
            return self.mark_special_winner(
                candidates[0], "holika_lunar_eclipse_perform_on_first_night"
            )
        return None

    def resolve_janmashtami_truth_table(
        self,
        candidates: list[dict[str, Any]],
        today: dict[str, Any],
        target_interval: dict[str, Any],
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        if (
            day1["target_at_karmakala"]
            and day1["nakshatra_matches"]
            and day1["preferred_weekday_matches"]
        ):
            return self.mark_special_winner(day1, "janmashtami_jayanti_yoga_day1")
        if (
            day2["target_at_karmakala"]
            and day2["nakshatra_matches"]
            and day2["preferred_weekday_matches"]
        ):
            return self.mark_special_winner(day2, "janmashtami_jayanti_yoga_day2")
        if self.previous_tithi_active_at_point(today, target_interval, "sunset"):
            return self.mark_special_winner(
                day2, "janmashtami_saptami_viddha_choose_day2"
            )
        if day1["nakshatra_matches"] and not day2["nakshatra_matches"]:
            return self.mark_special_winner(day1, "janmashtami_shuddha_rohini_day1")
        if not day1["nakshatra_matches"] and day2["nakshatra_matches"]:
            return self.mark_special_winner(day2, "janmashtami_shuddha_rohini_day2")
        if day1["nakshatra_matches"]:
            return self.mark_special_winner(
                day2, "janmashtami_rohini_both_days_choose_day2"
            )
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(day1, "janmashtami_nishitha_only_day1")
        if day2["target_during_observance"]:
            return self.mark_special_winner(
                day2,
                "janmashtami_nishitha_day2_or_both"
                if day2["target_at_karmakala"]
                else "janmashtami_no_rohini_default_day2",
            )
        return (
            self.mark_special_winner(day1, "janmashtami_no_rohini_fallback_day1")
            if day1["target_during_observance"]
            else None
        )

    def resolve_vijayadashami_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(day1, "vijayadashami_vijaya_kaal_only_day1")
        if not day1["target_at_karmakala"] and day2["target_at_karmakala"]:
            return self.mark_special_winner(day2, "vijayadashami_vijaya_kaal_only_day2")
        if day1["target_at_karmakala"]:
            if day1["nakshatra_matches"]:
                return self.mark_special_winner(
                    day1, "vijayadashami_both_vijaya_kaal_shravana_day1"
                )
            if day2["nakshatra_matches"]:
                return self.mark_special_winner(
                    day2, "vijayadashami_both_vijaya_kaal_shravana_day2"
                )
            return self.mark_special_winner(
                day1, "vijayadashami_both_vijaya_kaal_table_day1"
            )
        if (
            day1["target_during_observance"]
            and day1["target_interval_end_jd"] <= day1["target_window_start_jd"]
        ):
            return None
        if day1["target_during_observance"] and day1["nakshatra_matches"]:
            return self.mark_special_winner(day1, "vijayadashami_kshaya_shravana_day1")
        if day2["target_during_observance"] and day2["nakshatra_matches"]:
            return self.mark_special_winner(day2, "vijayadashami_kshaya_shravana_day2")
        if day2["target_during_observance"]:
            return self.mark_special_winner(day2, "vijayadashami_kshaya_default_day2")
        return (
            self.mark_special_winner(day1, "vijayadashami_kshaya_fallback_day1")
            if day1["target_during_observance"]
            else None
        )

    def resolve_govatsa_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(day1, "govatsa_pradosha_only_day1")
        if not day1["target_at_karmakala"] and day2["target_at_karmakala"]:
            return self.mark_special_winner(day2, "govatsa_pradosha_only_day2")
        if day1["target_at_karmakala"]:
            return self.mark_special_winner(day2, "govatsa_equal_pradosha_choose_day2")
        return None

    def resolve_mahashivaratri_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        day1_full = day1["target_window_coverage_ratio"] >= 0.999
        day2_full = day2["target_window_coverage_ratio"] >= 0.999
        if day1_full and not day2_full:
            return self.mark_special_winner(
                day1, "mahashivaratri_day1_full_over_day2_partial"
            )
        if not day1_full and day2_full:
            return self.mark_special_winner(
                day2, "mahashivaratri_day2_full_over_day1_partial"
            )
        if day1_full:
            return self.mark_special_winner(
                day2, "mahashivaratri_both_full_nishitha_choose_day2"
            )
        if (
            day1["target_window_overlap_seconds"]
            > day2["target_window_overlap_seconds"]
            and day1["target_window_overlap_seconds"] > 0
        ):
            return self.mark_special_winner(day1, "mahashivaratri_day1_longer_overlap")
        if (
            day2["target_window_overlap_seconds"]
            > day1["target_window_overlap_seconds"]
            and day2["target_window_overlap_seconds"] > 0
        ):
            return self.mark_special_winner(day2, "mahashivaratri_day2_longer_overlap")
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(day1, "mahashivaratri_nishitha_only_day1")
        if not day1["target_at_karmakala"] and day2["target_at_karmakala"]:
            return self.mark_special_winner(day2, "mahashivaratri_nishitha_only_day2")
        return None

    def resolve_diwali_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(day1, "diwali_d1_only_pradosha")
        if not day1["target_at_karmakala"] and day2["target_at_karmakala"]:
            return self.mark_special_winner(day2, "diwali_d2_only_pradosha")
        if day1["target_at_karmakala"]:
            return self.mark_special_winner(day2, "diwali_both_pradosha_d2")
        return self.mark_special_winner(day1, "diwali_both_avyapti_d1")

    def resolve_raksha_bandhan_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        next_sunrise_jd = float(day2.get("sunrise_jd", 0.0))
        threshold_seconds = (
            self.RAKSHA_BANDHAN_UDAYA_PURNIMA_THRESHOLD_MUHURTAS
            * float(day2.get("day_muhurta_seconds", 0.0))
        )
        post_sunrise_purnima_seconds = (
            max(0.0, (target_interval["end_jd"] - next_sunrise_jd) * 86400.0)
            if self.is_target_at_point(next_sunrise_jd, target_interval)
            else 0.0
        )
        use_udaya_purnima = (
            threshold_seconds > 0.0
            and post_sunrise_purnima_seconds >= threshold_seconds
        )
        winner = dict(day2 if use_udaya_purnima else day1)
        if not winner["target_during_observance"]:
            return None

        winner["reason"] = (
            "raksha_bandhan_udaya_purnima_3_muhurta"
            if use_udaya_purnima
            else "raksha_bandhan_previous_day_fallback"
        )
        winner["score"] = max(int(winner.get("score", 0)), 20_000)
        winner["raksha_bandhan_selection"] = {
            "selection_rule": "UDAYA_PURNIMA_3_MUHURTA"
            if use_udaya_purnima
            else "PREVIOUS_DAY_FALLBACK",
            "previous_day_fallback_selected": not use_udaya_purnima,
            "post_sunrise_purnima_seconds": post_sunrise_purnima_seconds,
            "post_sunrise_purnima_minutes": post_sunrise_purnima_seconds / 60.0,
            "minimum_post_sunrise_purnima_muhurtas": self.RAKSHA_BANDHAN_UDAYA_PURNIMA_THRESHOLD_MUHURTAS,
            "minimum_post_sunrise_purnima_seconds": threshold_seconds,
            "minimum_post_sunrise_purnima_minutes": threshold_seconds / 60.0,
            "day_muhurta_seconds": float(day2.get("day_muhurta_seconds", 0.0)),
            "day_muhurta_minutes": float(day2.get("day_muhurta_seconds", 0.0)) / 60.0,
            "dinamana_seconds": float(day2.get("dinamana_seconds", 0.0)),
            "basis": "dynamic_dinamana_day_muhurta",
            "tradition_profiles": ["STRICT_CURRENT_TITHI", "ASSIGNED_FESTIVAL_DAY"],
            "instant_restrictions": [
                "eclipse_restriction_if_enabled",
                "bhadra_prohibited",
            ],
        }
        return winner

    def resolve_ram_navami_truth_table(
        self,
        candidates: list[dict[str, Any]],
        today: dict[str, Any],
        target_interval: dict[str, Any],
    ) -> dict[str, Any]:
        day1, day2 = candidates[0], candidates[1]
        day1_vyapti = day1["target_window_overlap_seconds"] > 0
        day2_vyapti = day2["target_window_overlap_seconds"] > 0

        if day1_vyapti and day2_vyapti:
            if self.previous_tithi_active_at_point(today, target_interval, "sunrise"):
                return self.mark_special_winner(
                    day2, "ram_navami_vriddhi_ashtami_viddha_reject_day1"
                )
            return self.mark_special_winner(day1, "ram_navami_vriddhi_choose_day1")

        if not day1_vyapti and not day2_vyapti:
            return self.mark_special_winner(
                day1, "ram_navami_kshaya_choose_combined_day"
            )

        return (
            self.mark_special_winner(day1, "ram_navami_shuddha_day1")
            if day1_vyapti
            else self.mark_special_winner(day2, "ram_navami_shuddha_day2")
        )

    def mark_special_winner(
        self, candidate: dict[str, Any], reason: str
    ) -> dict[str, Any]:
        winner = dict(candidate)
        winner["reason"] = reason
        winner["score"] = max(int(winner.get("score", 0)), 20000)
        return winner

    def previous_tithi_active_at_point(
        self, details: dict[str, Any], target_interval: dict[str, Any], point_type: str
    ) -> bool:
        ctx = details.get("Resolution_Context", {})
        if not ctx:
            return False
        point_jd = self.karmakala_point_jd(point_type, ctx)
        return float(target_interval["start_jd"]) > point_jd

    def karmakala_point_jd(self, type_str: str, ctx: dict[str, Any]) -> float:
        if type_str == "sunrise":
            return float(ctx.get("sunrise_jd", 0.0))
        if type_str == "sunset":
            return float(ctx.get("sunset_jd", 0.0))
        return self.karmakala_jd(type_str, ctx)

    def rule_rejection_reason(
        self, date: datetime.date, details: dict[str, Any], rule: dict[str, Any]
    ) -> str | None:
        reject = rule.get("reject_weekday_nakshatra") or {}
        if isinstance(reject, dict) and reject:
            weekday = reject.get("weekday")
            nakshatra = str(reject.get("nakshatra", ""))
            current = str(details.get("Nakshatra", {}).get("name", ""))
            if (
                weekday is not None
                and int(weekday) == ((date.weekday() + 1) % 7)
                and nakshatra.lower() == current.lower()
            ):
                return "rejected_by_weekday_nakshatra_exception"

        if (
            bool(rule.get("chandradarshan_nishedh", False))
            and str(rule.get("chandradarshan_nishedh_mode", "strict")) == "strict"
        ):
            if self.moon_visible_after_sunset(details):
                return "rejected_by_chandradarshan_nishedh"
        return None

    def bhadra_decision(
        self,
        details: dict[str, Any],
        karmakala_window: dict[str, float],
        rule: dict[str, Any],
    ) -> dict[str, Any]:
        if not bool(rule.get("avoid_bhadra_mukha", False)):
            return {
                "applicable": False,
                "rejected": False,
                "preferred": False,
                "reason": None,
            }
        bhadra_periods = [p for p in details.get("Bhadra", []) if isinstance(p, dict)]
        if not bhadra_periods:
            return {
                "applicable": True,
                "rejected": False,
                "preferred": True,
                "reason": "no_bhadra_in_window",
            }
        puchha_overlap = False
        for period in bhadra_periods:
            parts = period.get("parts") or {}
            for blocked in ("mukha", "madhya"):
                if self.bhadra_part_overlaps_window(
                    parts.get(blocked) or {}, period, karmakala_window
                ):
                    return {
                        "applicable": True,
                        "rejected": True,
                        "preferred": False,
                        "reason": "rejected_by_bhadra_" + blocked,
                    }
            if self.bhadra_part_overlaps_window(
                parts.get("puchha") or {}, period, karmakala_window
            ):
                puchha_overlap = True
        return {
            "applicable": True,
            "rejected": False,
            "preferred": puchha_overlap
            or bool(rule.get("prefer_bhadra_puchha", False)),
            "reason": "preferred_bhadra_puchha"
            if puchha_overlap
            else (
                "no_bhadra_in_window"
                if bool(rule.get("prefer_bhadra_puchha", False))
                else "bhadra_clear_for_karmakala"
            ),
        }

    def bhadra_part_overlaps_window(
        self,
        part: dict[str, Any],
        period: dict[str, Any],
        karmakala_window: dict[str, float],
    ) -> bool:
        period_start = float(period.get("start_jd", 0.0))
        part_start = self.extract_bhadra_part_boundary(
            part.get("start_jd"), part.get("start_time"), period_start
        )
        part_end = self.extract_bhadra_part_boundary(
            part.get("end_jd"), part.get("end_time"), period_start
        )
        if part_start is None or part_end is None or part_end <= part_start:
            return False
        return min(part_end, karmakala_window["end_jd"]) > max(
            part_start, karmakala_window["start_jd"]
        )

    def extract_bhadra_part_boundary(
        self, jd: Any, relative_time: Any, period_start_jd: float
    ) -> float | None:
        if isinstance(jd, (int, float)):
            return float(jd)
        seconds = self.bhadra_relative_seconds(relative_time)
        if seconds is None:
            return None
        return period_start_jd + seconds / 86400.0

    def bhadra_relative_seconds(self, relative_time: Any) -> float | None:
        if not isinstance(relative_time, str) or not re.match(
            r"^-?\d{2}:\d{2}:\d{2}$", relative_time
        ):
            return None
        sign = -1.0 if relative_time.startswith("-") else 1.0
        h, m, s = [int(x) for x in relative_time.lstrip("-").split(":")]
        return sign * ((h * 3600) + (m * 60) + s)

    def moon_visible_after_sunset(self, details: dict[str, Any]) -> bool:
        ctx = details.get("Resolution_Context", {})
        sunset_jd = float(ctx.get("sunset_jd", 0.0))
        next_sunrise_jd = float(ctx.get("next_sunrise_jd", 0.0))
        if sunset_jd <= 0.0 or next_sunrise_jd <= sunset_jd:
            return False
        moonrise_jd = self._truncate_jd_to_second(
            self.extract_jd(details.get("Moonrise_JD", details.get("Moonrise")))
            or self.extract_jd(ctx.get("moonrise_jd"))
        )
        moonset_jd = self._truncate_jd_to_second(
            self.extract_jd(details.get("Moonset_JD", details.get("Moonset")))
            or self.extract_jd(ctx.get("moonset_jd"))
        )
        if moonrise_jd is None:
            return False
        return moonrise_jd < next_sunrise_jd and (
            moonset_jd is None or moonset_jd > sunset_jd
        )

    def lunar_eclipse_on_day(self, details: dict[str, Any]) -> bool:
        if bool(details.get("Lunar_Eclipse", details.get("lunar_eclipse", False))):
            return True
        for key in ("Eclipse", "Eclipses", "eclipse", "eclipses"):
            for event in list(details.get(key, []) or []):
                if not isinstance(event, dict):
                    continue
                typ = str(
                    event.get(
                        "type", event.get("grahan_type", event.get("eclipse_type", ""))
                    )
                ).lower()
                visible = bool(
                    event.get(
                        "visible",
                        event.get("meets_ritual_minimum", event.get("sutak", True)),
                    )
                )
                if "lunar" in typ and visible:
                    return True
        return False

    def extract_jd(self, value: Any) -> float | None:
        if isinstance(value, dict):
            value = value.get("jd")
        if isinstance(value, (int, float)):
            return float(value)
        return None

    def _truncate_jd_to_second(self, jd: float | None) -> float | None:
        if jd is None:
            return None
        return math.floor((jd * 86400.0) + 1e-9) / 86400.0

    def normalize_month_name(self, month: str) -> str:
        month = month.strip()
        if not month:
            return ""

        # Strip parenthetical suffixes
        import re

        month = re.sub(r"\s*\(.*?\)\s*", "", month)

        # Transliteration replacements
        trans = {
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
        res = []
        for char in month:
            res.append(trans.get(char, char))
        transliterated = "".join(res)
        ascii_only = re.sub(r"[^A-Za-z]", "", transliterated)
        return ascii_only.lower()

    def resolve_nakshatra_number(self, label: str) -> int | None:
        label_norm = self.normalize_label(label)
        if not label_norm:
            return None
        for name, number in self.NAKSHATRA_NUMBERS.items():
            if self.normalize_label(name) == label_norm:
                return number
        # We don't support multi-locale translations here because localization is not required.
        # But we check simple matching.
        for case in Nakshatra:
            if self.normalize_label(case.name) == label_norm:
                return case.value + 1
        return None

    def resolve_snapshot_nakshatra_number(
        self, nakshatra: dict[str, Any]
    ) -> int | None:
        explicit_number = int(nakshatra.get("number", 0))
        if 1 <= explicit_number <= 27:
            return explicit_number

        explicit_index = int(nakshatra.get("index", -1))
        if 0 <= explicit_index <= 26:
            return explicit_index + 1

        name = str(nakshatra.get("name", ""))
        return self.resolve_nakshatra_number(name)

    def normalize_label(self, label: str) -> str:
        label = label.strip()
        if not label:
            return ""
        import re

        label = re.sub(r"\s*\(.*?\)\s*", "", label)
        label = label.lower()
        # Keep letters across scripts and remove symbols
        # \p{L} is not supported directly in Python re unless regex is installed,
        # but we can filter by alphabetical/isalnum characters.
        res = [c for c in label if c.isalpha()]
        return "".join(res)

    def localized_paksha(self, paksha: str) -> str:
        if str(paksha).lower() == "krishna":
            return "Dark Half (waning)"
        if str(paksha).lower() == "shukla":
            return "Bright Half (waxing)"
        return str(paksha)

    def localized_karmakala(self, karmakala_type: str) -> str:
        return {
            "madhyahna": "noon",
            "aparahna": "afternoon",
            "pradosha": "pradosha",
            "nishitha": "nishitha",
            "midnight": "nishitha",
            "sunset": "sunset",
            "vijaya_kaal": "Vijaya Kaal",
        }.get(str(karmakala_type), str(karmakala_type))

    def annotate_month_anomalies(
        self, date_to_details: dict[str, Any]
    ) -> dict[str, Any]:
        dates = sorted(date_to_details.keys())
        month_start_dates = []
        for d_str in dates:
            details = date_to_details[d_str]
            tithi = details.get("Tithi", {})
            idx = int(tithi.get("index", 0))
            paksha = str(tithi.get("paksha", ""))
            if idx == 1 and paksha == "Shukla":
                month = str(details.get("Hindu_Calendar", {}).get("Month_Amanta", ""))
                if month:
                    month_start_dates.append({"date": d_str, "month": month})

        tags_by_date = {}
        month_order = [
            "Chaitra",
            "Vaishakha",
            "Jyeshtha",
            "Ashadha",
            "Shravana",
            "Bhadrapada",
            "Ashvina",
            "Kartika",
            "Margashirsha",
            "Pausha",
            "Magha",
            "Phalguna",
        ]
        month_index = {m: i for i, m in enumerate(month_order)}
        counter = len(month_start_dates)

        for i in range(1, counter):
            prev = month_start_dates[i - 1]
            cur = month_start_dates[i]
            prev_idx = month_index.get(prev["month"])
            cur_idx = month_index.get(cur["month"])
            if prev_idx is None or cur_idx is None:
                continue

            if prev["month"] == cur["month"]:
                tags_by_date[cur["date"]] = {
                    "month_status": "Adhik Maas",
                    "month_name": cur["month"],
                }
                continue

            expected = (prev_idx + 1) % 12
            if cur_idx != expected:
                missing = month_order[expected]
                tags_by_date[cur["date"]] = {
                    "month_status": "Kshaya Maas Transition",
                    "missing_month": missing,
                }

        return tags_by_date
