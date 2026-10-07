from __future__ import annotations

import datetime
import re
from collections.abc import Callable
from typing import Any

from astrology.panchanga.festival_rule_engine import FestivalRuleEngine
from astrology.panchanga.shraddha.shannavati_catalog import ShannavatiCatalog
from astrology.panchanga.shraddha.shannavati_category import ShannavatiCategory
from astrology.panchanga.shraddha.shannavati_tradition_profile import (
    ShannavatiTraditionProfile,
)
from astrology.panchanga.shraddha.shraddha_kala_calculator import (
    ShraddhaKalaCalculator,
)


class ShannavatiResolver:
    """Resolve Ṣaṇṇavati Śrāddha memberships for one civil date.

    The resolver intentionally separates the canonical 96-count taxonomy from
    physical yearly manifestations. It does not truncate repeated Vyatipata,
    Vaidhriti, or adhika-masa manifestations to make a Gregorian/lunisolar year
    contain exactly 96 emitted rows.
    """

    def __init__(
        self,
        festival_rule_engine: FestivalRuleEngine,
        shraddha_kala: ShraddhaKalaCalculator | None = None,
    ) -> None:
        self.festival_rule_engine = festival_rule_engine
        self.shraddha_kala = shraddha_kala or ShraddhaKalaCalculator()

    def resolve_for_date(
        self,
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None = None,
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]]
        | None = None,
        profile: ShannavatiTraditionProfile = ShannavatiTraditionProfile.DHARMA_SINDHU,
        resolved_festivals: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        resolved_festivals = resolved_festivals or []
        memberships: list[dict[str, Any]] = []

        amavasya_resolution = self._match_tithi_rule_on_date(
            date,
            today,
            tomorrow,
            yesterday,
            fetch_historical_snapshot,
            {
                "paksha": "Krishna",
                "tithi": 15,
                "karmakala": "aparahna",
                "darsha_amavasya_aparahna_table": True,
            },
            "Shannavati Amavasya",
        )
        if amavasya_resolution is not None:
            month = self._active_month_name(today, prefer_amanta=True)
            month_key = self._normalize_month_name(month)
            if month_key:
                memberships.append(
                    self._membership(
                        membership_id="shannavati.amavasya." + month_key,
                        category=ShannavatiCategory.AMAVASYA,
                        label=f"{month} Amavasya Shraddha",
                        resolution=amavasya_resolution,
                        today=today,
                        profile=profile,
                        extra={
                            "canonical_month": month,
                            "month_kind": "adhika"
                            if bool(
                                (today.get("Hindu_Calendar") or {}).get(
                                    "Is_Adhika", False
                                )
                            )
                            else "nija",
                        },
                    )
                )

        for rule in ShannavatiCatalog.YUGADI_DHARMA_SINDHU:
            resolution = self._match_tithi_rule_on_date(
                date,
                today,
                tomorrow,
                yesterday,
                fetch_historical_snapshot,
                rule,
                str(rule["label"]),
            )
            if resolution is not None:
                memberships.append(
                    self._membership(
                        membership_id=str(rule["id"]),
                        category=ShannavatiCategory.YUGADI,
                        label=str(rule["label"]),
                        resolution=resolution,
                        today=today,
                        profile=profile,
                        extra={"aliases": list(rule.get("aliases") or [])},
                    )
                )

        for rule in ShannavatiCatalog.manvadi_rules(profile):
            rule = {
                **rule,
                "karmakala": "aparahna"
                if (rule.get("paksha") or "Shukla") == "Krishna"
                else "purvahna",
            }
            resolution = self._match_tithi_rule_on_date(
                date,
                today,
                tomorrow,
                yesterday,
                fetch_historical_snapshot,
                rule,
                str(rule.get("label") or "Manvadi Shraddha"),
            )
            if resolution is not None:
                memberships.append(
                    self._membership(
                        membership_id=str(rule["id"]),
                        category=ShannavatiCategory.MANVADI,
                        label=str(rule.get("label") or "Manvadi Shraddha"),
                        resolution=resolution,
                        today=today,
                        profile=profile,
                        extra={"aliases": list(rule.get("aliases") or [])},
                    )
                )

        sankranti_rashi = self._resolved_sankranti_rashi(resolved_festivals)
        if (
            sankranti_rashi is not None
            and sankranti_rashi in ShannavatiCatalog.SANKRANTIS
        ):
            sankranti = ShannavatiCatalog.SANKRANTIS[sankranti_rashi]
            yesterday_ctx = (yesterday or {}).get("Resolution_Context") or {}
            memberships.append(
                {
                    "id": "shannavati.sankranti." + sankranti["key"],
                    "category": ShannavatiCategory.SANKRANTI.value,
                    "label": sankranti["name"] + " Shraddha",
                    "date": date.isoformat(),
                    "source_profile": profile.value,
                    "nimitta": {
                        "type": "solar_sankranti",
                        "rashi_index": sankranti_rashi,
                        "sankranti_jd": (today.get("Resolution_Context") or {}).get(
                            "sankranti_jd", yesterday_ctx.get("sankranti_jd")
                        ),
                    },
                    "shraddha_kala": self._shraddha_kala_payload(today),
                }
            )

        for yoga_rule in (
            {
                "index": ShannavatiCatalog.NITYA_YOGA_WINDOW_INDICES["vyatipata"],
                "name": "Vyatipata",
                "category": ShannavatiCategory.VYATIPATA,
            },
            {
                "index": ShannavatiCatalog.NITYA_YOGA_WINDOW_INDICES["vaidhriti"],
                "name": "Vaidhriti",
                "category": ShannavatiCategory.VAIDHRITI,
            },
        ):
            yoga = self._resolve_yoga_on_date(
                yoga_rule["index"], date, today, tomorrow, yesterday
            )
            if yoga is not None:
                category: ShannavatiCategory = yoga_rule["category"]
                memberships.append(
                    {
                        "id": "shannavati."
                        + category.value
                        + "."
                        + date.isoformat().replace("-", ""),
                        "category": category.value,
                        "label": yoga_rule["name"] + " Shraddha",
                        "date": date.isoformat(),
                        "source_profile": profile.value,
                        "nominal_category_count": ShannavatiCatalog.NOMINAL_COUNTS[
                            category.value
                        ],
                        "nimitta": {
                            "type": "nitya_yoga",
                            "yoga_index": yoga_rule["index"],
                            "yoga_name": yoga_rule["name"],
                            "start_jd": yoga["start_jd"],
                            "end_jd": yoga["end_jd"],
                            "aparahna_overlap_seconds": yoga["today_overlap_seconds"],
                        },
                        "shraddha_kala": self._shraddha_kala_payload(today),
                    }
                )

        for tithi in range(1, 16):
            rule = {
                "id": f"shannavati.mahalaya.{tithi:02d}",
                "label": f"Mahalaya {self._tithi_label(tithi)} Shraddha",
                "month_amanta": "Bhadrapada",
                "month_purnimanta": "Ashvina",
                "paksha": "Krishna",
                "tithi": tithi,
                "karmakala": "aparahna",
            }
            if tithi == 15:
                rule["darsha_amavasya_aparahna_table"] = True
            resolution = self._match_tithi_rule_on_date(
                date,
                today,
                tomorrow,
                yesterday,
                fetch_historical_snapshot,
                rule,
                str(rule["label"]),
            )
            if resolution is not None:
                memberships.append(
                    self._membership(
                        membership_id=str(rule["id"]),
                        category=ShannavatiCategory.MAHALAYA,
                        label=str(rule["label"]),
                        resolution=resolution,
                        today=today,
                        profile=profile,
                        extra={"tithi": tithi},
                    )
                )

        for month_rule in ShannavatiCatalog.ASHTAKA_MONTHS:
            ashtaka_rule = {
                **month_rule,
                "paksha": "Krishna",
                "tithi": 8,
                "karmakala": "aparahna",
            }
            ashtaka_date = None
            for candidate_ashtaka_date in (
                date - datetime.timedelta(days=1),
                date,
                date + datetime.timedelta(days=1),
            ):
                candidate_today = self._snapshot_for_date(
                    candidate_ashtaka_date,
                    date,
                    today,
                    tomorrow,
                    yesterday,
                    fetch_historical_snapshot,
                )
                candidate_tomorrow = self._snapshot_for_date(
                    candidate_ashtaka_date + datetime.timedelta(days=1),
                    date,
                    today,
                    tomorrow,
                    yesterday,
                    fetch_historical_snapshot,
                )
                candidate_yesterday = self._snapshot_for_date(
                    candidate_ashtaka_date - datetime.timedelta(days=1),
                    date,
                    today,
                    tomorrow,
                    yesterday,
                    fetch_historical_snapshot,
                )
                if candidate_today is None or candidate_tomorrow is None:
                    continue
                resolution = self._match_tithi_rule_on_date(
                    candidate_ashtaka_date,
                    candidate_today,
                    candidate_tomorrow,
                    candidate_yesterday,
                    fetch_historical_snapshot,
                    ashtaka_rule,
                    month_rule["name"] + " Ashtaka Shraddha",
                )
                if resolution is not None:
                    if self._has_earlier_ashtaka_anchor(
                        candidate_ashtaka_date,
                        candidate_yesterday,
                        candidate_today,
                        fetch_historical_snapshot,
                        ashtaka_rule,
                        month_rule["name"] + " Ashtaka Shraddha",
                    ):
                        continue
                    ashtaka_date = candidate_ashtaka_date
                    break

            if ashtaka_date is None:
                continue

            delta = None
            role = None
            if ashtaka_date == date + datetime.timedelta(days=1):
                delta = 1
                role = {
                    "category": ShannavatiCategory.PURVEDYU,
                    "suffix": "purvedyu",
                    "label": "Purvedyu",
                }
            elif ashtaka_date == date:
                delta = 0
                role = {
                    "category": ShannavatiCategory.ASHTAKA,
                    "suffix": "ashtaka",
                    "label": "Ashtaka",
                }
            elif ashtaka_date == date - datetime.timedelta(days=1):
                delta = -1
                role = {
                    "category": ShannavatiCategory.ANVASHTAKA,
                    "suffix": "anvashtaka",
                    "label": "Anvashtaka",
                }
            if role is None:
                continue
            role_category: ShannavatiCategory = role["category"]
            memberships.append(
                {
                    "id": f"shannavati.{role['suffix']}.{month_rule['key']}",
                    "category": role_category.value,
                    "label": f"{month_rule['name']} {role['label']} Shraddha",
                    "date": date.isoformat(),
                    "source_profile": profile.value,
                    "anchor_ashtaka_date": ashtaka_date.isoformat(),
                    "nimitta": {
                        "type": "krishna_ashtami_aparahna"
                        if role["suffix"] == "ashtaka"
                        else "relative_to_resolved_ashtaka",
                        "month_amanta": month_rule["month_amanta"],
                        "month_purnimanta": month_rule["month_purnimanta"],
                        "relative_days": -1
                        if delta == 1
                        else (1 if delta == -1 else 0),
                    },
                    "shraddha_kala": self._shraddha_kala_payload(today),
                }
            )

        category_order = {
            key: index for index, key in enumerate(ShannavatiCatalog.NOMINAL_COUNTS)
        }
        memberships.sort(
            key=lambda item: (
                category_order.get(str(item.get("category") or ""), 999),
                str(item.get("id") or ""),
            )
        )
        return {
            "is_shannavati_day": memberships != [],
            "source_profile": profile.value,
            "canonical_nominal_count": ShannavatiCatalog.nominal_count(),
            "canonical_category_counts": dict(ShannavatiCatalog.NOMINAL_COUNTS),
            "membership_count_today": len(memberships),
            "memberships": memberships,
            "counting_note": (
                "96 is the canonical nominal taxonomy; runtime manifestations "
                "are not truncated to 96 physical dates."
            ),
        }

    def _match_tithi_rule_on_date(
        self,
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None,
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]] | None,
        rule: dict[str, Any],
        name: str,
    ) -> dict[str, Any] | None:
        if not self._month_matches(rule, today):
            return None
        karmakala = str(
            rule.get("karmakala")
            or ("aparahna" if rule.get("paksha") == "Krishna" else "purvahna")
        )
        engine_rule: dict[str, Any] = {
            "type": "tithi",
            "resolver": "classical",
            "paksha": str(rule.get("paksha") or "Shukla"),
            "tithi": int(rule.get("tithi") or 0),
            "karmakala_type": karmakala,
            "strict_karmakala": True,
            "vriddhi_preference": "first",
            "kshaya_preference": "merged_host_day",
        }
        if bool(rule.get("darsha_amavasya_aparahna_table", False)):
            engine_rule["darsha_amavasya_aparahna_table"] = True
        resolved = self.festival_rule_engine.resolve_major_festival(
            name, engine_rule, date, today, tomorrow, fetch_historical_snapshot
        )
        if resolved is not None and resolved.get("observance_date") == date.isoformat():
            return resolved
        if yesterday is None:
            return None
        resolved_yesterday = self.festival_rule_engine.resolve_major_festival(
            name,
            engine_rule,
            date - datetime.timedelta(days=1),
            yesterday,
            today,
            fetch_historical_snapshot,
        )
        if (
            resolved_yesterday is not None
            and resolved_yesterday.get("observance_date") == date.isoformat()
        ):
            return resolved_yesterday
        return None

    def _month_matches(self, rule: dict[str, Any], details: dict[str, Any]) -> bool:
        if "month_amanta" not in rule and "month_purnimanta" not in rule:
            return True
        calendar = details.get("Hindu_Calendar") or {}
        calendar_type = str(calendar.get("Calendar_Type") or "amanta").lower()
        if calendar_type == "purnimanta":
            actual = str(
                calendar.get("Month_Purnimanta_En")
                or calendar.get("Month_Purnimanta")
                or ""
            )
            expected = str(
                rule.get("month_purnimanta") or rule.get("month_amanta") or ""
            )
        else:
            actual = str(
                calendar.get("Month_Amanta_En") or calendar.get("Month_Amanta") or ""
            )
            expected = str(
                rule.get("month_amanta") or rule.get("month_purnimanta") or ""
            )
        return self._normalize_month_name(actual) == self._normalize_month_name(
            expected
        )

    def _active_month_name(
        self, details: dict[str, Any], prefer_amanta: bool = False
    ) -> str:
        calendar = details.get("Hindu_Calendar") or {}
        if prefer_amanta:
            return str(
                calendar.get("Month_Amanta_En") or calendar.get("Month_Amanta") or ""
            )
        if str(calendar.get("Calendar_Type") or "amanta").lower() == "purnimanta":
            return str(
                calendar.get("Month_Purnimanta_En")
                or calendar.get("Month_Purnimanta")
                or ""
            )
        return str(
            calendar.get("Month_Amanta_En") or calendar.get("Month_Amanta") or ""
        )

    def _membership(
        self,
        membership_id: str,
        category: ShannavatiCategory,
        label: str,
        resolution: dict[str, Any],
        today: dict[str, Any],
        profile: ShannavatiTraditionProfile,
        extra: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        payload = {
            "id": membership_id,
            "category": category.value,
            "label": label,
            "date": str(resolution.get("observance_date") or ""),
            "source_profile": profile.value,
            "nimitta": {
                "type": "tithi",
                "paksha": resolution.get("paksha"),
                "tithi": resolution.get("required_tithi"),
                "target_start_jd": resolution.get("target_tithi_start_jd"),
                "target_end_jd": resolution.get("target_tithi_end_jd"),
                "karmakala_type": resolution.get("karmakala_type"),
                "winning_overlap_seconds": (resolution.get("decision") or {}).get(
                    "winning_window_overlap_seconds"
                ),
            },
            "shraddha_kala": self._shraddha_kala_payload(today),
        }
        payload.update(extra or {})
        return payload

    def _shraddha_kala_payload(self, details: dict[str, Any]) -> dict[str, Any]:
        return {
            "kutapa": {
                "name": "Kutapa (muhurta 8)",
                **self.shraddha_kala.kutapa(details),
            },
            "rauhina": {
                "name": "Rauhina (muhurta 9)",
                **self.shraddha_kala.rauhina(details),
            },
            "aparahna": {
                "name": "Aparāhna (muhurtas 10–12)",
                **self.shraddha_kala.aparahna(details),
            },
            "kutapa_to_aparahna_end": {
                "name": "Shraddha span (muhurtas 8–12)",
                **self.shraddha_kala.shraddha_muhurta_panchaka(details),
            },
        }

    def _resolve_yoga_on_date(
        self,
        target_index: int,
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        today_aparahna = self.shraddha_kala.aparahna(today)
        yesterday_aparahna = (
            self.shraddha_kala.aparahna(yesterday) if yesterday is not None else None
        )
        tomorrow_aparahna = self.shraddha_kala.aparahna(tomorrow)
        for window in today.get("Yoga_Windows") or []:
            if int(window.get("index", -1)) != target_index:
                continue
            start = float(window.get("start_jd") or 0.0)
            end = float(window.get("end_jd") or 0.0)
            if end <= start:
                continue
            today_overlap = self._overlap_seconds(start, end, today_aparahna)
            if today_overlap <= 0.0:
                continue
            yesterday_overlap = (
                0.0
                if yesterday_aparahna is None
                else self._overlap_seconds(start, end, yesterday_aparahna)
            )
            tomorrow_overlap = self._overlap_seconds(start, end, tomorrow_aparahna)
            if yesterday_overlap >= today_overlap - 1e-6:
                continue
            if tomorrow_overlap > today_overlap + 1e-6:
                continue
            return {
                "start_jd": start,
                "end_jd": end,
                "today_overlap_seconds": today_overlap,
            }
        return None

    def _has_earlier_ashtaka_anchor(
        self,
        candidate_date: datetime.date,
        candidate_yesterday: dict[str, Any] | None,
        candidate_today: dict[str, Any],
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]] | None,
        rule: dict[str, Any],
        name: str,
    ) -> bool:
        if candidate_yesterday is None or fetch_historical_snapshot is None:
            return False
        previous_date = candidate_date - datetime.timedelta(days=1)
        previous_previous = fetch_historical_snapshot(
            previous_date - datetime.timedelta(days=1)
        )
        if not isinstance(previous_previous, dict) or not previous_previous:
            return False
        previous_resolution = self._match_tithi_rule_on_date(
            previous_date,
            candidate_yesterday,
            candidate_today,
            previous_previous,
            fetch_historical_snapshot,
            rule,
            name,
        )
        return (
            previous_resolution is not None
            and previous_resolution.get("observance_date") == previous_date.isoformat()
        )

    @staticmethod
    def _overlap_seconds(start: float, end: float, window: dict[str, float]) -> float:
        return max(
            0.0, (min(end, window["end_jd"]) - max(start, window["start_jd"])) * 86400.0
        )

    @staticmethod
    def _resolved_sankranti_rashi(festivals: list[dict[str, Any]]) -> int | None:
        for festival in festivals:
            basis = festival.get("calculation_basis") or {}
            if basis.get("type") != "solar_sankranti":
                continue
            rashi = basis.get("solar_rashi") or {}
            if "index" in rashi:
                try:
                    index = int(rashi["index"])
                except (TypeError, ValueError):
                    continue
                if index in ShannavatiCatalog.SANKRANTIS:
                    return index
        return None

    def _snapshot_for_date(
        self,
        target: datetime.date,
        date: datetime.date,
        today: dict[str, Any],
        tomorrow: dict[str, Any],
        yesterday: dict[str, Any] | None,
        fetch_historical_snapshot: Callable[[datetime.date], dict[str, Any]] | None,
    ) -> dict[str, Any] | None:
        if target == date:
            return today
        if target == date + datetime.timedelta(days=1):
            return tomorrow
        if target == date - datetime.timedelta(days=1):
            return yesterday
        if fetch_historical_snapshot is None:
            return None
        snapshot = fetch_historical_snapshot(target)
        return snapshot if isinstance(snapshot, dict) else None

    @staticmethod
    def _tithi_label(tithi: int) -> str:
        return {
            1: "Pratipada",
            2: "Dwitiya",
            3: "Tritiya",
            4: "Chaturthi",
            5: "Panchami",
            6: "Shashthi",
            7: "Saptami",
            8: "Ashtami",
            9: "Navami",
            10: "Dashami",
            11: "Ekadashi",
            12: "Dwadashi",
            13: "Trayodashi",
            14: "Chaturdashi",
            15: "Amavasya",
        }.get(tithi, f"Tithi {tithi}")

    @staticmethod
    def _normalize_month_name(month: str) -> str:
        month = (month or "").strip()
        if not month:
            return ""
        month = re.sub(r"\s*\(.*?\)\s*", "", month)
        replacements = {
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
        for src, dest in replacements.items():
            month = month.replace(src, dest)
        normalized = re.sub(r"[^A-Za-z]", "", month).lower()
        return {"ashwin": "ashvina", "ashwina": "ashvina"}.get(normalized, normalized)
