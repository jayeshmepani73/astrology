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
        "tithi_boundary",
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
    GOVARDHAN_LATER_PRATIPADA_FULL_RITES_MUHURTAS = 10.0
    GOVARDHAN_PREVIOUS_VIDDHA_FALLBACK_BELOW_MUHURTAS = 9.0
    GOVARDHAN_GROSS_DWITIYA_ENTRY_MUHURTAS = 6.0
    # Mirrors panchang-core FestivalRuleChandraDarshana.php (production).
    CHANDRA_DARSHANA_MAX_POST_AMAVASYA_EVENINGS = 6
    CHANDRA_DARSHANA_SS10_1_ECLIPTIC_MIN_DEG = 12.0
    CHANDRA_DARSHANA_DHARMA_SINDHU_APARAHNA_MIN_MUHURTAS = 3.0
    CHANDRA_DARSHANA_DHARMA_SINDHU_PRADOSHA_MIN_MUHURTAS = 6.0
    CHANDRA_DARSHANA_YALLOP_MIN_CATEGORY = "B"
    CHANDRA_DARSHANA_APPLY_DANJON_GUARD = True
    NAG_PANCHAMI_SHASHTHI_VEDHA_GHADI = 6.0
    DURGASHTAMI_PARAVIDDHA_MUHURTAS = 3.0
    AKSHAYA_TRITIYA_PURVAHNA_MUHURTAS = 3.0
    ANANT_CHATURDASHI_PARAVIDDHA_MUHURTAS = 2.0
    NAVRATRI_PRATIPADA_MIN_MUHURTAS = 1.0
    DURVA_ASHTAMI_PURVAVIDDHA_MUHURTAS = 3.0
    PURNIMA_VRAT_CHATURDASHI_THRESHOLD_GHADIS = 18.0

    def __init__(self, transit_engine: Any | None = None):
        self.transit_engine = transit_engine

    def resolve_major_festival(
        self,
        festival_name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]]
        | None = None,
    ) -> dict[str, Any] | None:
        self.assert_valid_festival_rule(festival_name, rule)
        if not self.is_executable_resolver_profile(rule):
            return None

        # Named Ashwina Amavasya under purnimanta is the prior (Mahalaya) Amavasya and must
        # use sunrise attribution (e.g. 2026-10-10). Deepavali/Chopda/Lakshmi always keep
        # amanta Ashwina aparahna civil-day logic under both calendars (e.g. 2026-11-08).
        try:
            from config import PANCHANGA_CALENDAR_TYPE

            cal_early = str(
                (today.get("Hindu_Calendar") or {}).get(
                    "Calendar_Type", PANCHANGA_CALENDAR_TYPE
                )
            ).lower()
        except Exception:
            cal_early = str(
                (today.get("Hindu_Calendar") or {}).get("Calendar_Type", "amanta")
            ).lower()
        if (
            cal_early == "purnimanta"
            and bool(rule.get("darsha_amavasya_aparahna_table", False))
            and not self.is_deepavali_civil_day_locked(festival_name, rule)
            and self.normalize_month_name(
                str(rule.get("month_purnimanta", rule.get("month_amanta", "")))
            )
            == "ashvina"
        ):
            rule = {
                **rule,
                "darsha_amavasya_aparahna_table": False,
                "karmakala_type": "sunrise",
                "require_sunrise_vyapini": True,
                "strict_karmakala": True,
            }

        ctx_today = today.get("Resolution_Context", {})
        ctx_tomorrow = tomorrow.get("Resolution_Context", {})
        if not ctx_today or not ctx_tomorrow:
            return None

        # Check if this is a nakshatra-only based festival (no tithi requirement)
        if rule.get("nakshatra_only"):
            return self.resolve_nakshatra_festival(
                festival_name, rule, date, today, tomorrow
            )

        # Satsangi Jeevan 4.60 Phuldolotsava: sunrise Uttara Phalguni across Purnima/Pratipada.
        if self.is_phuldolotsava_rule(rule):
            return self.resolve_phuldolotsava_festival(
                festival_name, rule, date, today, tomorrow
            )

        if bool(rule.get("chandra_darshana_visibility", False)):
            return self.resolve_chandra_darshana_festival(
                festival_name,
                rule,
                date,
                today,
                tomorrow,
                fetch_historical_snapshot,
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

        prefer_higher_tithi = bool(rule.get("prefer_higher_tithi_option", False))
        if prefer_higher_tithi:
            target_intervals = sorted(
                target_intervals, key=lambda item: int(item["tithi"]), reverse=True
            )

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
                date, rule, candidates, today, target_interval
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

                def compare_candidates_func(
                    left, right, vriddhi=vriddhi, kshaya=kshaya
                ):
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
                        return self.compare_kshaya_preference(
                            left, right, kshaya_preference
                        )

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

            if prefer_higher_tithi:
                best_resolution = resolution
                break

            if (
                best_resolution is None
                or self.compare_resolved_festival_outcome(
                    resolution, best_resolution, prefer_higher_tithi
                )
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
                "ekadashi_selection": winner.get("ekadashi_selection"),
                "sankashti_selection": winner.get("sankashti_selection"),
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
        observe_entry_civil_date = bool(
            rule.get("observe_nakshatra_entry_civil_date", False)
        )
        observe_start_civil_day = bool(
            rule.get("observe_nakshatra_start_civil_day", False)
        )
        observe_kshaya_entry_day = bool(
            rule.get("observe_kshaya_nakshatra_entry_day", False)
        )
        today_start_match = (
            observe_start_civil_day
            and self.nakshatra_start_in_festival_day_jd(today, required_nakshatra)
            is not None
        )
        tomorrow_start_match = (
            observe_start_civil_day
            and self.nakshatra_start_in_festival_day_jd(tomorrow, required_nakshatra)
            is not None
        )
        today_entry_match = (
            observe_entry_civil_date
            and self.nakshatra_start_in_festival_day_jd(today, required_nakshatra)
            is not None
        )
        tomorrow_entry_match = (
            observe_entry_civil_date
            and self.nakshatra_start_in_festival_day_jd(tomorrow, required_nakshatra)
            is not None
        )
        today_kshaya_match = (
            observe_kshaya_entry_day
            and self.nakshatra_is_kshaya_in_festival_day(today, required_nakshatra)
        )
        tomorrow_kshaya_match = (
            observe_kshaya_entry_day
            and self.nakshatra_is_kshaya_in_festival_day(tomorrow, required_nakshatra)
        )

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

        nakshatra_today_match = (
            nakshatra_today_match
            or today_start_match
            or today_entry_match
            or today_kshaya_match
        )
        nakshatra_tomorrow_match = (
            nakshatra_tomorrow_match
            or tomorrow_start_match
            or tomorrow_entry_match
            or tomorrow_kshaya_match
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

            def _sun_sign_index(snapshot: dict) -> int | None:
                raw = snapshot.get("Sun_Sign_Index")
                if raw is not None:
                    try:
                        return int(raw)
                    except (TypeError, ValueError):
                        pass
                lon = snapshot.get("sun_sunrise_lon")
                if isinstance(lon, (int, float)):
                    normalized = float(lon) % 360.0
                    if normalized < 0.0:
                        normalized += 360.0
                    return int(normalized // 30.0)
                return None

            sun_sign_today = _sun_sign_index(today)
            sun_sign_tomorrow = _sun_sign_index(tomorrow)
            sun_today_match = (
                sun_sign_today is not None and sun_sign_today in allowed_sun_signs
            )
            sun_tomorrow_match = (
                sun_sign_tomorrow is not None
                and sun_sign_tomorrow in allowed_sun_signs
            )

            if nakshatra_today_match and not sun_today_match:
                nakshatra_today_match = False
            if nakshatra_tomorrow_match and not sun_tomorrow_match:
                nakshatra_tomorrow_match = False

            if not nakshatra_today_match and not nakshatra_tomorrow_match:
                return None

        if observe_start_civil_day:
            if nakshatra_today_match and today_start_match:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    date,
                    karmakala_type,
                    required_nakshatra,
                    "nakshatra_start_civil_day",
                )
            if nakshatra_tomorrow_match and tomorrow_start_match:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    date + datetime.timedelta(days=1),
                    karmakala_type,
                    required_nakshatra,
                    "nakshatra_start_civil_day",
                )
            return None

        if observe_entry_civil_date:
            today_entry_date = self.nakshatra_entry_civil_date(
                today, required_nakshatra, date, rule
            )
            if nakshatra_today_match and today_entry_date is not None:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    today_entry_date,
                    karmakala_type,
                    required_nakshatra,
                    "nakshatra_entry_civil_date",
                )
            tomorrow_entry_date = self.nakshatra_entry_civil_date(
                tomorrow,
                required_nakshatra,
                date + datetime.timedelta(days=1),
                rule,
            )
            if nakshatra_tomorrow_match and tomorrow_entry_date is not None:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    tomorrow_entry_date,
                    karmakala_type,
                    required_nakshatra,
                    "nakshatra_entry_civil_date",
                )
            return None

        if observe_kshaya_entry_day:
            if today_kshaya_match:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    date,
                    karmakala_type,
                    required_nakshatra,
                    "kshaya_nakshatra_entry_day",
                )
            if tomorrow_kshaya_match:
                return self.build_nakshatra_result(
                    festival_name,
                    rule,
                    date + datetime.timedelta(days=1),
                    karmakala_type,
                    required_nakshatra,
                    "kshaya_nakshatra_entry_day",
                )

        required_pakshas = self.required_pakshas_for_nakshatra_rule(rule)
        if required_pakshas:
            paksha_today = str(today.get("Tithi", {}).get("paksha", ""))
            paksha_tomorrow = str(tomorrow.get("Tithi", {}).get("paksha", ""))
            if nakshatra_today_match and paksha_today not in required_pakshas:
                nakshatra_today_match = False
            if nakshatra_tomorrow_match and paksha_tomorrow not in required_pakshas:
                nakshatra_tomorrow_match = False
            if not nakshatra_today_match and not nakshatra_tomorrow_match:
                return None

        requires_purnima = bool(rule.get("requires_purnima", False))
        purnima_required_months = [
            self.normalize_month_name(str(m))
            for m in (rule.get("purnima_required_months_amanta") or [])
            if str(m).strip()
        ]
        amanta_month = self.normalize_month_name(
            str(
                (today.get("Hindu_Calendar") or {}).get("Month_Amanta_En")
                or (today.get("Hindu_Calendar") or {}).get("Month_Amanta")
                or ""
            )
        )
        if (
            purnima_required_months
            and amanta_month
            and amanta_month in purnima_required_months
        ):
            requires_purnima = True

        if requires_purnima:
            tithi_today = today.get("Tithi", {})
            tithi_tomorrow = tomorrow.get("Tithi", {})
            paksha_today = str(tithi_today.get("paksha", ""))
            tithi_index_today = int(tithi_today.get("index", 0))
            paksha_tomorrow = str(tithi_tomorrow.get("paksha", ""))
            tithi_index_tomorrow = int(tithi_tomorrow.get("index", 0))
            allow_purnima_eve = bool(
                rule.get("allow_shukla_chaturdashi_purnima_eve", False)
            )

            is_purnima_today = (paksha_today == "Shukla" and tithi_index_today == 15) or (
                allow_purnima_eve
                and paksha_today == "Shukla"
                and tithi_index_today == 14
            )
            is_purnima_tomorrow = (
                paksha_tomorrow == "Shukla" and tithi_index_tomorrow == 15
            ) or (
                allow_purnima_eve
                and paksha_tomorrow == "Shukla"
                and tithi_index_tomorrow == 14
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

        # Vriddhi (two sunrises): prefer last day when rule asks for it (Arudra Darshan).
        vriddhi_preference = str(rule.get("vriddhi_preference") or "")
        if (
            nakshatra_today_match
            and nakshatra_tomorrow_match
            and vriddhi_preference == "last"
        ):
            nakshatra_today_match = False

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

    def nakshatra_entry_civil_date(
        self,
        details: dict[str, Any],
        required_nakshatra: str,
        festival_day: datetime.date,
        rule: dict[str, Any],
    ) -> datetime.date | None:
        ctx = details.get("Resolution_Context", {}) or {}
        if "sunrise_jd" not in ctx or "sunset_jd" not in ctx:
            return None
        start = self.nakshatra_start_in_festival_day_jd(details, required_nakshatra)
        if start is None:
            return None
        sunrise = float(ctx["sunrise_jd"])
        sunset = float(ctx["sunset_jd"])
        min_before_sunset_muhurtas = max(
            0.0, float(rule.get("nakshatra_entry_min_before_sunset_muhurtas", 0.0))
        )
        day_muhurta_jd = (sunset - sunrise) / 15.0
        same_day_cutoff = sunset - (day_muhurta_jd * min_before_sunset_muhurtas)
        return (
            festival_day
            if start < same_day_cutoff - 1e-9
            else festival_day + datetime.timedelta(days=1)
        )

    def nakshatra_is_kshaya_in_festival_day(
        self, details: dict[str, Any], required_nakshatra: str
    ) -> bool:
        ctx = details.get("Resolution_Context", {}) or {}
        if "sunrise_jd" not in ctx or "next_sunrise_jd" not in ctx:
            return False
        sunrise = float(ctx["sunrise_jd"])
        next_sunrise = float(ctx["next_sunrise_jd"])
        required_number = self.resolve_nakshatra_number(required_nakshatra)
        for interval in details.get("Nakshatra_Windows", []) or []:
            if not isinstance(interval, dict):
                continue
            name = str(interval.get("name") or interval.get("nakshatra") or "")
            interval_number = self.resolve_nakshatra_number(name)
            if not self.nakshatra_label_matches(
                name, interval_number, required_nakshatra, required_number
            ):
                continue
            start = self.extract_jd(
                interval.get("start_jd")
                if "start_jd" in interval
                else (interval.get("start") or {}).get("jd")
            )
            end = self.extract_jd(
                interval.get("end_jd")
                if "end_jd" in interval
                else (interval.get("end") or {}).get("jd")
            )
            if (
                start is not None
                and end is not None
                and start >= sunrise - 1e-9
                and end < next_sunrise - 1e-9
            ):
                return True
        return False

    def nakshatra_start_in_festival_day_jd(
        self, details: dict[str, Any], required_nakshatra: str
    ) -> float | None:
        ctx = details.get("Resolution_Context", {}) or {}
        if "sunrise_jd" not in ctx or "next_sunrise_jd" not in ctx:
            return None
        sunrise = float(ctx["sunrise_jd"])
        next_sunrise = float(ctx["next_sunrise_jd"])
        required_number = self.resolve_nakshatra_number(required_nakshatra)
        for interval in details.get("Nakshatra_Windows", []) or []:
            if not isinstance(interval, dict):
                continue
            name = str(interval.get("name") or interval.get("nakshatra") or "")
            interval_number = self.resolve_nakshatra_number(name)
            if not self.nakshatra_label_matches(
                name, interval_number, required_nakshatra, required_number
            ):
                continue
            start = self.extract_jd(
                interval.get("start_jd")
                if "start_jd" in interval
                else (interval.get("start") or {}).get("jd")
            )
            if (
                start is not None
                and start >= sunrise - 1e-9
                and start < next_sunrise - 1e-9
            ):
                return start
        return None

    def nakshatra_label_matches(
        self,
        name: str,
        actual_number: int | None,
        required_nakshatra: str,
        required_number: int | None,
    ) -> bool:
        if not name:
            return False
        if required_number is not None and actual_number is not None:
            return required_number == actual_number
        return name.lower() == required_nakshatra.lower()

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
            target_start = float(ctx_today.get("tithi_end_jd", 0.0))
            target_end = self.first_boundary_after(
                target_start,
                [
                    ctx_tomorrow.get("prev_tithi_end_jd"),
                    ctx_tomorrow.get("tithi_start_jd"),
                    ctx_tomorrow.get("tithi_end_jd"),
                ],
            )
            if target_end is None:
                return None
            return {
                "start_jd": target_start,
                "end_jd": target_end,
            }
        return None

    def first_boundary_after(
        self, start_jd: float, boundaries: list[Any]
    ) -> float | None:
        valid: list[float] = []
        for boundary in boundaries:
            if not isinstance(boundary, (int, float)) and not (
                isinstance(boundary, str) and boundary.replace(".", "", 1).isdigit()
            ):
                try:
                    if boundary is None:
                        continue
                    boundary_jd = float(boundary)
                except (TypeError, ValueError):
                    continue
            else:
                try:
                    boundary_jd = float(boundary)
                except (TypeError, ValueError):
                    continue
            if boundary_jd > start_jd:
                valid.append(boundary_jd)
        if not valid:
            return None
        return min(valid)

    def required_pakshas_for_nakshatra_rule(self, rule: dict[str, Any]) -> list[str]:
        pakshas: list[str] = []
        for key in ("paksha", "paksha_amanta", "paksha_purnimanta"):
            if key not in rule:
                continue
            raw = rule.get(key)
            values = raw if isinstance(raw, list) else [raw]
            for value in values:
                value_s = str(value or "")
                if value_s and value_s != "Both":
                    pakshas.append(value_s)
        for value in rule.get("allowed_pakshas") or []:
            value_s = str(value or "")
            if value_s and value_s != "Both":
                pakshas.append(value_s)
        # preserve order, unique
        seen: set[str] = set()
        out: list[str] = []
        for p in pakshas:
            if p not in seen:
                seen.add(p)
                out.append(p)
        return out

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

        if "vriddhi_preference" in rule and rule["vriddhi_preference"] not in [
            "first",
            "last",
        ]:
            raise ValueError(f"Invalid vriddhi_preference for {name}")

        allowed_kshaya = [
            "first",
            "last",
            "merged_host_day",
            "merged_day",
            "host_day",
            "merged",
        ]
        if (
            "kshaya_preference" in rule
            and rule["kshaya_preference"] not in allowed_kshaya
        ):
            raise ValueError(f"Invalid kshaya_preference for {name}")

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
        self,
        left: dict[str, Any],
        right: dict[str, Any],
        prefer_higher_tithi: bool = False,
    ) -> int:
        if left["score"] != right["score"]:
            return -1 if left["score"] > right["score"] else 1
        if left["required_tithi"] != right["required_tithi"]:
            if prefer_higher_tithi:
                return -1 if left["required_tithi"] > right["required_tithi"] else 1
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
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]]
        | None = None,
    ) -> dict[str, Any] | None:
        del tomorrow
        if self.transit_engine is None or fetch_historical_snapshot is None:
            return None

        season = self.chandra_darshana_season_for_date(
            date, today, fetch_historical_snapshot
        )
        if season is None:
            return None

        selected = self.select_operational_chandra_darshana_candidate(
            season, date, fetch_historical_snapshot
        )
        if selected is None or str(selected["date"]) != date.isoformat():
            return None

        return self.build_chandra_darshana_result(festival_name, rule, selected)

    def chandra_darshana_season_for_date(
        self,
        date: datetime.date,
        today: dict[str, Any],
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]],
    ) -> dict[str, Any] | None:
        today_ctx = today.get("Resolution_Context", {}) or {}
        today_sunset = float(today_ctx.get("sunset_jd", 0.0))
        if today_sunset <= 0.0:
            return None

        seasons: dict[str, dict[str, Any]] = {}
        for i in range(self.CHANDRA_DARSHANA_MAX_POST_AMAVASYA_EVENINGS, -1, -1):
            d = date - datetime.timedelta(days=i)
            details = today if d == date else fetch_historical_snapshot(d)
            day = self.chandra_darshana_day_bundle(d, details)
            if day is None:
                continue

            abs_tithi = int(day["tithi_index_abs"])
            if abs_tithi == 30:
                end_jd = float(day["tithi_end_jd"])
                if end_jd > 0.0 and end_jd <= today_sunset + 1e-9:
                    seasons[f"{end_jd:.5f}"] = {
                        "amavasya_end_jd": end_jd,
                        "anchor_date": d.isoformat(),
                    }

            if abs_tithi == 1:
                start_jd = float(day["tithi_start_jd"])
                sunrise_jd = float(day["sunrise_jd"])
                if start_jd > 0.0 and start_jd <= today_sunset + 1e-9:
                    anchor = (
                        d - datetime.timedelta(days=1)
                        if sunrise_jd > 0.0 and start_jd < sunrise_jd
                        else d
                    )
                    seasons[f"{start_jd:.5f}"] = {
                        "amavasya_end_jd": start_jd,
                        "anchor_date": anchor.isoformat(),
                    }

        if not seasons:
            return None
        return [seasons[key] for key in sorted(seasons.keys())][-1]

    def select_operational_chandra_darshana_candidate(
        self,
        season: dict[str, Any],
        current_date: datetime.date,
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]],
    ) -> dict[str, Any] | None:
        anchor = datetime.date.fromisoformat(str(season["anchor_date"]))
        for i in range(self.CHANDRA_DARSHANA_MAX_POST_AMAVASYA_EVENINGS):
            date = anchor + datetime.timedelta(days=i)
            if date > current_date:
                return None

            details = fetch_historical_snapshot(date)
            day = self.chandra_darshana_day_bundle(date, details)
            if day is None:
                continue

            prev_date = date - datetime.timedelta(days=1)
            next_date = date + datetime.timedelta(days=1)
            next_next_date = date + datetime.timedelta(days=2)
            prev_day = self.chandra_darshana_day_bundle(
                prev_date, fetch_historical_snapshot(prev_date)
            )
            next_day = self.chandra_darshana_day_bundle(
                next_date, fetch_historical_snapshot(next_date)
            )
            next_next_day = self.chandra_darshana_day_bundle(
                next_next_date, fetch_historical_snapshot(next_next_date)
            )
            if prev_day is None or next_day is None or next_next_day is None:
                continue

            candidate = self.evaluate_chandra_darshana_evening(
                date,
                day,
                prev_day,
                next_day,
                next_next_day,
                float(season["amavasya_end_jd"]),
                details,
            )
            if bool(candidate.get("operational_candidate", False)):
                return candidate
        return None

    def chandra_darshana_day_bundle(
        self, date: datetime.date, details: dict[str, Any]
    ) -> dict[str, Any] | None:
        ctx = details.get("Resolution_Context", {}) or {}
        if not ctx:
            return None
        observer = details.get("Observer", {}) or {}
        return {
            "date": date.isoformat(),
            "details": details,
            "tithi_index_abs": int(ctx.get("tithi_index_abs", 0)),
            "tithi_start_jd": float(ctx.get("tithi_start_jd", 0.0)),
            "tithi_end_jd": float(ctx.get("tithi_end_jd", 0.0)),
            "sunrise_jd": float(ctx.get("sunrise_jd", 0.0)),
            "sunset_jd": float(ctx.get("sunset_jd", 0.0)),
            "next_sunrise_jd": float(ctx.get("next_sunrise_jd", 0.0)),
            "moonrise_jd": self.extract_jd(
                details.get("Moonrise_JD", details.get("Moonrise"))
            ),
            "moonset_jd": self.extract_jd(
                details.get("Moonset_JD", details.get("Moonset"))
            ),
            "snapshot_elong_deg": self.normalize_degrees(
                float(ctx.get("moon_sun_elongation_at_sunset_degrees", 0.0))
            ),
            "illumination_percent": float(
                ctx.get("moon_illumination_at_sunset_percent", 0.0)
            ),
            "observer_latitude": float(
                ctx.get("observer_latitude", observer.get("latitude", 0.0))
            ),
            "observer_longitude": float(
                ctx.get("observer_longitude", observer.get("longitude", 0.0))
            ),
            "observer_elevation_m": float(
                ctx.get(
                    "observer_elevation_m",
                    observer.get("elevation_m", observer.get("elevation", 0.0)),
                )
            ),
        }

    def evaluate_chandra_darshana_evening(
        self,
        date: datetime.date,
        day: dict[str, Any],
        prev_day: dict[str, Any],
        next_day: dict[str, Any],
        next_next_day: dict[str, Any],
        amavasya_end_jd: float,
        details: dict[str, Any],
    ) -> dict[str, Any]:
        sunrise = float(day["sunrise_jd"])
        sunset = float(day["sunset_jd"])
        next_sunrise = float(day["next_sunrise_jd"])
        moonset = day["moonset_jd"]

        if sunrise <= 0.0 or sunset <= sunrise or next_sunrise <= sunset:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_MALFORMED_CANDIDATE",
                "Required sunrise/sunset context is malformed.",
                None,
            )

        if sunset <= amavasya_end_jd:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_BEFORE_CONJUNCTION",
                "Sunset occurred before Amavasya end.",
                None,
            )

        if moonset is None or not math.isfinite(float(moonset)):
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_MOONSET_UNAVAILABLE",
                "Moonset JD unavailable.",
                None,
            )

        moonset_f = float(moonset)
        lag_days = moonset_f - sunset
        if lag_days <= 0.0:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_NO_POSITIVE_LAG",
                "Moon sets before or simultaneously with sunset.",
                None,
            )

        yallop = self.chandra_darshana_yallop_metrics(
            details,
            sunset,
            moonset_f,
            float(day["observer_latitude"]),
            float(day["observer_longitude"]),
            float(day["observer_elevation_m"]),
        )
        if not bool(yallop.get("ok", False)):
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_MODERN_YALLOP_COMPUTE_FAILED",
                str(yallop.get("status", "Yallop calculation failed")),
                yallop,
            )

        raw_q = yallop.get("q")
        if raw_q is None or not math.isfinite(float(raw_q)):
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_MODERN_YALLOP_NO_Q",
                "Modern Yallop calculation did not return a finite q value.",
                yallop,
            )

        q = float(raw_q)
        below_danjon = bool(yallop.get("danjon_guard_condition_met", False))
        reject_danjon = (
            self.CHANDRA_DARSHANA_APPLY_DANJON_GUARD and below_danjon
        )
        passes_modern_yallop = self.chandra_darshana_yallop_passes(
            q, self.CHANDRA_DARSHANA_YALLOP_MIN_CATEGORY, reject_danjon
        ) and (yallop.get("is_waxing") is True)

        sunset_waxing = self.chandra_darshana_directed_waxing_at_sunset(sunset)
        if not bool(sunset_waxing.get("ok", False)):
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_SS10_1_ECLIPTIC_COMPUTE_FAILED",
                "Unable to compute directed Moon-minus-Sun ecliptic separation at local sunset.",
                yallop,
            )

        waxing_sep_deg = float(sunset_waxing["directed_sep_deg"])
        ss10_passed = bool(sunset_waxing.get("is_waxing")) and (
            waxing_sep_deg >= self.CHANDRA_DARSHANA_SS10_1_ECLIPTIC_MIN_DEG
        )

        classical_gates = self.evaluate_chandra_darshana_classical_hybrid_gates(
            date, day, prev_day, next_day, next_next_day
        )
        ds3_aparahna_passed = bool(
            classical_gates["dharma_sindhu"]["ds_3_muhurta_aparahna_passed"]
        )
        ds6_pradosha_passed = bool(
            classical_gates["dharma_sindhu"]["ds_6_muhurta_pradosha_passed"]
        )
        is_ksaya_pratipada = bool(classical_gates["nirnayamrita"]["is_ksaya_pratipada"])
        tithi_at_sunrise = int(day["tithi_index_abs"])

        metrics = {
            "date": str(day["date"]),
            "tithi_index_abs": tithi_at_sunrise,
            "modern_yallop": yallop,
            "ss10_1": {
                "waxing_ecliptic_separation_deg": round(waxing_sep_deg, 4),
                "threshold_deg": self.CHANDRA_DARSHANA_SS10_1_ECLIPTIC_MIN_DEG,
                "passed": ss10_passed,
                "is_waxing_at_sunset": bool(sunset_waxing.get("is_waxing")),
                "sun_ecliptic_longitude_deg": float(
                    sunset_waxing.get("sun_lon_deg", 0.0)
                ),
                "moon_ecliptic_longitude_deg": float(
                    sunset_waxing.get("moon_lon_deg", 0.0)
                ),
                "calculation_time_jd": sunset,
                "calculation_basis": (
                    "directed_moon_minus_sun_ecliptic_longitude_at_local_sunset"
                ),
            },
            "dharma_sindhu": classical_gates["dharma_sindhu"],
            "nirnayamrita": classical_gates["nirnayamrita"],
            **yallop,
        }

        if not passes_modern_yallop:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_DANJON_GUARD"
                if reject_danjon
                else "REJECTED_MODERN_YALLOP_Q_BELOW_THRESHOLD",
                f"Modern Yallop q={q:.4f} (cat {yallop.get('q_category', '?')}) failed threshold or Danjon guard.",
                metrics,
            )

        if not ss10_passed:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_SS10_1_BELOW_12_DEG",
                f"SS 10.1 failed: Waxing ecliptic separation {waxing_sep_deg:.2f} deg < 12.0 deg floor.",
                metrics,
            )

        if is_ksaya_pratipada:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "DEFERRED_NIRNAYAMRITA_KSAYA_PRATIPADA",
                "Nirnayamrita mandate: Kshaya Pratipada detected on Day 1; observation deferred to Day 2.",
                metrics,
            )

        if tithi_at_sunrise not in (1, 2):
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "REJECTED_OUTSIDE_PRATIPADA_DVITIYA_FIELD",
                (
                    f"Candidate sunrise tithi {tithi_at_sunrise} is outside the "
                    "permitted Shukla Pratipada/Dvitiya observance field."
                ),
                metrics,
            )

        pratipada_early_exception_passed = ds3_aparahna_passed or ds6_pradosha_passed
        if tithi_at_sunrise == 1 and not pratipada_early_exception_passed:
            return self.chandra_darshana_rejected_candidate(
                date,
                day,
                "DEFERRED_PRATIPADA_EARLY_EXCEPTION_NOT_MET",
                "Pratipada early Chandra Darshana exception not met; continue to the Dvitiya civil-day default path.",
                metrics,
            )

        if tithi_at_sunrise == 1:
            status_code = "SUCCESS_PRATIPADA_EARLY_EXCEPTION"
        else:
            status_code = (
                "SUCCESS_DVITIYA_DEFAULT_WITH_DHARMA_SINDHU_CORROBORATION"
                if pratipada_early_exception_passed
                else "SUCCESS_DVITIYA_DEFAULT_MODERN_SS10_ONLY"
            )

        return self.chandra_darshana_accepted_candidate(
            date,
            day,
            status_code,
            (
                f"Hybrid Engine Success: Modern Yallop q={q:.4f} "
                f"(cat {yallop.get('q_category', '?')}) + SS 10.1 "
                f"({waxing_sep_deg:.2f} deg >= 12 deg). Tithi at sunrise={tithi_at_sunrise}. "
                f"Pratipada early-exception/Dvitiya corroboration: "
                f"Aparahna={'YES' if ds3_aparahna_passed else 'NO'}, "
                f"Pradosha={'YES' if ds6_pradosha_passed else 'NO'}."
            ),
            metrics,
        )

    def chandra_darshana_yallop_metrics(
        self,
        details: dict[str, Any],
        sunset_jd: float,
        moonset_jd: float,
        lat: float,
        lon: float,
        elevation_m: float,
    ) -> dict[str, Any]:
        ctx = details.get("Resolution_Context", {}) or {}
        cached = ctx.get("chandra_yallop")
        if isinstance(cached, dict):
            return cached

        from astronomy.chandra_yallop import (
            chandra_yallop_evaluate_evening,
        )

        return chandra_yallop_evaluate_evening(
            sunset_jd, moonset_jd, lat, lon, elevation_m
        )

    def chandra_darshana_yallop_passes(
        self, q: float, min_category: str, danjon_rejected: bool
    ) -> bool:
        from astronomy.chandra_yallop import chandra_yallop_passes

        return chandra_yallop_passes(q, min_category, danjon_rejected)

    def chandra_darshana_directed_waxing_at_sunset(
        self, sunset_jd: float
    ) -> dict[str, Any]:
        from astronomy.chandra_yallop import chandra_yallop_directed_waxing

        return chandra_yallop_directed_waxing(sunset_jd)

    def chandra_darshana_dvitiya_interval(
        self,
        day: dict[str, Any],
        next_day: dict[str, Any],
        next_next_day: dict[str, Any],
    ) -> dict[str, float]:
        abs_tithi = int(day["tithi_index_abs"])

        if abs_tithi == 2:
            return {
                "start_jd": float(day["tithi_start_jd"]),
                "end_jd": float(day["tithi_end_jd"]),
            }

        if abs_tithi == 1:
            dvitiya_start_jd = float(day["tithi_end_jd"])
            next_abs = int(next_day["tithi_index_abs"])
            if next_abs == 2:
                return {
                    "start_jd": dvitiya_start_jd,
                    "end_jd": float(next_day["tithi_end_jd"]),
                }
            if next_abs == 1 and int(next_next_day["tithi_index_abs"]) == 2:
                return {
                    "start_jd": float(next_day["tithi_end_jd"]),
                    "end_jd": float(next_next_day["tithi_end_jd"]),
                }
            return {"start_jd": 0.0, "end_jd": 0.0}

        if abs_tithi == 30:
            next_abs = int(next_day["tithi_index_abs"])
            if next_abs == 2:
                return {
                    "start_jd": float(next_day["tithi_start_jd"]),
                    "end_jd": float(next_day["tithi_end_jd"]),
                }
            if next_abs == 1 and int(next_next_day["tithi_index_abs"]) == 2:
                return {
                    "start_jd": float(next_day["tithi_end_jd"]),
                    "end_jd": float(next_next_day["tithi_end_jd"]),
                }

        return {"start_jd": 0.0, "end_jd": 0.0}

    def evaluate_chandra_darshana_classical_hybrid_gates(
        self,
        date: datetime.date,
        day: dict[str, Any],
        prev_day: dict[str, Any],
        next_day: dict[str, Any],
        next_next_day: dict[str, Any],
    ) -> dict[str, dict[str, Any]]:
        del date, prev_day

        sunrise = float(day["sunrise_jd"])
        sunset = float(day["sunset_jd"])
        next_sunrise = float(day["next_sunrise_jd"])

        daylight_duration = sunset - sunrise
        day_muhurta = daylight_duration / 15.0 if daylight_duration > 0.0 else 0.0
        night_duration = next_sunrise - sunset
        night_muhurta = night_duration / 15.0 if night_duration > 0.0 else 0.0

        aparahna_start = sunrise + (9.0 * day_muhurta)
        aparahna_end = sunrise + (12.0 * day_muhurta)

        dvitiya = self.chandra_darshana_dvitiya_interval(
            day, next_day, next_next_day
        )
        dvitiya_start_jd = dvitiya["start_jd"]
        dvitiya_end_jd = dvitiya["end_jd"]

        aparahna_overlap_jd = 0.0
        if dvitiya_start_jd > 0.0 and dvitiya_end_jd > dvitiya_start_jd:
            aparahna_overlap_jd = max(
                0.0,
                min(aparahna_end, dvitiya_end_jd)
                - max(aparahna_start, dvitiya_start_jd),
            )

        aparahna_muhurtas = (
            aparahna_overlap_jd / day_muhurta if day_muhurta > 0.0 else 0.0
        )
        ds3_muhurta_aparahna_passed = (
            aparahna_muhurtas
            >= self.CHANDRA_DARSHANA_DHARMA_SINDHU_APARAHNA_MIN_MUHURTAS - 1e-6
        )

        pradosha_start = sunset
        pradosha_end = sunset + (6.0 * night_muhurta)
        pradosha_overlap_jd = 0.0
        if dvitiya_start_jd > 0.0 and dvitiya_end_jd > dvitiya_start_jd:
            pradosha_overlap_jd = max(
                0.0,
                min(pradosha_end, dvitiya_end_jd)
                - max(pradosha_start, dvitiya_start_jd),
            )

        pradosha_muhurtas = (
            pradosha_overlap_jd / night_muhurta if night_muhurta > 0.0 else 0.0
        )
        ds6_muhurta_pradosha_passed = (
            pradosha_muhurtas
            >= self.CHANDRA_DARSHANA_DHARMA_SINDHU_PRADOSHA_MIN_MUHURTAS - 1e-6
        )

        # Operational detector (PHP production): Day-1 sunrise Amavasya,
        # Day-2 sunrise Dvitiya, Amavasya ends between those sunrises.
        abs_tithi = int(day["tithi_index_abs"])
        next_abs_tithi = int(next_day["tithi_index_abs"])
        is_ksaya_pratipada = (
            abs_tithi == 30
            and next_abs_tithi == 2
            and float(day["tithi_end_jd"]) > sunrise
            and float(day["tithi_end_jd"]) < next_sunrise
        )

        return {
            "dharma_sindhu": {
                "dvitiya_start_jd": dvitiya_start_jd,
                "dvitiya_end_jd": dvitiya_end_jd,
                "dvitiya_interval_available": (
                    dvitiya_start_jd > 0.0 and dvitiya_end_jd > dvitiya_start_jd
                ),
                "aparahna_start_jd": aparahna_start,
                "aparahna_end_jd": aparahna_end,
                "aparahna_dvitiya_muhurtas": round(aparahna_muhurtas, 4),
                "ds_3_muhurta_aparahna_passed": ds3_muhurta_aparahna_passed,
                "pradosha_start_jd": pradosha_start,
                "pradosha_end_jd": pradosha_end,
                "pradosha_dvitiya_muhurtas": round(pradosha_muhurtas, 4),
                "ds_6_muhurta_pradosha_passed": ds6_muhurta_pradosha_passed,
            },
            "nirnayamrita": {
                "is_ksaya_pratipada": is_ksaya_pratipada,
                "day1_sunrise_tithi_abs": abs_tithi,
                "day2_sunrise_tithi_abs": next_abs_tithi,
                "day2_deferral_enforced": is_ksaya_pratipada,
            },
        }

    def chandra_darshana_rejected_candidate(
        self,
        date: datetime.date,
        day: dict[str, Any],
        status_code: str,
        reason: str,
        metrics: dict[str, Any] | None,
    ) -> dict[str, Any]:
        return self.chandra_darshana_candidate(
            date, day, False, status_code, reason, metrics
        )

    def chandra_darshana_accepted_candidate(
        self,
        date: datetime.date,
        day: dict[str, Any],
        status_code: str,
        reason: str,
        metrics: dict[str, Any],
    ) -> dict[str, Any]:
        return self.chandra_darshana_candidate(
            date, day, True, status_code, reason, metrics
        )

    def chandra_darshana_candidate(
        self,
        date: datetime.date,
        day: dict[str, Any],
        accepted: bool,
        status_code: str,
        reason: str,
        metrics: dict[str, Any] | None,
    ) -> dict[str, Any]:
        sunrise = float(day["sunrise_jd"])
        sunset = float(day["sunset_jd"])
        moonset = (
            float(day["moonset_jd"])
            if isinstance(day["moonset_jd"], (int, float))
            else sunset
        )
        metrics_array = metrics or {}
        dharma_sindhu = (
            metrics_array["dharma_sindhu"]
            if isinstance(metrics_array.get("dharma_sindhu"), dict)
            else {}
        )
        dvitiya_start_jd = float(dharma_sindhu.get("dvitiya_start_jd", 0.0))
        dvitiya_end_jd = float(dharma_sindhu.get("dvitiya_end_jd", 0.0))
        has_exact_dvitiya_interval = (
            dvitiya_start_jd > 0.0 and dvitiya_end_jd > dvitiya_start_jd
        )
        target_tithi = (
            2 if accepted and has_exact_dvitiya_interval else int(day["tithi_index_abs"])
        )
        target_interval = (
            {"start_jd": dvitiya_start_jd, "end_jd": dvitiya_end_jd}
            if accepted and has_exact_dvitiya_interval
            else {
                "start_jd": float(day["tithi_start_jd"]),
                "end_jd": float(day["tithi_end_jd"]),
            }
        )
        visibility_window = {
            "start_jd": sunset,
            "end_jd": max(sunset, moonset),
        }
        moon_visibility_seconds = max(
            0.0,
            (visibility_window["end_jd"] - visibility_window["start_jd"]) * 86400.0,
        )
        target_window_overlap_seconds = self.interval_overlap_seconds(
            target_interval, visibility_window
        )
        daylight_overlap_seconds = self.interval_overlap_seconds(
            target_interval, {"start_jd": sunrise, "end_jd": sunset}
        )
        reason_key = self.chandra_darshana_reason_for_status(status_code)

        return {
            "date": date.isoformat(),
            "day_offset": 0,
            "required_tithi": target_tithi,
            "target_interval": target_interval,
            "visibility_window": visibility_window,
            "target_at_sunrise": self.is_target_at_point(sunrise, target_interval),
            "target_at_karmakala": target_window_overlap_seconds > 0.0,
            "target_window_overlap_seconds": target_window_overlap_seconds,
            "target_daylight_overlap_seconds": daylight_overlap_seconds,
            "moon_visibility_seconds": moon_visibility_seconds,
            "classification": status_code,
            "operational_candidate": accepted,
            "reason": reason_key,
            "visibility_assessment": {
                "model": "chandra_darshana_hybrid_engine",
                "description": "chandra_darshana_hybrid_engine_description",
                "operational_candidate": accepted,
                "actual_observation": "UNKNOWN",
                "classification": status_code,
                "summary_classification": status_code,
                "status_code": status_code,
                "reason": reason_key,
                "reason_detail": reason,
                "selection_mode": "HYBRID_MODERN_PLUS_CLASSICAL" if accepted else None,
                "strict_source_only_result": "MONTHLY_DATE_TEXTUALLY_UNDETERMINED",
                "date_selection_basis": "hybrid_scripture_modern_first_crescent",
                "date_selection_is_explicit_monthly_scriptural_rule": False,
                "gates_included": {
                    "modern_layer": "chandra_darshana_gate_modern_yallop_tn69",
                    "danjon_guard": self.CHANDRA_DARSHANA_APPLY_DANJON_GUARD,
                    "ss10_1": "chandra_darshana_gate_ss10_1",
                    "dharma_sindhu_aparahna": "chandra_darshana_gate_dharma_sindhu_aparahna",
                    "dharma_sindhu_pradosha": "chandra_darshana_gate_dharma_sindhu_pradosha",
                    "nirnayamrita": "chandra_darshana_gate_nirnayamrita_kshaya",
                },
                "metrics": metrics_array,
                "modern_yallop": (
                    metrics_array["modern_yallop"]
                    if isinstance(metrics_array.get("modern_yallop"), dict)
                    else metrics_array
                ),
                "ss10_1": metrics_array.get("ss10_1"),
                "dharma_sindhu": metrics_array.get("dharma_sindhu"),
                "nirnayamrita": metrics_array.get("nirnayamrita"),
                "moonset_lag_seconds": moon_visibility_seconds,
                "moonset_lag_minutes": moon_visibility_seconds / 60.0,
                "illumination_percent": float(day["illumination_percent"]),
                "observer": {
                    "latitude": float(day["observer_latitude"]),
                    "longitude": float(day["observer_longitude"]),
                    "elevation_m": float(day["observer_elevation_m"]),
                },
            },
        }

    def build_chandra_darshana_result(
        self, festival_name: str, rule: dict[str, Any], winner: dict[str, Any]
    ) -> dict[str, Any]:
        target_interval = dict(winner["target_interval"])
        visibility_window = dict(winner["visibility_window"])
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
            "tithi_at_karmakala_today": overlap_seconds > 0.0,
            "tithi_at_karmakala_tomorrow": False,
            "tithi_coverage_seconds_today": overlap_seconds,
            "tithi_coverage_seconds_tomorrow": 0.0,
            "tithi_at_sunrise_today": bool(winner["target_at_sunrise"]),
            "tithi_at_sunrise_tomorrow": False,
            "is_tithi_vriddhi": False,
            "is_tithi_kshaya": False,
            "target_tithi_start_jd": float(target_interval["start_jd"]),
            "target_tithi_end_jd": float(target_interval["end_jd"]),
            "standard_date": str(winner["date"]),
            "observance_date": str(winner["date"]),
            "observance_note": None,
            "decision": {
                "strict_karmakala": True,
                "require_karmakala_match": True,
                "vriddhi_preference": None,
                "kshaya_preference": None,
                "preferred_nakshatra": None,
                "winning_reason": str(winner["reason"]),
                "winning_score": 1500 + min(240, int(moon_visibility_seconds // 60.0)),
                "winning_window_overlap_seconds": overlap_seconds,
                "winning_window_coverage_ratio": (
                    min(1.0, overlap_seconds / moon_visibility_seconds)
                    if moon_visibility_seconds > 0.0
                    else 0.0
                ),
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

    def chandra_darshana_reason_for_status(self, status_code: str) -> str:
        return {
            "SUCCESS_PRATIPADA_EARLY_EXCEPTION": (
                "chandra_darshana_success_pratipada_early_exception"
            ),
            "SUCCESS_DVITIYA_DEFAULT_WITH_DHARMA_SINDHU_CORROBORATION": (
                "chandra_darshana_success_dvitiya_with_dharma_sindhu_corroboration"
            ),
            "SUCCESS_DVITIYA_DEFAULT_MODERN_SS10_ONLY": (
                "chandra_darshana_success_dvitiya_modern_ss10_only"
            ),
            "SUCCESS_HYBRID_RESOLVED_MODERN_SS10_ONLY": (
                "chandra_darshana_success_hybrid_modern_ss10_only"
            ),
        }.get(status_code, "chandra_darshana_hybrid_candidate_rejected")

    def normalize_degrees(self, degrees: float) -> float:
        normalized = math.fmod(degrees, 360.0)
        if normalized < 0.0:
            normalized += 360.0
        return normalized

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
        # Prefer explicit JD fields. String "Moonrise" times are not Julian days.
        moonrise_jd = self.extract_jd(
            details.get("Moonrise_JD")
            if details.get("Moonrise_JD") is not None
            else ctx.get("moonrise_jd")
        )
        if moonrise_jd is None:
            moonrise_jd = self.extract_jd(
                (details.get("Panchanga") or {}).get("Moonrise_JD")
            )
        if moonrise_jd is not None:
            ctx = dict(ctx)
            ctx["moonrise_jd"] = moonrise_jd
        karmakala_available = karmakala_type != "moonrise" or moonrise_jd is not None
        if karmakala_available:
            karmakala_jd = self.karmakala_jd(karmakala_type, ctx)
            karmakala_window = self.karmakala_window_jd(karmakala_type, ctx)
        else:
            karmakala_jd = -1.0
            karmakala_window = {"start_jd": -1.0, "end_jd": -1.0}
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
            else (
                karmakala_available
                and self.is_target_at_point(karmakala_jd, target_interval)
            )
        )
        target_at_karmakala = bool(target_at_karmakala_point) or (
            karmakala_available
            and target_window_overlap_seconds > 0.0
            and not bool(rule.get("require_sunrise_vyapini", False))
        )
        target_during_observance = (
            karmakala_available
            and (target_interval["start_jd"] < next_sunrise_jd)
            and (target_interval["end_jd"] > sunrise_jd)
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
            "previous_sunrise_jd": float(
                ctx.get(
                    "previous_sunrise_jd",
                    sunrise_jd - max(0.0, next_sunrise_jd - sunrise_jd),
                )
            ),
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
        if type_str == "tithi_boundary":
            return {"start_jd": sunrise, "end_jd": nextSunrise}
        if type_str == "chandra_darshana_visibility":
            # Visibility window is evaluated separately; use sunset anchor for candidate build.
            return {"start_jd": sunset, "end_jd": sunset + (6.0 * fixedGhati)}
        raise ValueError(f"Unknown karmakala_type '{type_str}' in festival resolver.")

    def interval_overlap_seconds(
        self, target_interval: dict[str, float], window: dict[str, float]
    ) -> float:
        start = max(float(target_interval["start_jd"]), float(window["start_jd"]))
        end = min(float(target_interval["end_jd"]), float(window["end_jd"]))
        return max(0.0, (end - start) * 86400.0)

    def compare_kshaya_preference(
        self,
        left: dict[str, Any],
        right: dict[str, Any],
        kshaya_preference: str,
    ) -> int:
        """Kshaya tithi touches neither sunrise. Prefer:
        - merged_host_day / merged_day / host_day: civil day hosting the skipped tithi
        - last: later candidate day
        - first (default): earlier candidate day
        """
        preference = str(kshaya_preference).strip().lower()
        if preference in ("merged_host_day", "merged_day", "host_day", "merged"):
            left_host = bool(left.get("target_during_observance", False))
            right_host = bool(right.get("target_during_observance", False))
            if left_host != right_host:
                # Prefer the day that hosts the skipped tithi interval.
                return -1 if left_host else 1

            left_overlap = float(
                left.get(
                    "target_window_overlap_seconds",
                    left.get("winning_window_overlap_seconds", 0.0),
                )
                or 0.0
            )
            right_overlap = float(
                right.get(
                    "target_window_overlap_seconds",
                    right.get("winning_window_overlap_seconds", 0.0),
                )
                or 0.0
            )
            if left_overlap != right_overlap:
                return -1 if left_overlap > right_overlap else 1

            # Stable fallback: earlier civil day of the host pair.
            return (
                -1
                if left["day_offset"] < right["day_offset"]
                else (1 if left["day_offset"] > right["day_offset"] else 0)
            )

        if preference == "last":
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
            return self.compare_kshaya_preference(left, right, kshaya_preference)
        return 0

    def resolve_special_festival_candidate(
        self,
        date: datetime.date,
        rule: dict[str, Any],
        candidates: list[dict[str, Any]],
        today: dict[str, Any],
        target_interval: dict[str, Any],
    ) -> dict[str, Any] | None:
        if rule.get("tithi_boundary_rule") is not None:
            return self.resolve_tithi_boundary_truth_table(
                date, rule, candidates, target_interval
            )

        if bool(rule.get("holika_lunar_eclipse_exception", False)):
            return self.resolve_holika_lunar_eclipse_exception(candidates, today)

        if bool(rule.get("janmashtami_truth_table", False)):
            return self.resolve_janmashtami_truth_table(
                candidates, today, target_interval
            )

        if bool(rule.get("masik_janmashtami_truth_table", False)):
            return self.resolve_masik_janmashtami_truth_table(candidates)

        if bool(rule.get("vijayadashami_truth_table", False)):
            return self.resolve_vijayadashami_truth_table(candidates)

        if bool(rule.get("govatsa_truth_table", False)):
            return self.resolve_govatsa_truth_table(candidates)

        if bool(rule.get("mahashivaratri_truth_table", False)):
            return self.resolve_mahashivaratri_truth_table(candidates)

        if bool(rule.get("diwali_truth_table", False)):
            return self.resolve_diwali_truth_table(candidates)

        # PHP also routes any fasting tithi-11 through Vaishnava ekadashi nirnay.
        rule_tithi = rule.get("tithi", 0)
        is_ekadashi_rule = int(rule_tithi or 0) == 11 and (
            bool(rule.get("fasting", False))
            or bool(rule.get("ekadashi_nirnay_table", False))
            or bool(rule.get("require_vaishnava_ekadashi_today", False))
        )

        # Vaishnava default_tradition: never let madhyahna entry prefer override
        # Vaishnava Ekadashi nirnay (named must match ISKCON fasting day).
        is_vaishnava_mode = True
        try:
            from config import PANCHANG_DEFAULT_TRADITION

            is_vaishnava_mode = (
                str(PANCHANG_DEFAULT_TRADITION or "Vaishnava").lower() == "vaishnava"
            )
        except Exception:
            is_vaishnava_mode = True
        if bool(rule.get("prefer_tithi_entry_before_madhyahna", False)) and not (
            is_vaishnava_mode and is_ekadashi_rule
        ):
            winner = self.resolve_tithi_entry_before_madhyahna(candidates)
            if winner is not None:
                return winner

        if (
            bool(rule.get("ekadashi_nirnay_table", False))
            or bool(rule.get("require_vaishnava_ekadashi_today", False))
            or is_ekadashi_rule
        ):
            return self.resolve_ekadashi_nirnay_truth_table(candidates, target_interval)

        if bool(rule.get("purnima_vrat_18_ghadi_rule", False)):
            return self.resolve_purnima_vrat_truth_table(candidates)

        if bool(rule.get("pradosh_truth_table", False)) or self.is_pradosh_rule(rule):
            return self.resolve_pradosh_truth_table(candidates)

        if bool(rule.get("sankashti_truth_table", False)) or self.is_sankashti_rule(
            rule
        ):
            return self.resolve_sankashti_truth_table(candidates, rule)

        if bool(rule.get("vinayaki_chaturthi_truth_table", False)):
            return self.resolve_vinayaki_chaturthi_truth_table(candidates)

        if bool(rule.get("narasimha_jayanti_truth_table", False)):
            return self.resolve_narasimha_jayanti_truth_table(candidates)

        if bool(rule.get("raksha_bandhan_truth_table", False)):
            return self.resolve_raksha_bandhan_truth_table(candidates, target_interval)

        if bool(rule.get("govardhan_annakut_truth_table", False)):
            return self.resolve_govardhan_annakut_truth_table(
                candidates, target_interval
            )

        if bool(rule.get("nag_panchami_paraviddha_table", False)):
            return self.resolve_nag_panchami_truth_table(candidates, target_interval)

        if bool(rule.get("durgashtami_paraviddha_table", False)):
            return self.resolve_durgashtami_truth_table(candidates, target_interval)

        if bool(rule.get("akshaya_tritiya_purvahna_table", False)):
            return self.resolve_akshaya_tritiya_truth_table(candidates, target_interval)

        if bool(rule.get("anant_chaturdashi_paraviddha_table", False)):
            return self.resolve_anant_chaturdashi_truth_table(
                candidates, target_interval
            )

        if bool(rule.get("navratri_pratipada_table", False)):
            return self.resolve_navratri_pratipada_truth_table(
                candidates, target_interval
            )

        if bool(rule.get("durva_ashtami_purvaviddha_table", False)):
            return self.resolve_durva_ashtami_truth_table(candidates, target_interval)

        if bool(rule.get("lalita_panchami_aparahna_table", False)):
            return self.resolve_first_fallback_karmakala_truth_table(
                candidates, "lalita_panchami_aparahna"
            )

        if bool(rule.get("akshaya_navami_purvahna_table", False)):
            return self.resolve_first_fallback_karmakala_truth_table(
                candidates, "akshaya_navami_purvahna"
            )

        if bool(rule.get("naraka_chaturdashi_abhyanga_table", False)):
            return self.resolve_naraka_chaturdashi_abhyanga_truth_table(candidates)

        if bool(rule.get("darsha_amavasya_aparahna_table", False)):
            return self.resolve_darsha_amavasya_truth_table(candidates)

        if bool(rule.get("gauri_tritiya_parayuta_table", False)):
            return self.resolve_gauri_tritiya_truth_table(candidates)

        if bool(rule.get("madhyahna_purvatithi_vedha_rejection", False)):
            return self.resolve_madhyahna_purva_tithi_vedha_table(
                candidates,
                str(rule.get("vriddhi_preference", "first")),
                bool(
                    (rule.get("resolution_policy") or {}).get(
                        "both_days_prefer_navami_yuta", False
                    )
                ),
            )

        if bool(rule.get("panchami_viddha_allowed", False)):
            return self.resolve_skanda_sashti_truth_table(candidates)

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
        for flag in (
            "janmashtami_truth_table",
            "masik_janmashtami_truth_table",
            "vijayadashami_truth_table",
            "govatsa_truth_table",
            "mahashivaratri_truth_table",
            "diwali_truth_table",
            "ekadashi_nirnay_table",
            "purnima_vrat_18_ghadi_rule",
            "pradosh_truth_table",
            "sankashti_truth_table",
            "vinayaki_chaturthi_truth_table",
            "narasimha_jayanti_truth_table",
            "raksha_bandhan_truth_table",
            "govardhan_annakut_truth_table",
            "nag_panchami_paraviddha_table",
            "durgashtami_paraviddha_table",
            "akshaya_tritiya_purvahna_table",
            "anant_chaturdashi_paraviddha_table",
            "navratri_pratipada_table",
            "durva_ashtami_purvaviddha_table",
            "lalita_panchami_aparahna_table",
            "akshaya_navami_purvahna_table",
            "naraka_chaturdashi_abhyanga_table",
            "darsha_amavasya_aparahna_table",
            "gauri_tritiya_parayuta_table",
            "madhyahna_purvatithi_vedha_rejection",
            "panchami_viddha_allowed",
            "ashtami_viddha_rejection",
            "trayodashi_viddha_rejection",
            "previous_tithi_viddha_rejection",
            "tithi_boundary_rule",
        ):
            if bool(rule.get(flag, False)):
                return True
        return (
            self.is_ekadashi_nirnay_rule(rule)
            or self.is_pradosh_rule(rule)
            or self.is_sankashti_rule(rule)
        )

    def is_ekadashi_nirnay_rule(self, rule: dict[str, Any]) -> bool:
        return int(rule.get("tithi", 0) or 0) == 11 and (
            bool(rule.get("ekadashi_nirnay_table", False))
            or bool(rule.get("require_vaishnava_ekadashi_today", False))
        )

    def is_pradosh_rule(self, rule: dict[str, Any]) -> bool:
        return (
            int(rule.get("tithi", 0) or 0) == 13
            and self.normalize_karmakala_type(str(rule.get("karmakala_type", "")))
            == "pradosha"
            and bool(rule.get("fasting", False))
        )

    def is_sankashti_rule(self, rule: dict[str, Any]) -> bool:
        return (
            int(rule.get("tithi", 0) or 0) == 4
            and str(rule.get("paksha", "")) == "Krishna"
            and self.normalize_karmakala_type(str(rule.get("karmakala_type", "")))
            == "moonrise"
            and "sankashti" in str(rule.get("description", "")).lower()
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

        preference = str(kshaya_preference).strip().lower()
        if preference in ("merged_host_day", "merged_day", "host_day", "merged"):
            day1_host = bool(day1.get("target_during_observance", False))
            day2_host = bool(day2.get("target_during_observance", False))
            if day1_host and not day2_host:
                return self.mark_special_winner(day1, "generic_kshaya_merged_host_day1")
            if day2_host and not day1_host:
                return self.mark_special_winner(day2, "generic_kshaya_merged_host_day2")
            return self.mark_special_winner(
                day1, "generic_kshaya_merged_host_fallback_day1"
            )

        if preference == "first":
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
        """Mirror FestivalRuleTruthTables::resolveJanmashtamiTruthTable (PHP)."""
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
        # Pure Rohini on day2 only when day2 still has Ashtami during observance/karmakala.
        if (
            not day1["nakshatra_matches"]
            and day2["nakshatra_matches"]
            and (day2["target_during_observance"] or day2["target_at_karmakala"])
        ):
            return self.mark_special_winner(day2, "janmashtami_shuddha_rohini_day2")
        # Rohini on day1 (and possibly day2): prefer day2 only if day2 still has target.
        if day1["nakshatra_matches"] and (
            day2["target_during_observance"] or day2["target_at_karmakala"]
        ):
            return self.mark_special_winner(
                day2, "janmashtami_rohini_both_days_choose_day2"
            )
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(day1, "janmashtami_nishitha_only_day1")
        # Sunrise shuddha Ashtami day1 (no nishitha Rohini yoga) — PHP prefers this over bare Rohini day2.
        if day1["target_during_observance"]:
            return self.mark_special_winner(
                day1, "janmashtami_shuddha_sunrise_ashtami_day1"
            )
        if day2["target_during_observance"]:
            return self.mark_special_winner(
                day2,
                "janmashtami_nishitha_day2_or_both"
                if day2["target_at_karmakala"]
                else "janmashtami_no_rohini_default_day2",
            )
        return None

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
        """Satsangi Jeevan 4.60 Rama Navami madhyahna / ashtami-viddha table."""
        day1, day2 = candidates[0], candidates[1]

        day1_vyapti = float(
            day1.get("target_window_overlap_seconds", 0.0)
        ) > 0.0 or bool(day1.get("target_at_karmakala", False))
        day2_vyapti = float(
            day2.get("target_window_overlap_seconds", 0.0)
        ) > 0.0 or bool(day2.get("target_at_karmakala", False))
        day1_viddha = bool(day1.get("prev_tithi_at_sunrise", False)) or (
            self.previous_tithi_active_at_point(today, target_interval, "sunrise")
        )
        day2_viddha = bool(day2.get("prev_tithi_at_sunrise", False))
        day1_during = bool(day1.get("target_during_observance", False))
        day2_during = bool(day2.get("target_during_observance", False))

        day1_shuddha_vyapti = day1_vyapti and not day1_viddha and day1_during
        day2_shuddha_vyapti = day2_vyapti and not day2_viddha and day2_during

        # Both pure and madhyahna-vyapini → para (second) Navami.
        if day1_shuddha_vyapti and day2_shuddha_vyapti:
            return self.mark_special_winner(
                day2, "ram_navami_both_madhyahna_choose_para_day2"
            )

        if day1_shuddha_vyapti:
            return self.mark_special_winner(day1, "ram_navami_shuddha_madhyahna_day1")

        if day2_shuddha_vyapti:
            return self.mark_special_winner(day2, "ram_navami_shuddha_madhyahna_day2")

        # Ashtami-viddha first day rejected when a pure later day exists.
        if day1_viddha and not day2_viddha and day2_during:
            return self.mark_special_winner(
                day2, "ram_navami_ashtami_viddha_reject_choose_para_day2"
            )

        # Neither clearly madhyahna-vyapini → later/pure Navami when available.
        if not day1_vyapti and not day2_vyapti:
            if not day2_viddha and day2_during:
                return self.mark_special_winner(
                    day2, "ram_navami_neither_madhyahna_choose_para_day2"
                )
            if day1_during:
                return self.mark_special_winner(
                    day1, "ram_navami_kshaya_accept_purva_yuk_day1"
                )

        if day1_vyapti and day1_during and not day2_vyapti:
            return self.mark_special_winner(
                day1,
                "ram_navami_kshaya_accept_ashtami_viddha_day1"
                if day1_viddha
                else "ram_navami_shuddha_madhyahna_day1",
            )

        if day2_vyapti and day2_during:
            return self.mark_special_winner(
                day2,
                "ram_navami_accept_day2_with_vedha"
                if day2_viddha
                else "ram_navami_shuddha_madhyahna_day2",
            )

        if day2_during:
            return self.mark_special_winner(day2, "ram_navami_fallback_para_day2")

        return self.mark_special_winner(day1, "ram_navami_fallback_purva_day1")

    def is_phuldolotsava_rule(self, rule: dict[str, Any]) -> bool:
        return (
            str(rule.get("resolver", "")) == "phuldolotsava"
            or str(rule.get("family", "")) == "phuldolotsava"
            or str(rule.get("dual_day_rule", ""))
            == "if_purnima_and_pratipada_both_have_sunrise_uttara_phalguni_choose_purnima"
        )

    def resolve_phuldolotsava_festival(
        self,
        festival_name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        """Satsangi Jeevan 4.60 Phuldolotsava dual-day sunrise-nakshatra selection."""
        required_nakshatra = str(rule.get("nakshatra", "Uttara Phalguni"))
        karmakala_type = self.normalize_karmakala_type(
            str(rule.get("karmakala_type", "sunrise"))
        )
        require_sunrise_nakshatra = bool(rule.get("require_sunrise_nakshatra", True))

        day_specs = [
            {"details": today, "date": date, "offset": 0},
            {
                "details": tomorrow,
                "date": date + datetime.timedelta(days=1),
                "offset": 1,
            },
        ]

        purnima_day = None
        pratipada_day = None

        for spec in day_specs:
            role = self.phuldolotsava_candidate_role(spec["details"], rule)
            if role is None:
                continue

            has_sunrise_nak = self.has_sunrise_nakshatra(
                spec["details"], required_nakshatra
            )
            entry = {
                "date": spec["date"].isoformat(),
                "day_offset": spec["offset"],
                "role": role,
                "has_sunrise_nakshatra": has_sunrise_nak,
                "paksha": "Shukla" if role == "purnima" else "Krishna",
                "tithi": 15 if role == "purnima" else 1,
            }
            if role == "purnima":
                purnima_day = entry
            else:
                pratipada_day = entry

        if purnima_day is None and pratipada_day is None:
            return None

        purnima_match = (
            isinstance(purnima_day, dict) and purnima_day["has_sunrise_nakshatra"]
        )
        pratipada_match = (
            isinstance(pratipada_day, dict) and pratipada_day["has_sunrise_nakshatra"]
        )

        if purnima_match and pratipada_match:
            winner = purnima_day
            reason = "phuldolotsava_both_have_sunrise_uttara_phalguni_choose_purnima"
        elif purnima_match:
            winner = purnima_day
            reason = "phuldolotsava_purnima_sunrise_uttara_phalguni"
        elif pratipada_match:
            winner = pratipada_day
            reason = "phuldolotsava_pratipada_sunrise_uttara_phalguni"
        elif isinstance(pratipada_day, dict):
            winner = pratipada_day
            reason = "phuldolotsava_fallback_pratipada_without_sunrise_uttara_phalguni"
        else:
            # Only Purnima in window without sunrise Uttara Phalguni — defer.
            return None

        try:
            from config import PANCHANGA_CALENDAR_TYPE

            cal_default = str(PANCHANGA_CALENDAR_TYPE).lower()
        except Exception:
            cal_default = "amanta"

        calendar_type = str(
            today.get("Hindu_Calendar", {}).get("Calendar_Type", cal_default)
        ).lower()

        return {
            "festival_name": festival_name,
            "required_tithi": winner["tithi"],
            "paksha": winner["paksha"],
            "calendar_type": calendar_type,
            "karmakala_type": karmakala_type,
            "tithi_at_karmakala_today": purnima_match
            or (
                pratipada_day is not None
                and pratipada_day["day_offset"] == 0
                and pratipada_match
            ),
            "tithi_at_karmakala_tomorrow": (
                purnima_day is not None
                and purnima_day["day_offset"] == 1
                and purnima_match
            )
            or (
                pratipada_day is not None
                and pratipada_day["day_offset"] == 1
                and pratipada_match
            ),
            "tithi_coverage_seconds_today": 0.0,
            "tithi_coverage_seconds_tomorrow": 0.0,
            "tithi_at_sunrise_today": self.phuldolotsava_candidate_role(today, rule)
            is not None,
            "tithi_at_sunrise_tomorrow": self.phuldolotsava_candidate_role(
                tomorrow, rule
            )
            is not None,
            "is_tithi_vriddhi": False,
            "is_tithi_kshaya": False,
            "target_tithi_start_jd": None,
            "target_tithi_end_jd": None,
            "standard_date": winner["date"],
            "observance_date": winner["date"],
            "observance_note": None,
            "decision": {
                "strict_karmakala": bool(rule.get("strict_karmakala", True)),
                "require_sunrise_nakshatra": require_sunrise_nakshatra,
                "preferred_nakshatra": required_nakshatra,
                "dual_day_rule": rule.get(
                    "dual_day_rule",
                    "if_purnima_and_pratipada_both_have_sunrise_uttara_phalguni_choose_purnima",
                ),
                "purnima_has_sunrise_nakshatra": purnima_match,
                "pratipada_has_sunrise_nakshatra": pratipada_match,
                "winning_role": winner["role"],
                "winning_reason": reason,
                "winning_score": 1100 if (purnima_match or pratipada_match) else 700,
            },
        }

    def phuldolotsava_candidate_role(
        self, details: dict[str, Any], rule: dict[str, Any]
    ) -> str | None:
        if not self.phuldolotsava_month_allowed(details, rule):
            return None

        tithi = details.get("Tithi", {}) or {}
        paksha = str(tithi.get("paksha", ""))
        index = int(tithi.get("index", 0) or 0)
        if index > 15:
            index -= 15

        sunrise_tithi = details.get("Tithi_At_Sunrise", {}) or {}
        if sunrise_tithi:
            sunrise_paksha = str(sunrise_tithi.get("paksha", paksha))
            sunrise_index = int(sunrise_tithi.get("index", index) or index)
            if sunrise_index > 15:
                sunrise_index -= 15
            paksha = sunrise_paksha
            index = sunrise_index

        if paksha == "Shukla" and index == 15:
            return "purnima"
        if paksha == "Krishna" and index == 1:
            return "pratipada"
        return None

    def phuldolotsava_month_allowed(
        self, details: dict[str, Any], rule: dict[str, Any]
    ) -> bool:
        calendar = details.get("Hindu_Calendar", {}) or {}
        amanta = self.normalize_month_name(
            str(calendar.get("Month_Amanta_En", calendar.get("Month_Amanta", "")))
        )
        purnimanta = self.normalize_month_name(
            str(
                calendar.get(
                    "Month_Purnimanta_En", calendar.get("Month_Purnimanta", "")
                )
            )
        )
        try:
            from config import PANCHANGA_CALENDAR_TYPE

            cal_default = str(PANCHANGA_CALENDAR_TYPE).lower()
        except Exception:
            cal_default = "amanta"
        calendar_type = str(calendar.get("Calendar_Type", cal_default)).lower()

        allowed_amanta = [
            self.normalize_month_name(str(m))
            for m in (
                rule.get("allowed_months_amanta")
                if rule.get("allowed_months_amanta") is not None
                else ([rule["month_amanta"]] if "month_amanta" in rule else [])
            )
        ]
        allowed_purnimanta = [
            self.normalize_month_name(str(m))
            for m in (
                rule.get("allowed_months_purnimanta")
                if rule.get("allowed_months_purnimanta") is not None
                else ([rule["month_purnimanta"]] if "month_purnimanta" in rule else [])
            )
        ]

        if str(rule.get("family", "")) == "phuldolotsava" and allowed_amanta:
            return amanta != "" and amanta in allowed_amanta

        if calendar_type == "purnimanta":
            if allowed_purnimanta:
                return purnimanta != "" and purnimanta in allowed_purnimanta
            if allowed_amanta:
                return amanta != "" and amanta in allowed_amanta
            return True

        if allowed_amanta:
            return amanta != "" and amanta in allowed_amanta
        if allowed_purnimanta:
            return purnimanta != "" and purnimanta in allowed_purnimanta
        return True

    def has_sunrise_nakshatra(
        self, details: dict[str, Any], required_nakshatra: str
    ) -> bool:
        required_number = self.resolve_nakshatra_number(required_nakshatra)

        sunrise_nak = details.get("Nakshatra_At_Sunrise", {}) or {}
        if sunrise_nak:
            sunrise_number = self.resolve_snapshot_nakshatra_number(sunrise_nak)
            if required_number is not None and sunrise_number is not None:
                return required_number == sunrise_number
            sunrise_name = str(sunrise_nak.get("name", ""))
            if sunrise_name:
                return required_nakshatra.lower() == sunrise_name.lower() or (
                    required_number is not None
                    and self.resolve_nakshatra_number(sunrise_name) == required_number
                )

        day_nak = details.get("Nakshatra", {}) or {}
        day_number = self.resolve_snapshot_nakshatra_number(day_nak)
        if required_number is not None and day_number is not None:
            return required_number == day_number

        day_name = str(day_nak.get("name", ""))
        if day_name:
            return required_nakshatra.lower() == day_name.lower() or (
                required_number is not None
                and self.resolve_nakshatra_number(day_name) == required_number
            )

        ctx = details.get("Resolution_Context", {}) or {}
        sunrise_jd = float(ctx.get("sunrise_jd", 0.0) or 0.0)
        if sunrise_jd > 0.0:
            for interval in details.get("Nakshatra_Windows", []) or []:
                if not isinstance(interval, dict):
                    continue
                name = str(interval.get("name", interval.get("nakshatra", "")))
                interval_number = self.resolve_nakshatra_number(name)
                matches = (
                    required_number is not None
                    and interval_number is not None
                    and required_number == interval_number
                ) or (name.lower() == required_nakshatra.lower())
                if not matches:
                    continue
                start = self.extract_jd(
                    interval.get("start_jd", (interval.get("start") or {}).get("jd"))
                )
                end = self.extract_jd(
                    interval.get("end_jd", (interval.get("end") or {}).get("jd"))
                )
                if (
                    start is not None
                    and end is not None
                    and sunrise_jd >= start
                    and sunrise_jd < end
                ):
                    return True
        return False

    def resolve_masik_janmashtami_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1, day2 = candidates[0], candidates[1]
        if day1["target_at_karmakala"] and not day2["target_at_karmakala"]:
            return self.mark_special_winner(
                day1, "masik_janmashtami_nishitha_only_day1"
            )
        if not day1["target_at_karmakala"] and day2["target_at_karmakala"]:
            return self.mark_special_winner(
                day2, "masik_janmashtami_nishitha_only_day2"
            )
        if day1["target_at_karmakala"]:
            return self.mark_special_winner(
                day1, "masik_janmashtami_both_nishitha_choose_day1"
            )
        if day1["target_during_observance"]:
            winner = self.mark_special_winner(
                day1, "masik_janmashtami_no_nishitha_fallback_day1"
            )
            winner["score"] = min(int(winner.get("score", 0)), 19_000)
            return winner
        if day2["target_during_observance"]:
            winner = self.mark_special_winner(
                day2, "masik_janmashtami_no_nishitha_fallback_day2"
            )
            winner["score"] = min(int(winner.get("score", 0)), 19_000)
            return winner
        return None

    def resolve_govardhan_annakut_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        """SJ 4.58: sayahna-vyapini + ≥9 muhurtas; else Amavasya-viddha prev day (Bhuj Mandir)."""
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day2_sunrise = float(day2.get("sunrise_jd", 0.0))

        if self.is_target_at_point(day2_sunrise, target_interval):
            safe = self._is_govardhan_safe_udaya_pratipada_day(day2, target_interval)
            if safe["safe"]:
                return (
                    self.mark_special_winner(day2, safe["reason"])
                    if day2.get("target_during_observance")
                    else None
                )
            return (
                self.mark_special_winner(day1, safe["reason"])
                if day1.get("target_during_observance")
                else None
            )

        if bool(day1.get("target_at_sunrise", False)):
            safe = self._is_govardhan_safe_udaya_pratipada_day(day1, target_interval)
            if safe["safe"] and day1.get("target_during_observance"):
                return self.mark_special_winner(day1, safe["reason"])
            return None

        if day1.get("target_during_observance"):
            return self.mark_special_winner(
                day1,
                "govardhan_kshaya_pratipada_sthula_chandra_darshana_amavasya_viddha_day",
            )
        return None

    def _is_govardhan_safe_udaya_pratipada_day(
        self, day: dict[str, Any], target_interval: dict[str, Any]
    ) -> dict[str, Any]:
        sunrise_jd = float(day.get("sunrise_jd", 0.0))
        target_end_jd = float(target_interval.get("end_jd", 0.0))
        day_muhurta_seconds = float(day.get("day_muhurta_seconds", 0.0))
        fallback_threshold_seconds = (
            self.GOVARDHAN_PREVIOUS_VIDDHA_FALLBACK_BELOW_MUHURTAS * day_muhurta_seconds
        )
        full_rites_threshold_seconds = (
            self.GOVARDHAN_LATER_PRATIPADA_FULL_RITES_MUHURTAS * day_muhurta_seconds
        )
        post_sunrise_seconds = max(0.0, (target_end_jd - sunrise_jd) * 86400.0)

        # SJ 4.58: sayahna-vyapini means overlap with the local sayankala window,
        # not necessarily survival until the exact sunset instant.
        sayahna_vyapini = float(day.get("target_window_overlap_seconds", 0.0)) > 0.0
        if not sayahna_vyapini:
            return {
                "safe": False,
                "reason": "govardhan_pratipada_not_sayahna_use_amavasya_viddha_prev_day",
            }

        if (
            fallback_threshold_seconds <= 0.0
            or post_sunrise_seconds < fallback_threshold_seconds
        ):
            return {
                "safe": False,
                "reason": "govardhan_pratipada_below_9_muhurta_use_amavasya_viddha_prev_day",
            }

        if (
            full_rites_threshold_seconds > 0.0
            and post_sunrise_seconds >= full_rites_threshold_seconds
        ):
            return {
                "safe": True,
                "reason": "govardhan_pratipada_10_muhurta_sayahna_later_day",
            }

        return {
            "safe": True,
            "reason": "govardhan_pratipada_9_plus_muhurta_sayahna_later_day",
        }

    def resolve_nag_panchami_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        six_ghadi_jd = self.NAG_PANCHAMI_SHASHTHI_VEDHA_GHADI * 24.0 / 1440.0
        start_jd = float(target_interval.get("start_jd", 0.0))
        end_jd = float(target_interval.get("end_jd", 0.0))
        day1_sunrise = float(day1.get("sunrise_jd", 0.0))
        day2_sunrise = float(day2.get("sunrise_jd", 0.0))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))

        if day1_at_sunrise and day2_at_sunrise:
            return (
                self.mark_special_winner(day1, "nag_panchami_vriddhi_first_day")
                if day1.get("target_during_observance")
                else None
            )

        if day2_at_sunrise:
            panchami_span_day2 = max(0.0, end_jd - day2_sunrise)
            if panchami_span_day2 >= six_ghadi_jd:
                return (
                    self.mark_special_winner(
                        day2, "nag_panchami_shashthi_viddha_6_ghadi_day2"
                    )
                    if day2.get("target_during_observance")
                    else None
                )
            chaturthi_span_day1 = max(0.0, start_jd - day1_sunrise)
            if chaturthi_span_day1 <= six_ghadi_jd:
                if day1.get("target_during_observance"):
                    return self.mark_special_winner(
                        day1, "nag_panchami_chaturthi_vedha_under_6_ghadi_day1"
                    )
                return (
                    self.mark_special_winner(
                        day2, "nag_panchami_short_pair_fallback_day2"
                    )
                    if day2.get("target_during_observance")
                    else None
                )
            return (
                self.mark_special_winner(
                    day2, "nag_panchami_chaturthi_vedha_over_6_ghadi_day2"
                )
                if day2.get("target_during_observance")
                else None
            )

        if day1_at_sunrise:
            panchami_span_day1 = max(0.0, end_jd - day1_sunrise)
            if panchami_span_day1 >= six_ghadi_jd and day1.get(
                "target_during_observance"
            ):
                return self.mark_special_winner(
                    day1, "nag_panchami_shashthi_viddha_6_ghadi_day1"
                )
            return None

        if day1.get("target_during_observance"):
            return self.mark_special_winner(
                day1, "nag_panchami_kshaya_chaturthi_viddha_day1"
            )
        return None

    def resolve_durgashtami_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        end_jd = float(target_interval.get("end_jd", 0.0))
        day1_sunrise = float(day1.get("sunrise_jd", 0.0))
        day2_sunrise = float(day2.get("sunrise_jd", 0.0))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))

        if day1_at_sunrise and day2_at_sunrise:
            return (
                self.mark_special_winner(day1, "durgashtami_vriddhi_first_day")
                if day1.get("target_during_observance")
                else None
            )

        if day2_at_sunrise:
            threshold = self.DURGASHTAMI_PARAVIDDHA_MUHURTAS * float(
                day2.get("day_muhurta_seconds", 0.0)
            )
            span = max(0.0, (end_jd - day2_sunrise) * 86400.0)
            if threshold > 0.0 and span >= threshold:
                return (
                    self.mark_special_winner(
                        day2, "durgashtami_navami_viddha_3_muhurta_day2"
                    )
                    if day2.get("target_during_observance")
                    else None
                )
            if day1.get("target_during_observance"):
                return self.mark_special_winner(
                    day1, "durgashtami_below_3_muhurta_saptami_viddha_day1"
                )
            return (
                self.mark_special_winner(day2, "durgashtami_short_pair_fallback_day2")
                if day2.get("target_during_observance")
                else None
            )

        if day1_at_sunrise:
            threshold = self.DURGASHTAMI_PARAVIDDHA_MUHURTAS * float(
                day1.get("day_muhurta_seconds", 0.0)
            )
            span = max(0.0, (end_jd - day1_sunrise) * 86400.0)
            if (
                threshold > 0.0
                and span >= threshold
                and day1.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day1, "durgashtami_navami_viddha_3_muhurta_day1"
                )
            return None

        if day1.get("target_during_observance"):
            return self.mark_special_winner(
                day1, "durgashtami_kshaya_saptami_yuta_day1"
            )
        return None

    def resolve_akshaya_tritiya_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        end_jd = float(target_interval.get("end_jd", 0.0))
        day2_sunrise = float(day2.get("sunrise_jd", 0.0))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))

        if day1_at_sunrise and day2_at_sunrise:
            return (
                self.mark_special_winner(day1, "akshaya_tritiya_vriddhi_first_day")
                if day1.get("target_during_observance")
                else None
            )

        if day2_at_sunrise:
            day1_purvahna = float(day1.get("target_window_overlap_seconds", 0.0)) > 0.0
            if day1_purvahna:
                threshold = self.AKSHAYA_TRITIYA_PURVAHNA_MUHURTAS * float(
                    day2.get("day_muhurta_seconds", 0.0)
                )
                span = max(0.0, (end_jd - day2_sunrise) * 86400.0)
                if threshold > 0.0 and span >= threshold:
                    return (
                        self.mark_special_winner(
                            day2, "akshaya_tritiya_both_purvahna_day2_3_muhurta"
                        )
                        if day2.get("target_during_observance")
                        else None
                    )
                return (
                    self.mark_special_winner(
                        day1,
                        "akshaya_tritiya_both_purvahna_below_3_muhurta_purva_day1",
                    )
                    if day1.get("target_during_observance")
                    else None
                )
            return (
                self.mark_special_winner(day2, "akshaya_tritiya_purvahna_vyapini_day2")
                if day2.get("target_during_observance")
                else None
            )

        if day1_at_sunrise:
            return None

        return (
            self.mark_special_winner(day1, "akshaya_tritiya_kshaya_first_day")
            if day1.get("target_during_observance")
            else None
        )

    def resolve_anant_chaturdashi_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        end_jd = float(target_interval.get("end_jd", 0.0))
        day1_sunrise = float(day1.get("sunrise_jd", 0.0))
        day2_sunrise = float(day2.get("sunrise_jd", 0.0))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))

        if day1_at_sunrise and day2_at_sunrise:
            return (
                self.mark_special_winner(day1, "anant_chaturdashi_vriddhi_first_day")
                if day1.get("target_during_observance")
                else None
            )

        if day2_at_sunrise:
            threshold = self.ANANT_CHATURDASHI_PARAVIDDHA_MUHURTAS * float(
                day2.get("day_muhurta_seconds", 0.0)
            )
            span = max(0.0, (end_jd - day2_sunrise) * 86400.0)
            if threshold > 0.0 and span >= threshold:
                return (
                    self.mark_special_winner(day2, "anant_chaturdashi_2_muhurta_day2")
                    if day2.get("target_during_observance")
                    else None
                )
            if day1.get("target_during_observance"):
                return self.mark_special_winner(
                    day1, "anant_chaturdashi_below_2_muhurta_prev_day1"
                )
            return (
                self.mark_special_winner(
                    day2, "anant_chaturdashi_short_pair_fallback_day2"
                )
                if day2.get("target_during_observance")
                else None
            )

        if day1_at_sunrise:
            threshold = self.ANANT_CHATURDASHI_PARAVIDDHA_MUHURTAS * float(
                day1.get("day_muhurta_seconds", 0.0)
            )
            span = max(0.0, (end_jd - day1_sunrise) * 86400.0)
            if (
                threshold > 0.0
                and span >= threshold
                and day1.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day1, "anant_chaturdashi_2_muhurta_day1"
                )
            return None

        return (
            self.mark_special_winner(day1, "anant_chaturdashi_kshaya_day1")
            if day1.get("target_during_observance")
            else None
        )

    def resolve_navratri_pratipada_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        end_jd = float(target_interval.get("end_jd", 0.0))
        day1_sunrise = float(day1.get("sunrise_jd", 0.0))
        day2_sunrise = float(day2.get("sunrise_jd", 0.0))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))

        if day1_at_sunrise and day2_at_sunrise:
            return (
                self.mark_special_winner(day1, "navratri_pratipada_vriddhi_first_day")
                if day1.get("target_during_observance")
                else None
            )

        if day2_at_sunrise:
            threshold = self.NAVRATRI_PRATIPADA_MIN_MUHURTAS * float(
                day2.get("day_muhurta_seconds", 0.0)
            )
            span = max(0.0, (end_jd - day2_sunrise) * 86400.0)
            if threshold > 0.0 and span >= threshold:
                return (
                    self.mark_special_winner(
                        day2, "navratri_pratipada_one_muhurta_day2"
                    )
                    if day2.get("target_during_observance")
                    else None
                )
            return (
                self.mark_special_winner(
                    day1, "navratri_pratipada_below_one_muhurta_amavasya_viddha_day1"
                )
                if day1.get("target_during_observance")
                else None
            )

        if day1_at_sunrise:
            threshold = self.NAVRATRI_PRATIPADA_MIN_MUHURTAS * float(
                day1.get("day_muhurta_seconds", 0.0)
            )
            span = max(0.0, (end_jd - day1_sunrise) * 86400.0)
            if (
                threshold > 0.0
                and span >= threshold
                and day1.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day1, "navratri_pratipada_one_muhurta_day1"
                )
            return None

        return (
            self.mark_special_winner(
                day1, "navratri_pratipada_kshaya_amavasya_viddha_day1"
            )
            if day1.get("target_during_observance")
            else None
        )

    def resolve_durva_ashtami_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        start_jd = float(target_interval.get("start_jd", 0.0))
        day1_sunset = float(day1.get("sunset_jd", 0.0))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))

        if day1_at_sunrise and day2_at_sunrise:
            return (
                self.mark_special_winner(day1, "durva_ashtami_vriddhi_first_day")
                if day1.get("target_during_observance")
                else None
            )

        if day2_at_sunrise:
            threshold = self.DURVA_ASHTAMI_PURVAVIDDHA_MUHURTAS * float(
                day1.get("day_muhurta_seconds", 0.0)
            )
            lead = max(0.0, (day1_sunset - start_jd) * 86400.0)
            if (
                threshold > 0.0
                and lead >= threshold
                and day1.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day1, "durva_ashtami_purvaviddha_three_muhurta_before_sunset_day1"
                )
            return (
                self.mark_special_winner(
                    day2, "durva_ashtami_day2_when_no_three_muhurta_purvaviddha"
                )
                if day2.get("target_during_observance")
                else None
            )

        if day1_at_sunrise and day1.get("target_during_observance"):
            return self.mark_special_winner(day1, "durva_ashtami_first_sunrise_day")

        return (
            self.mark_special_winner(day1, "durva_ashtami_kshaya_first_day")
            if day1.get("target_during_observance")
            else None
        )

    def resolve_first_fallback_karmakala_truth_table(
        self, candidates: list[dict[str, Any]], reason_prefix: str
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_overlap = float(day1.get("target_window_overlap_seconds", 0.0))
        day2_overlap = float(day2.get("target_window_overlap_seconds", 0.0))

        if (
            day1_overlap > 0.0
            and day2_overlap <= 0.0
            and day1.get("target_during_observance")
        ):
            return self.mark_special_winner(
                day1, f"{reason_prefix}_only_first_karmakala"
            )
        if (
            day2_overlap > 0.0
            and day1_overlap <= 0.0
            and day2.get("target_during_observance")
        ):
            return self.mark_special_winner(
                day2, f"{reason_prefix}_only_second_karmakala"
            )
        return (
            self.mark_special_winner(
                day1, f"{reason_prefix}_both_or_neither_keep_first"
            )
            if day1.get("target_during_observance")
            else None
        )

    def resolve_naraka_chaturdashi_abhyanga_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_at_moonrise = bool(day1.get("target_at_karmakala", False))
        day2_at_moonrise = bool(day2.get("target_at_karmakala", False))

        if day1_at_moonrise and not day2_at_moonrise:
            return self.mark_special_winner(
                day1, "naraka_chaturdashi_abhyanga_chandrodaya_day1"
            )
        if not day1_at_moonrise and day2_at_moonrise:
            return self.mark_special_winner(
                day2, "naraka_chaturdashi_abhyanga_chandrodaya_day2"
            )
        if day1_at_moonrise:
            return self.mark_special_winner(
                day1, "naraka_chaturdashi_abhyanga_both_chandrodaya_keep_first"
            )
        if day1.get("target_at_sunrise"):
            return self.mark_special_winner(
                day1, "naraka_chaturdashi_abhyanga_ushah_sunrise_fallback_day1"
            )
        if day2.get("target_at_sunrise"):
            return self.mark_special_winner(
                day2, "naraka_chaturdashi_abhyanga_ushah_sunrise_fallback_day2"
            )
        if day1.get("target_during_observance"):
            return self.mark_special_winner(
                day1, "naraka_chaturdashi_abhyanga_observance_fallback_day1"
            )
        return (
            self.mark_special_winner(
                day2, "naraka_chaturdashi_abhyanga_observance_fallback_day2"
            )
            if day2.get("target_during_observance")
            else None
        )

    def resolve_tithi_boundary_truth_table(
        self,
        date: datetime.date,
        rule: dict[str, Any],
        candidates: list[dict[str, Any]],
        target_interval: dict[str, Any],
    ) -> dict[str, Any] | None:
        boundary_rule = str(rule.get("tithi_boundary_rule", ""))
        if boundary_rule == "start":
            boundary_jd = target_interval.get("start_jd")
        elif boundary_rule == "end":
            boundary_jd = target_interval.get("end_jd")
        else:
            boundary_jd = None
        if not isinstance(boundary_jd, (int, float)):
            return None

        day_start_jd = self._date_start_jd(date)
        day_end_jd = self._date_start_jd(date + datetime.timedelta(days=1))
        tomorrow_end_jd = self._date_start_jd(date + datetime.timedelta(days=2))

        if day_start_jd <= boundary_jd < day_end_jd and len(candidates) > 0:
            return self.mark_special_winner(
                candidates[0], f"tithi_boundary_{boundary_rule}_same_civil_day"
            )
        if day_end_jd <= boundary_jd < tomorrow_end_jd and len(candidates) > 1:
            return self.mark_special_winner(
                candidates[1], f"tithi_boundary_{boundary_rule}_next_civil_day"
            )
        return None

    def _date_start_jd(self, date: datetime.date) -> float:
        """Julian Day at 00:00 (gregorian) for civil-date boundary comparisons."""
        try:
            from astronomy.jme_compat import julday

            return float(julday(date.year, date.month, date.day, 0.0))
        except Exception:
            y, m, d = date.year, date.month, date.day
            if m <= 2:
                y -= 1
                m += 12
            a = y // 100
            b = 2 - a + a // 4
            return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5

    def resolve_gauri_tritiya_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict):
            return None
        if (
            isinstance(day2, dict)
            and day2.get("target_during_observance")
            and not day2.get("rule_rejected")
        ):
            return self.mark_special_winner(
                day2, "gauri_tritiya_parayuta_chaturthi_yukta_day2"
            )
        if day1.get("target_during_observance") and not day1.get("rule_rejected"):
            return self.mark_special_winner(
                day1, "gauri_tritiya_kshaya_dvitiya_yukta_day1"
            )
        return None

    def resolve_darsha_amavasya_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))
        day1_overlap = float(day1.get("target_window_overlap_seconds", 0.0))
        day2_overlap = float(day2.get("target_window_overlap_seconds", 0.0))

        # Prefer prior day when Amavasya covers that day's aparahna and next
        # sunrise is Amavasya (PHP: darsha_amavasya_day_before_sunrise_aparahna).
        if (
            day2_at_sunrise
            and not day1_at_sunrise
            and day1_overlap > 0.0
            and day1.get("target_during_observance")
        ):
            return self.mark_special_winner(
                day1, "darsha_amavasya_day_before_sunrise_aparahna"
            )

        if day1_at_sunrise and day2_at_sunrise and day1.get("target_during_observance"):
            return self.mark_special_winner(day1, "darsha_amavasya_vriddhi_first_day")

        if day1_overlap > 0.0 and day2_overlap > 0.0:
            if abs(day1_overlap - day2_overlap) < 1.0:
                return (
                    self.mark_special_winner(
                        day2, "darsha_amavasya_equal_aparahna_second_day"
                    )
                    if day2.get("target_during_observance")
                    else None
                )
            winner = day1 if day1_overlap > day2_overlap else day2
            return (
                self.mark_special_winner(
                    winner, "darsha_amavasya_longer_aparahna_overlap"
                )
                if winner.get("target_during_observance")
                else None
            )

        if day1_overlap > 0.0 and day1.get("target_during_observance"):
            return self.mark_special_winner(day1, "darsha_amavasya_only_first_aparahna")
        if day2_overlap > 0.0 and day2.get("target_during_observance"):
            return self.mark_special_winner(
                day2, "darsha_amavasya_only_second_aparahna"
            )
        if (
            not day1_at_sunrise
            and not day2_at_sunrise
            and day1.get("target_during_observance")
        ):
            return self.mark_special_winner(day1, "darsha_amavasya_kshaya_first_day")
        return (
            self.mark_special_winner(day2, "darsha_amavasya_no_aparahna_second_day")
            if day2.get("target_during_observance")
            else None
        )

    def resolve_tithi_entry_before_madhyahna(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        """Mirror FestivalRuleTruthTables::resolveTithiEntryBeforeMadhyahna (PHP)."""
        day1 = candidates[0] if len(candidates) > 0 else None
        if not isinstance(day1, dict):
            return None
        start = float(day1.get("target_interval_start_jd", 0.0) or 0.0)
        sunrise = float(day1.get("sunrise_jd", 0.0) or 0.0)
        sunset = float(day1.get("sunset_jd", 0.0) or 0.0)
        if start <= 0.0 or sunrise <= 0.0 or sunset <= sunrise:
            return None
        madhyahna = sunrise + ((sunset - sunrise) / 2.0)
        if (
            start > sunrise + 1e-9
            and start < madhyahna - 1e-9
            and day1.get("target_during_observance")
        ):
            return self.mark_special_winner(
                day1, "target_tithi_entry_before_madhyahna"
            )
        return None

    def resolve_ekadashi_nirnay_truth_table(
        self, candidates: list[dict[str, Any]], target_interval: dict[str, Any]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        from astrology.utils import determine_ekadashi

        ekadashi_decision = determine_ekadashi(
            float(target_interval.get("start_jd", 0.0)),
            float(target_interval.get("end_jd", 0.0)),
            float(target_interval.get("start_jd", 0.0)),
            float(target_interval.get("end_jd", 0.0)),
            float(day1.get("sunrise_jd", 0.0)),
            float(day2.get("sunrise_jd", day1.get("next_sunrise_jd", 0.0))),
            "Vaishnava",
            float(day1.get("previous_sunrise_jd", 0.0)),
        )

        fasting_day = str(ekadashi_decision.get("fasting_day", ""))
        case_key = str(ekadashi_decision.get("case_key", "ekadashi_nirnay"))
        if fasting_day.startswith("Tomorrow"):
            winner = self.mark_special_winner(day2, f"ekadashi_{case_key}")
            winner["ekadashi_selection"] = ekadashi_decision
            return winner
        if fasting_day == "Today" and day1.get("target_during_observance"):
            winner = self.mark_special_winner(day1, f"ekadashi_{case_key}")
            winner["ekadashi_selection"] = ekadashi_decision
            return winner
        return None

    def resolve_pradosh_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_overlap = float(day1.get("target_window_overlap_seconds", 0.0))
        day2_overlap = float(day2.get("target_window_overlap_seconds", 0.0))
        day1_coverage = float(day1.get("target_window_coverage_ratio", 0.0))

        if day1_overlap > 0.0 and day2_overlap > 0.0:
            if day1_coverage >= 0.999 and day1.get("target_during_observance"):
                return self.mark_special_winner(
                    day1, "pradosh_first_day_full_pradosha_coverage"
                )
            return (
                self.mark_special_winner(day2, "pradosh_both_partial_choose_day2")
                if day2.get("target_during_observance")
                else None
            )
        if day1_overlap > 0.0 and day1.get("target_during_observance"):
            return self.mark_special_winner(day1, "pradosh_only_day1_pradosha_vyapini")
        if day2_overlap > 0.0 and day2.get("target_during_observance"):
            return self.mark_special_winner(day2, "pradosh_only_day2_pradosha_vyapini")
        return None

    def resolve_sankashti_truth_table(
        self,
        candidates: list[dict[str, Any]],
        rule: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        """Mirror FestivalRuleTruthTables::resolveSankashtiTruthTable (PHP)."""
        rule = rule or {}
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_moonrise = bool(day1.get("target_at_karmakala", False))
        day2_moonrise = bool(day2.get("target_at_karmakala", False))
        if day1_moonrise and day2_moonrise and day1.get("target_during_observance"):
            return self.mark_sankashti_winner(
                day1, "sankashti_both_moonrise_vyapini_tritiya_yuta_day1"
            )
        if day1_moonrise and day1.get("target_during_observance"):
            return self.mark_sankashti_winner(
                day1, "sankashti_only_day1_moonrise_vyapini"
            )
        if day2_moonrise and day2.get("target_during_observance"):
            return self.mark_sankashti_winner(
                day2, "sankashti_only_day2_moonrise_vyapini"
            )
        # Non-strict: fall back when moonrise vyapini is absent (PHP).
        if not bool(rule.get("strict_karmakala", False)):
            if not day1.get("target_during_observance") and day2.get(
                "target_during_observance"
            ):
                return self.mark_sankashti_winner(
                    day2, "sankashti_neither_moonrise_vyapini_choose_day2"
                )
            if (
                not day1_moonrise
                and not day2_moonrise
                and day1.get("target_at_sunrise")
            ):
                return self.mark_sankashti_winner(
                    day1, "sankashti_no_moonrise_vyapini_sunrise_chaturthi_day1"
                )
            if (
                not day1_moonrise
                and not day2_moonrise
                and day2.get("target_at_sunrise")
            ):
                return self.mark_sankashti_winner(
                    day2, "sankashti_no_moonrise_vyapini_sunrise_chaturthi_day2"
                )
        return None

    def mark_sankashti_winner(
        self, candidate: dict[str, Any], reason: str
    ) -> dict[str, Any]:
        winner = self.mark_special_winner(candidate, reason)
        try:
            is_angarak = datetime.date.fromisoformat(str(winner["date"])).weekday() == 1
        except Exception:
            is_angarak = False
        winner["sankashti_selection"] = {
            "is_angarak_sankashti": is_angarak,
            "special_name": "Angarak Sankashti Chaturthi" if is_angarak else None,
        }
        return winner

    def resolve_narasimha_jayanti_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        """Port of FestivalRuleTruthTables::resolveNarasimhaJayantiTruthTable."""
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_vyapti = float(day1.get("target_window_overlap_seconds", 0.0)) > 0.0 or bool(
            day1.get("target_at_karmakala", False)
        )
        day2_vyapti = float(day2.get("target_window_overlap_seconds", 0.0)) > 0.0 or bool(
            day2.get("target_at_karmakala", False)
        )
        day1_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_sunrise = bool(day2.get("target_at_sunrise", False))
        is_kshaya = (not day1_sunrise) and (not day2_sunrise)

        if is_kshaya:
            if day1_vyapti:
                return self.mark_special_winner(
                    day1, "narasimha_kshaya_accept_pradosha_day1"
                )
            if day2_vyapti:
                return self.mark_special_winner(
                    day2, "narasimha_kshaya_accept_pradosha_day2"
                )
            return self.mark_special_winner(day1, "narasimha_kshaya_fallback_day1")

        # Prefer the sunrise-vyapini Chaturdashi day when it also carries pradosha.
        if day2_vyapti and day2_sunrise:
            return self.mark_special_winner(
                day2, "narasimha_sunrise_chaturdashi_day2"
            )
        if day1_vyapti and day1_sunrise:
            return self.mark_special_winner(
                day1, "narasimha_sunrise_chaturdashi_day1"
            )
        if day1_vyapti and not day2_vyapti:
            return self.mark_special_winner(day1, "narasimha_pradosha_only_day1")
        if day2_vyapti and not day1_vyapti:
            return self.mark_special_winner(day2, "narasimha_pradosha_only_day2")
        if day2_sunrise:
            return self.mark_special_winner(day2, "narasimha_sunrise_fallback_day2")
        if day1_sunrise:
            target_start_jd = float(day1.get("target_interval_start_jd", 0.0) or 0.0)
            day1_sunrise_jd = float(day1.get("sunrise_jd", 0.0) or 0.0)
            if target_start_jd > 0.0 and target_start_jd < (day1_sunrise_jd - 0.25):
                return None
            return self.mark_special_winner(day1, "narasimha_sunrise_fallback_day1")

        return self.mark_special_winner(day2, "narasimha_fallback_day2")

    def resolve_vinayaki_chaturthi_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_full = float(day1.get("target_window_coverage_ratio", 0.0)) >= 0.999
        day2_full = float(day2.get("target_window_coverage_ratio", 0.0)) >= 0.999
        if day1_full and day1.get("target_during_observance"):
            return self.mark_special_winner(day1, "vinayaki_full_madhyahna_day1")
        if day2_full and day2.get("target_during_observance"):
            return self.mark_special_winner(day2, "vinayaki_full_madhyahna_day2")

        day1_overlap = float(day1.get("target_window_overlap_seconds", 0.0))
        day2_overlap = float(day2.get("target_window_overlap_seconds", 0.0))
        if day1_overlap > 0.0 and day2_overlap > 0.0:
            winner = day1 if day1_overlap >= day2_overlap else day2
            return self.mark_special_winner(
                winner,
                "vinayaki_longer_or_equal_madhyahna_day1"
                if winner is day1
                else "vinayaki_longer_madhyahna_day2",
            )
        if day1_overlap > 0.0 and day1.get("target_during_observance"):
            return self.mark_special_winner(day1, "vinayaki_only_day1_madhyahna")
        if day2_overlap > 0.0 and day2.get("target_during_observance"):
            return self.mark_special_winner(day2, "vinayaki_only_day2_madhyahna")

        if bool(day2.get("target_at_sunrise", False)):
            return self.mark_special_winner(
                day2, "vinayaki_neither_madhyahna_sunrise_day2"
            )

        if bool(day1.get("target_at_sunrise", False)):
            return self.mark_special_winner(
                day1, "vinayaki_neither_madhyahna_sunrise_day1"
            )

        return (
            self.mark_special_winner(day1, "vinayaki_fallback_day1")
            if day1.get("target_during_observance")
            else (
                self.mark_special_winner(day2, "vinayaki_fallback_day2")
                if day2.get("target_during_observance")
                else None
            )
        )

    def resolve_madhyahna_purva_tithi_vedha_table(
        self,
        candidates: list[dict[str, Any]],
        vriddhi_preference: str = "first",
        both_days_prefer_navami_yuta: bool = False,
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict) or not isinstance(day2, dict):
            return None

        day1_vyapti = float(day1.get("target_window_overlap_seconds", 0.0)) > 0.0
        day2_vyapti = float(day2.get("target_window_overlap_seconds", 0.0)) > 0.0
        day1_viddha = bool(day1.get("prev_tithi_at_sunrise", False))
        day2_viddha = bool(day2.get("prev_tithi_at_sunrise", False))
        day1_at_sunrise = bool(day1.get("target_at_sunrise", False))
        day2_at_sunrise = bool(day2.get("target_at_sunrise", False))
        day1_shuddha = (
            day1_vyapti
            and not day1_viddha
            and bool(day1.get("target_during_observance", False))
        )
        day2_shuddha = (
            day2_vyapti
            and not day2_viddha
            and bool(day2.get("target_during_observance", False))
        )
        prefer_last = vriddhi_preference == "last"

        if day1_shuddha and day2_shuddha:
            if both_days_prefer_navami_yuta:
                return self.mark_special_winner(
                    day2, "madhyahna_shuddha_navami_yuta_day2"
                )
            return (
                self.mark_special_winner(day2, "madhyahna_shuddha_para_vedha_free_day2")
                if prefer_last
                else self.mark_special_winner(
                    day1, "madhyahna_shuddha_purva_vedha_free_day1"
                )
            )

        day1_present = bool(day1.get("target_during_observance", False))
        day2_present = bool(day2.get("target_during_observance", False))
        if both_days_prefer_navami_yuta and day1_present and day2_present:
            if day1_shuddha and not day2_shuddha:
                return self.mark_special_winner(
                    day1, "madhyahna_shuddha_purva_vedha_free_day1"
                )

            return self.mark_special_winner(day2, "madhyahna_shuddha_navami_yuta_day2")

        if (
            both_days_prefer_navami_yuta
            and day1_at_sunrise
            and not day2_at_sunrise
            and day1_shuddha
            and not day1_viddha
        ):
            return self.mark_special_winner(day1, "madhyahna_shuddha_navami_yuta_day2")

        if prefer_last:
            if day2_shuddha:
                return self.mark_special_winner(
                    day2, "madhyahna_shuddha_para_vedha_free_day2"
                )
            if day1_shuddha:
                return self.mark_special_winner(
                    day1, "madhyahna_shuddha_purva_vedha_free_day1"
                )
        else:
            if day1_shuddha:
                return self.mark_special_winner(
                    day1, "madhyahna_shuddha_purva_vedha_free_day1"
                )
            if day2_shuddha:
                return self.mark_special_winner(
                    day2, "madhyahna_shuddha_para_vedha_free_day2"
                )

        if prefer_last:
            if (
                day2_at_sunrise
                and not day2_viddha
                and day2.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day2, "madhyahna_shuddha_para_yuta_day2"
                )
            if (
                day1_at_sunrise
                and not day1_viddha
                and day1.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day1, "madhyahna_shuddha_purva_yuta_day1"
                )
        else:
            if (
                day2_at_sunrise
                and not day2_viddha
                and day2.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day2, "madhyahna_shuddha_para_yuta_day2"
                )
            if (
                day1_at_sunrise
                and not day1_viddha
                and day1.get("target_during_observance")
            ):
                return self.mark_special_winner(
                    day1, "madhyahna_shuddha_purva_yuta_day1"
                )

        return (
            self.mark_special_winner(day1, "madhyahna_kshaya_accept_prev_vedha_day1")
            if day1.get("target_during_observance")
            else None
        )

    def resolve_purnima_vrat_truth_table(
        self, candidates: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        day1 = candidates[0] if len(candidates) > 0 else None
        day2 = candidates[1] if len(candidates) > 1 else None
        if not isinstance(day1, dict):
            return None

        if not day1.get("target_during_observance"):
            return (
                self.mark_special_winner(day2, "purnima_vrat_only_day2_available")
                if isinstance(day2, dict)
                and day2.get("target_during_observance")
                and not day2.get("rule_rejected")
                else None
            )

        from astrology.panchanga.kala_nirnaya import KalaNirnayaEngine

        sunrise_jd = float(day1.get("sunrise_jd", 0.0))
        contamination_jd = max(
            0.0,
            float(day1.get("target_interval_start_jd", sunrise_jd)) - sunrise_jd,
        )
        threshold_jd = (
            self.PURNIMA_VRAT_CHATURDASHI_THRESHOLD_GHADIS
            * KalaNirnayaEngine.GHATI_IN_MINUTES
            / 1440.0
        )

        if contamination_jd < threshold_jd:
            return self.mark_special_winner(
                day1, "purnima_vrat_chaturdashi_below_18_ghadi_keep_day1"
            )
        if (
            isinstance(day2, dict)
            and day2.get("target_during_observance")
            and not day2.get("rule_rejected")
        ):
            return self.mark_special_winner(
                day2, "purnima_vrat_chaturdashi_at_or_above_18_ghadi_shift_day2"
            )
        return self.mark_special_winner(day1, "purnima_vrat_no_day2_fallback_day1")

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
        if "sun_sign" in rule:
            sun_sign = details.get("Sun_Sign_Index")
            try:
                if int(sun_sign) != int(rule["sun_sign"]):
                    return "rejected_by_sun_sign_constraint"
            except (TypeError, ValueError):
                return "rejected_by_sun_sign_constraint"

        required_sayana_ritu = str(rule.get("require_sayana_ritu", ""))
        if required_sayana_ritu:
            calendar = details.get("Hindu_Calendar") or {}
            ritu = {
                "Spring": "Vasanta",
                "Summer": "Grishma",
                "Monsoon": "Varsha",
                "Autumn": "Sharad",
                "Pre-winter": "Hemanta",
                "Winter": "Shishira",
            }.get(
                str(calendar.get("Sayana_Ritu", "")),
                str(calendar.get("Sayana_Ritu", "")),
            )
            if ritu != required_sayana_ritu:
                return "rejected_by_sayana_ritu_constraint"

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

    def is_deepavali_civil_day_locked(
        self, festival_name: str, rule: dict[str, Any]
    ) -> bool:
        """Deepavali/Chopda/Lakshmi must always use amanta Ashwina aparahna civil day."""
        if bool(rule.get("lock_deepavali_civil_day", False)):
            return True
        locked_names = {
            "Chopda Pujan",
            "Lakshmi Puja (Deepavali)",
            "Lakshmi Puja",
            "Diwali",
            "Deepavali",
        }
        if festival_name in locked_names:
            return True
        for alias in rule.get("aliases") or []:
            if str(alias) in locked_names:
                return True
        return False

    def moon_visible_after_sunset(self, details: dict[str, Any]) -> bool:
        ctx = details.get("Resolution_Context", {}) or {}
        sunset_jd = float(ctx.get("sunset_jd", 0.0))
        panchanga = details.get("Panchanga", {}) or {}
        moonset_jd = self.extract_jd(
            details.get(
                "Moonset_JD",
                details.get("Moonset", panchanga.get("Moonset")),
            )
        )
        return sunset_jd > 0.0 and moonset_jd is not None and sunset_jd < moonset_jd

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
        normalized = ascii_only.lower()
        return {
            "ashwin": "ashvina",
            "ashwina": "ashvina",
        }.get(normalized, normalized)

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
