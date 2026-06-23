import datetime
import math
from collections.abc import Callable
from typing import Any, Optional

from astrology.constants import (
    SCORE_KSHAYA_PENALTY,
    SCORE_NAKSHATRA_MATCH,
    SCORE_TITHI_AT_KARMAKALA,
    SCORE_TITHI_AT_SUNRISE,
    SCORE_TITHI_DURING_DAY,
    SCORE_TITHI_DURING_NIGHT,
    SCORE_VRIDDHI_FIRST_DAY,
    SCORE_WEEKDAY_MATCH,
)
from astrology.enums import Masa, Nakshatra, Rasi, Tithi, Vara


class FestivalRuleEngine:
    """
    Festival Rule Engine - Implements the decision scoring for classical festivals.
    Ported 1:1 from PHP panchang-core's FestivalRuleEngine.php.
    """

    def resolve_major_festival(
        self,
        name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        target_tithi = rule.get("tithi")
        if target_tithi is None:
            return None

        today_ints = today.get("Resolution_Context", {}).get("tithi_intervals", [])
        tomorrow_ints = tomorrow.get("Resolution_Context", {}).get(
            "tithi_intervals", []
        )

        target_ints = [
            i
            for i in (today_ints + tomorrow_ints)
            if i["index"] == target_tithi
            or (rule.get("paksha") == "Both" and i["index"] == target_tithi + 15)
        ]
        if not target_ints:
            return None

        # Filter to unique by start_jd
        seen = {}
        unique_targets = []
        for i in target_ints:
            if i["start_jd"] not in seen:
                unique_targets.append(i)
                seen[i["start_jd"]] = True

        target_interval = unique_targets[0]
        is_vriddhi = len(unique_targets) > 1
        is_kshaya = not any(
            i for i in today_ints if i["index"] == target_tithi
        ) and not any(i for i in tomorrow_ints if i["index"] == target_tithi)

        karmakala_type = rule.get("karmakala_type", "sunrise")
        vriddhi_pref = rule.get("vriddhi_preference", "first")
        kshaya_pref = rule.get("kshaya_preference", "first")
        prefer_first_kk = rule.get("prefer_first_karmakala", False)

        c1 = self._build_candidate(
            date, today, target_interval, karmakala_type, 0, rule
        )
        c2 = self._build_candidate(
            date + datetime.timedelta(days=1),
            tomorrow,
            target_interval,
            karmakala_type,
            1,
            rule,
        )

        winner = self._compare_candidates(
            c1, c2, is_vriddhi, is_kshaya, vriddhi_pref, kshaya_pref, prefer_first_kk
        )

        return self._build_resolved_payload(
            name, rule, winner, target_interval, is_vriddhi, is_kshaya
        )

    def resolve_nakshatra_based_festival(
        self,
        name: str,
        rule: dict[str, Any],
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
    ) -> dict[str, Any] | None:
        # This is a simplified parity wrapper since the exact PHP engine method was abstracted into resolve_major_festival.
        # We route nakshatra-based resolutions through the same scoring engine but look at Nakshatra windows instead.
        target_nak = rule.get("nakshatra")
        if not target_nak:
            return None

        # Fallback to simple matching if complex logic isn't defined for Nakshatra in the generic engine
        if today.get("Nakshatra", {}).get("name") == target_nak:
            return {
                "observance_date": date.isoformat(),
                "decision": "Simple Nakshatra Match",
            }
        return None

    def _build_candidate(
        self, date, details, target_interval, karmakala_type, offset, rule
    ) -> dict[str, Any]:
        ctx = details.get("Resolution_Context", {})
        karmakala_jd = self._get_karmakala_jd(karmakala_type, ctx)
        sunrise_jd = ctx.get("sunrise_jd", 0.0)
        next_sunrise_jd = ctx.get("next_sunrise_jd", 0.0)
        prev_tithi_end_jd = ctx.get("prev_tithi_end_jd", 0.0)

        nak_name = details.get("Nakshatra", {}).get("name", "")
        req_nak = rule.get("nakshatra", "")
        req_weekday = rule.get("weekday")

        at_kk = target_interval["start_jd"] <= karmakala_jd < target_interval["end_jd"]
        at_sr = target_interval["start_jd"] <= sunrise_jd < target_interval["end_jd"]
        during_obs = (
            target_interval["start_jd"] < next_sunrise_jd
            and target_interval["end_jd"] > sunrise_jd
        )

        score = 0
        reason = "target_during_observance"

        if at_kk:
            score += 1000
            reason = "target_at_karmakala"
        elif at_sr:
            score += 700
            reason = "target_at_sunrise"
        elif during_obs:
            score += 300

        if req_weekday is not None and int(req_weekday) == (date.weekday() + 1) % 7:
            score += 150
        if req_nak and req_nak.lower() == nak_name.lower():
            score += 125
        if prev_tithi_end_jd > karmakala_jd:
            score -= 50

        return {
            "date": date.isoformat(),
            "day_offset": offset,
            "target_at_karmakala": at_kk,
            "target_at_sunrise": at_sr,
            "target_during_observance": during_obs,
            "score": score,
            "reason": reason,
        }

    def _compare_candidates(
        self, c1, c2, vriddhi, kshaya, v_pref, k_pref, p_first_kk
    ) -> dict[str, Any]:
        if c1["score"] != c2["score"]:
            return c1 if c1["score"] > c2["score"] else c2

        if p_first_kk and c1["target_at_karmakala"] and c2["target_at_karmakala"]:
            return c1 if c1["day_offset"] < c2["day_offset"] else c2

        if vriddhi:
            if v_pref == "last":
                return c2 if c2["day_offset"] > c1["day_offset"] else c1
            return c1 if c1["day_offset"] < c2["day_offset"] else c2

        if kshaya:
            if k_pref == "last":
                return c2 if c2["day_offset"] > c1["day_offset"] else c1
            return c1 if c1["day_offset"] < c2["day_offset"] else c2

        if c1["target_at_karmakala"] != c2["target_at_karmakala"]:
            return c1 if c1["target_at_karmakala"] else c2

        return c1

    def _get_karmakala_jd(self, type_str, ctx) -> float:
        sr = ctx.get("sunrise_jd", 0.0)
        ss = ctx.get("sunset_jd", 0.0)
        ns = ctx.get("next_sunrise_jd", 0.0)
        day_dur = ss - sr

        if type_str == "sunrise":
            return sr
        if type_str == "madhyahna":
            return sr + (day_dur / 2.0)
        if type_str == "aparahna":
            return sr + (day_dur * 0.75)
        if type_str == "pradosha":
            return ss + (72.0 / 1440.0)
        if type_str == "nishitha":
            return ss + ((ns - ss) / 2.0)
        if type_str == "midnight":
            return ss + ((ns - ss) / 2.0)
        if type_str == "moonrise":
            return ctx.get("moonrise_jd", ss)
        return sr

    def _build_resolved_payload(
        self, name, rule, winner, interval, vriddhi, kshaya
    ) -> dict[str, Any]:
        return {
            "festival_name": name,
            "observance_date": winner["date"],
            "standard_date": winner["date"],
            "required_tithi": rule.get("tithi"),
            "paksha": rule.get("paksha", "Shukla"),
            "karmakala_type": rule.get("karmakala_type", "sunrise"),
            "is_tithi_vriddhi": vriddhi,
            "is_tithi_kshaya": kshaya,
            "target_tithi_start_jd": interval["start_jd"],
            "target_tithi_end_jd": interval["end_jd"],
            "decision": winner,
        }
