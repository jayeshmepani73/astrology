import datetime
from typing import Any, Optional


class FestivalFamilyOrchestrator:
    """
    Festival Family Orchestrator - Handles multi-day festival families and celebration logic.
    Ported 1:1 from PHP panchang-core.
    """

    FESTIVAL_FAMILIES = {
        "holi": {
            "name": "Holi Family",
            "sequence": [
                {
                    "name": "Holika Dahan",
                    "offset": 0,
                    "rule_key": "holika_dahan",
                    "time_of_day": "night",
                    "tithi_requirement": "must_be_active",
                },
                {
                    "name": "Holi (Dhuleti)",
                    "offset": 1,
                    "rule_key": "holi",
                    "time_of_day": "day",
                    "tithi_requirement": "next_day",
                },
            ],
            "exception_logic": "holika_dahan_night_priority",
        },
        "diwali": {
            "name": "Diwali Family",
            "sequence": [
                {
                    "name": "Dhanteras",
                    "offset": -2,
                    "rule_key": "dhanteras",
                    "time_of_day": "pradosha",
                },
                {
                    "name": "Naraka Chaturdashi",
                    "offset": -1,
                    "rule_key": "naraka_chaturdashi",
                    "time_of_day": "sunrise",
                },
                {
                    "name": "Diwali / Lakshmi Puja",
                    "offset": 0,
                    "rule_key": "diwali",
                    "time_of_day": "pradosha",
                },
                {
                    "name": "Govardhan Puja",
                    "offset": 1,
                    "rule_key": "govardhan_puja",
                    "time_of_day": "day",
                },
                {
                    "name": "Bhai Dooj",
                    "offset": 2,
                    "rule_key": "bhai_dooj",
                    "time_of_day": "aparahna",
                },
            ],
            "exception_logic": "diwali_sequence",
        },
        "janmashtami": {
            "name": "Janmashtami Family",
            "sequence": [
                {
                    "name": "Krishna Janmashtami",
                    "offset": 0,
                    "rule_key": "janmashtami",
                    "time_of_day": "nishita",
                    "tradition_variants": ["Smarta", "Vaishnava"],
                },
                {
                    "name": "Dahi Handi",
                    "offset": 1,
                    "rule_key": "dahi_handi",
                    "time_of_day": "day",
                },
            ],
            "exception_logic": "janmashtami_tradition_split",
        },
        "navratri": {
            "name": "Navratri Family",
            "sequence": [
                {
                    "name": "Ghatasthapana",
                    "offset": 0,
                    "rule_key": "ghatasthapana",
                    "time_of_day": "madhyahna",
                },
                {
                    "name": "Day 2",
                    "offset": 1,
                    "rule_key": "navratri_day_2",
                    "time_of_day": "day",
                },
                {
                    "name": "Day 3",
                    "offset": 2,
                    "rule_key": "navratri_day_3",
                    "time_of_day": "day",
                },
                {
                    "name": "Day 4",
                    "offset": 3,
                    "rule_key": "navratri_day_4",
                    "time_of_day": "day",
                },
                {
                    "name": "Day 5",
                    "offset": 4,
                    "rule_key": "navratri_day_5",
                    "time_of_day": "day",
                },
                {
                    "name": "Day 6",
                    "offset": 5,
                    "rule_key": "navratri_day_6",
                    "time_of_day": "day",
                },
                {
                    "name": "Durga Ashtami",
                    "offset": 6,
                    "rule_key": "durga_ashtami",
                    "time_of_day": "tithi_transition",
                },
                {
                    "name": "Maha Navami",
                    "offset": 7,
                    "rule_key": "maha_navami",
                    "time_of_day": "tithi_transition",
                },
                {
                    "name": "Vijayadashami",
                    "offset": 8,
                    "rule_key": "vijayadashami",
                    "time_of_day": "aparahna",
                },
            ],
            "exception_logic": "navratri_sequence",
        },
        "pitru_paksha": {
            "name": "Pitru Paksha (Shraddha)",
            # These offsets are display-order metadata only. Executable Mahalaya
            # nirnaya is tithi/Aparahna based in ShannavatiResolver;
            # fixed civil-day offsets are invalid in tithi-vriddhi/kshaya cases.
            "offsets_are_nominal": True,
            "sequence": [
                {
                    "name": "Pratipada Shraddha",
                    "offset": 0,
                    "rule_key": "pitru_pratipada",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Dwitiya Shraddha",
                    "offset": 1,
                    "rule_key": "pitru_dwitiya",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Tritiya Shraddha",
                    "offset": 2,
                    "rule_key": "pitru_tritiya",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Chaturthi Shraddha",
                    "offset": 3,
                    "rule_key": "pitru_chaturthi",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Panchami Shraddha",
                    "offset": 4,
                    "rule_key": "pitru_panchami",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Shashthi Shraddha",
                    "offset": 5,
                    "rule_key": "pitru_shashthi",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Saptami Shraddha",
                    "offset": 6,
                    "rule_key": "pitru_saptami",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Ashtami Shraddha",
                    "offset": 7,
                    "rule_key": "pitru_ashtami",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Navami Shraddha",
                    "offset": 8,
                    "rule_key": "pitru_navami",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Dashami Shraddha",
                    "offset": 9,
                    "rule_key": "pitru_dashami",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Ekadashi Shraddha",
                    "offset": 10,
                    "rule_key": "pitru_ekadashi",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Dwadashi Shraddha",
                    "offset": 11,
                    "rule_key": "pitru_dwadashi",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Trayodashi Shraddha",
                    "offset": 12,
                    "rule_key": "pitru_trayodashi",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Chaturdashi Shraddha",
                    "offset": 13,
                    "rule_key": "pitru_chaturdashi",
                    "time_of_day": "aparahna",
                },
                {
                    "name": "Sarva Pitru Amavasya",
                    "offset": 14,
                    "rule_key": "sarva_pitru_amavasya",
                    "time_of_day": "aparahna",
                },
            ],
            "exception_logic": "pitru_paksha_sequence",
        },
        "chhath": {
            "name": "Chhath Puja",
            "sequence": [
                {
                    "name": "Nahay Khay",
                    "offset": 0,
                    "rule_key": "chhath_day1",
                    "time_of_day": "day",
                },
                {
                    "name": "Kharna",
                    "offset": 1,
                    "rule_key": "chhath_kharna",
                    "time_of_day": "sunset",
                },
                {
                    "name": "Sandhya Arghya",
                    "offset": 2,
                    "rule_key": "chhath_sandhya",
                    "time_of_day": "sunset",
                },
                {
                    "name": "Usha Arghya",
                    "offset": 3,
                    "rule_key": "chhath_usha",
                    "time_of_day": "sunrise",
                },
            ],
            "exception_logic": "chhath_sequence",
        },
    }

    EXCEPTION_LOGIC = {
        "holika_dahan_night_priority": {
            "description": "Holika Dahan must occur on night when Purnima is active, even if Purnima sunrise is next day",
            "logic": "if (purnima_active_night_day1 && purnima_not_active_night_day2) => holika_day1",
        },
        "diwali_sequence": {
            "description": "Diwali family follows strict tithi sequence with pradosh timing",
            "logic": "sequence_based_on_tithi",
        },
        "janmashtami_tradition_split": {
            "description": "Smarta observes on Ashtami sunrise, Vaishnava on Ashtami+Nishita+Rohini",
            "logic": "tradition_based_selection",
        },
        "navratri_sequence": {
            "description": "Navratri shell is Pratipada to Navami with Dashami parana; Vijayadashami uses Dashami-in-Aparahna priority",
            "logic": "pratipada_to_navami_with_dashami_parana",
        },
        "pitru_paksha_sequence": {
            "description": "Mahalaya Ṣaṇṇavati sequence is Bhadrapada Krishna Pratipada through Amavasya; executable selection is tithi/Aparahna based, not fixed-date offsets.",
            "logic": "shannavati_mahalaya_tithi_aparahna",
        },
        "chhath_sequence": {
            "description": "Chhath is 4-day sequence with specific timing for each day",
            "logic": "fixed_sequence",
        },
    }

    def resolve_festival_family(
        self,
        family_name: str,
        base_date: dict[str, Any],
        panchang_data: list[dict[str, Any]],
        tradition: str | None = None,
        region: str | None = None,
    ) -> dict[str, Any] | None:
        tradition = tradition or "Smarta"
        region = region or "North"

        family = self.FESTIVAL_FAMILIES.get(family_name)
        if family is None:
            return None

        exception_logic = self.EXCEPTION_LOGIC[family["exception_logic"]]
        resolved = []

        for event in family["sequence"]:
            offset = int(event["offset"])
            event_date = self.get_panchang_for_offset(panchang_data, offset)
            if event_date is None:
                continue

            event_resolution = self.resolve_single_event(
                event, event_date, panchang_data, tradition, region
            )
            if event_resolution is not None:
                resolved.append(event_resolution)

        resolved = self.apply_exception_logic(
            resolved, family["exception_logic"], panchang_data
        )

        return {
            "family_name": family["name"],
            "family_key": family_name,
            "tradition": tradition,
            "region": region,
            "exception_logic": exception_logic,
            "events": resolved,
            "celebration_summary": self.build_celebration_summary(resolved),
        }

    def resolve_single_event(
        self,
        event: dict[str, Any],
        event_date: dict[str, Any],
        panchang_data: list[dict[str, Any]],
        tradition: str,
        region: str,
    ) -> dict[str, Any] | None:
        rule_key = event["rule_key"]
        time_of_day = event.get("time_of_day", "day")

        rule = self.get_event_rule(rule_key, tradition, region)
        if rule is None:
            return None

        if (
            "tradition_variants" in event
            and tradition not in event["tradition_variants"]
        ):
            rule = self.get_default_rule_for_tradition(rule_key, tradition)

        if rule is None:
            return None

        ctx = event_date.get("Resolution_Context", {})
        tithi = event_date.get("Tithi", {})
        tithi_num = int(tithi.get("index", 0))
        paksha = str(tithi.get("paksha", "Shukla"))

        tithi_matches = self.check_tithi_match(rule, tithi_num, paksha)
        if not tithi_matches:
            return None

        # Resolve date
        sunrise_iso = ctx.get("sunrise_iso", "")
        if sunrise_iso:
            try:
                date_val = datetime.date.fromisoformat(sunrise_iso.split("T")[0])
                date_str = date_val.isoformat()
            except Exception:
                from astrology.runtime_clock import run_now_utc

                date_str = run_now_utc().date().isoformat()
        else:
            from astrology.runtime_clock import run_now_utc

            date_str = run_now_utc().date().isoformat()

        return {
            "event_name": event["name"],
            "rule_key": rule_key,
            "observance_date": date_str,
            "observance_datetime": sunrise_iso,
            "time_of_day": time_of_day,
            "tithi": tithi,
            "paksha": paksha,
            "tradition": tradition,
            "celebration_logic": self.build_event_celebration_logic(
                event, rule, tithi, ctx
            ),
        }

    def apply_exception_logic(
        self,
        events: list[dict[str, Any]],
        exception_logic: str,
        panchang_data: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        if exception_logic == "holika_dahan_night_priority":
            return self.apply_holika_dahan_exception(events, panchang_data)
        if exception_logic == "janmashtami_tradition_split":
            return self.apply_janmashtami_exception(events, panchang_data)
        return events

    def apply_holika_dahan_exception(
        self, events: list[dict[str, Any]], panchang_data: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        holika_index = None
        holi_index = None

        for i, event in enumerate(events):
            if event["event_name"] == "Holika Dahan":
                holika_index = i
            if event["event_name"] == "Holi (Dhuleti)":
                holi_index = i

        if holika_index is None or len(panchang_data) < 2:
            return events

        day1 = panchang_data[0]
        day2 = panchang_data[1]

        if day1 is None or day2 is None:
            return events

        ctx1 = day1.get("Resolution_Context", {})
        ctx2 = day2.get("Resolution_Context", {})

        tithi1 = int(day1.get("Tithi", {}).get("index", 0))
        tithi2 = int(day2.get("Tithi", {}).get("index", 0))
        paksha1 = str(day1.get("Tithi", {}).get("paksha", "Shukla"))

        purnima_night_day1 = self.is_purnima_active_during_night(
            tithi1, tithi2, paksha1, ctx1, ctx2
        )
        purnima_night_day2 = self.is_purnima_active_during_night(
            tithi2, 1, paksha1, ctx2, {}
        )

        if purnima_night_day1 and not purnima_night_day2:
            events[holika_index]["celebration_logic"]["exception_applied"] = True
            events[holika_index]["celebration_logic"]["reason"] = (
                "Purnima active during night of day 1, not day 2"
            )
            events[holika_index]["celebration_logic"]["logic"] = (
                "Holika Dahan forced to night when Purnima is active"
            )

        return events

    def is_purnima_active_during_night(
        self,
        today_tithi: int,
        tomorrow_tithi: int,
        paksha: str,
        ctx_today: dict[str, Any],
        ctx_tomorrow: dict[str, Any],
    ) -> bool:
        if paksha != "Shukla":
            return False

        is_purnima_today = today_tithi == 15
        is_purnima_tomorrow = tomorrow_tithi == 15

        tithi_end_jd = float(ctx_today.get("tithi_end_jd", 0.0))
        sunset_jd = float(ctx_today.get("sunset_jd", 0.0))

        if is_purnima_today and tithi_end_jd > sunset_jd:
            return True

        if is_purnima_tomorrow:
            tithi_start_jd = float(ctx_tomorrow.get("tithi_start_jd", 0.0))
            next_sunset_jd = float(ctx_tomorrow.get("sunset_jd", 0.0))
            if tithi_start_jd < next_sunset_jd:
                return True

        return False

    def apply_janmashtami_exception(
        self, events: list[dict[str, Any]], panchang_data: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        for i, event in enumerate(events):
            if event["event_name"] != "Krishna Janmashtami":
                continue

            tradition = event.get("tradition", "Smarta")
            if tradition == "Vaishnava":
                events[i]["celebration_logic"]["tradition_note"] = (
                    "Vaishnava/ISKCON observes with Rohini preference"
                )
                events[i]["celebration_logic"]["timing"] = (
                    "Nishita during Ashtami with Rohini"
                )
            else:
                events[i]["celebration_logic"]["tradition_note"] = (
                    "Smarta observes on Ashtami sunrise"
                )
                events[i]["celebration_logic"]["timing"] = "Ashtami during sunrise"

        return events

    def build_event_celebration_logic(
        self,
        event: dict[str, Any],
        rule: dict[str, Any],
        tithi: dict[str, Any],
        ctx: dict[str, Any],
    ) -> dict[str, Any]:
        time_of_day = event.get("time_of_day", "day")
        return {
            "time_of_day": time_of_day,
            "tithi_requirement": rule.get("tithi"),
            "paksha_requirement": rule.get("paksha"),
            "karmakala_type": rule.get("karmakala_type", time_of_day),
            "exception_applied": False,
            "reason": None,
        }

    def build_celebration_summary(self, events: list[dict[str, Any]]) -> dict[str, Any]:
        dates = [e["observance_date"] for e in events]
        names = [e["event_name"] for e in events]
        return {
            "total_events": len(events),
            "start_date": min(dates) if dates else None,
            "end_date": max(dates) if dates else None,
            "event_names": names,
            "duration_days": len(set(dates)),
        }

    def get_panchang_for_offset(
        self, panchang_data: list[dict[str, Any]], offset: int
    ) -> dict[str, Any] | None:
        if offset >= 0:
            index = offset
        else:
            index = len(panchang_data) + offset
        if 0 <= index < len(panchang_data):
            return panchang_data[index]
        return None

    def get_event_rule(
        self, rule_key: str, tradition: str, region: str
    ) -> dict[str, Any] | None:
        # Mapped to match PHP behavior
        return None

    def get_default_rule_for_tradition(
        self, rule_key: str, tradition: str
    ) -> dict[str, Any] | None:
        return None

    def check_tithi_match(
        self, rule: dict[str, Any], tithi_num: int, paksha: str
    ) -> bool:
        rule_tithi = rule.get("tithi")
        rule_paksha = rule.get("paksha")

        if rule_tithi is not None and int(rule_tithi) != tithi_num:
            return False

        if rule_paksha is not None and str(rule_paksha) != paksha:
            return False

        return True
