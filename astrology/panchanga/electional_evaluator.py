from typing import Any

from astrology.constants import SECONDS_PER_HOUR
from astrology.enums import Nakshatra, Rasi, Tithi, Vara


class ElectionalEvaluator:
    """
    Electional Astrology (Muhurta) evaluator.
    Ported 1:1 from PHP panchang-core.
    """

    PANCHAKA_TYPES = {
        1: {"name": "Mrityu", "english": "Death", "severity": "critical"},
        2: {"name": "Agni", "english": "Fire", "severity": "high"},
        3: {"name": "Rahita", "english": "Auspicious", "severity": "none"},
        4: {"name": "Raja", "english": "King", "severity": "medium"},
        5: {"name": "Rahita", "english": "Auspicious", "severity": "none"},
        6: {"name": "Chora", "english": "Thief", "severity": "high"},
        7: {"name": "Rahita", "english": "Auspicious", "severity": "none"},
        8: {"name": "Roga", "english": "Disease", "severity": "high"},
        9: {"name": "Rahita", "english": "Auspicious", "severity": "none"},
        0: {"name": "Rahita", "english": "Auspicious", "severity": "none"},
    }

    VISHA_GHATI_CONSTANTS = {
        1: 50,
        2: 4,
        3: 30,
        4: 40,
        5: 14,
        6: 21,
        7: 30,
        8: 20,
        9: 32,
        10: 30,
        11: 20,
        12: 1,
        13: 21,
        14: 20,
        15: 14,
        16: 14,
        17: 10,
        18: 14,
        19: 20,
        20: 20,
        21: 20,
        22: 10,
        23: 10,
        24: 18,
        25: 16,
        26: 30,
        27: 30,
    }

    DAGDHA_TITHI_MAP = {
        0: [12, 17, 22],
        1: [7, 27],
        2: [2, 25],
        3: [10, 15, 20],
        4: [5, 23],
        5: [1, 26],
        6: [11, 16, 21],
        7: [6, 28],
        8: [3, 24],
        9: [9, 14, 19],
        10: [4, 29],
        11: [8, 13, 18, 30],
    }

    DAGDHA_YOGA_MAP = {
        0: [12],
        1: [11],
        2: [5],
        3: [3],
        4: [6],
        5: [8],
        6: [9],
    }

    BHADRA_ABODES = {
        "earth": [3, 4, 10, 11],
        "heaven": [0, 1, 2, 9],
        "underworld": [5, 6, 7, 8],
    }

    @staticmethod
    def calculate_transit_moorthy(nakshatra_name: str) -> dict[str, Any]:
        normalized = "".join(str(nakshatra_name).strip().lower().split())
        nakshatra_number = 1
        for case in Nakshatra:
            if "".join(case.get_name().lower().split()) == normalized:
                nakshatra_number = case.value + 1
                break
        moorthy_idx = nakshatra_number % 4
        moorthy_key = {1: "Suvarna", 2: "Rajata", 3: "Tamra"}.get(moorthy_idx, "Lauha")
        quality_key = {1: "Excellent", 2: "Good", 3: "Mixed"}.get(
            moorthy_idx, "Challenging"
        )
        return {
            "moorthy": moorthy_key,
            "quality": quality_key,
            "score": {1: 4, 2: 3, 3: 2}.get(moorthy_idx, 1),
        }

    @classmethod
    def calculate_panchaka_dosha(
        cls, tithi_num: int, vara_num: int, nak_num: int, lagna_num: int
    ) -> dict[str, Any]:
        t_num = int(tithi_num)
        v_num = int(vara_num) + 1
        n_num = int(nak_num)
        l_num = int(lagna_num)
        total = t_num + v_num + n_num + l_num
        remainder = total % 9
        info = cls.PANCHAKA_TYPES[remainder]
        has_dosha = remainder in [1, 2, 4, 6, 8]
        description = (
            f"{info['name']} - {'Inauspicious' if has_dosha else 'Auspicious'}"
        )
        return {
            "source": "Muhurta Chintamani / Brihat Samhita",
            "tithi": t_num,
            "tithi_name": Tithi(cls._normalize_tithi(t_num)).get_name(),
            "tithi_number_base": 1,
            "vara": v_num,
            "vara_name": Vara(vara_num % 7).get_name(),
            "vara_number_base": 1,
            "nakshatra": n_num,
            "nakshatra_name": Nakshatra((n_num - 1) % 27).get_name(),
            "nakshatra_number_base": 1,
            "lagna": l_num,
            "lagna_name": Rasi((l_num - 1) % 12).get_name(),
            "lagna_number_base": 1,
            "sum": total,
            "remainder": remainder,
            "panchaka_name": info["name"],
            "panchaka_english": info["english"],
            "severity": info["severity"],
            "has_dosha": has_dosha,
            "is_panchaka_rahita": not has_dosha,
            "description": description,
        }

    @classmethod
    def calculate_dagdha_tithi(
        cls, tithi_num: int, moon_sign_idx: int
    ) -> dict[str, Any]:
        dagdha = cls.DAGDHA_TITHI_MAP.get(int(moon_sign_idx), [])
        is_dagdha = int(tithi_num) in dagdha
        return {
            "source": "Muhurta Chintamani",
            "tithi_number": int(tithi_num),
            "tithi_name": Tithi(cls._normalize_tithi(tithi_num)).get_name(),
            "tithi_number_base": 1,
            "moon_sign_idx": int(moon_sign_idx),
            "moon_sign_index_base": 0,
            "moon_sign_number": int(moon_sign_idx) + 1,
            "moon_sign_number_base": 1,
            "moon_sign_name": Rasi(int(moon_sign_idx)).get_name(),
            "dagdha_tithis_for_sign": dagdha,
            "dagdha_tithi_names_for_sign": [
                Tithi(cls._normalize_tithi(idx)).get_name() for idx in dagdha
            ],
            "is_dagdha": is_dagdha,
            "has_dosha": is_dagdha,
            "severity": "high" if is_dagdha else "none",
            "description": "Dagdha Tithi - Inauspicious"
            if is_dagdha
            else "Not Dagdha Tithi",
        }

    @classmethod
    def calculate_dagdha_yoga(cls, vara_num: int, tithi_num: int) -> dict[str, Any]:
        targets = cls.DAGDHA_YOGA_MAP.get(int(vara_num), [])
        is_dagdha = int(tithi_num) in targets
        return {
            "source": "Classical Muhurta texts",
            "vara_number": int(vara_num),
            "vara_name": Vara(vara_num).get_name(),
            "vara_index_base": 0,
            "vara_sequence_number": int(vara_num) + 1,
            "vara_sequence_number_base": 1,
            "tithi_number": int(tithi_num),
            "tithi_name": Tithi(cls._normalize_tithi(tithi_num)).get_name(),
            "tithi_number_base": 1,
            "dagdha_tithis_for_vara": targets,
            "dagdha_tithi_names_for_vara": [
                Tithi(cls._normalize_tithi(idx)).get_name() for idx in targets
            ],
            "is_dagdha": is_dagdha,
            "has_dosha": is_dagdha,
            "severity": "high" if is_dagdha else "none",
            "description": "Dagdha Yoga - Inauspicious"
            if is_dagdha
            else "Not Dagdha Yoga",
        }

    @classmethod
    def calculate_vara_tithi_doshas(
        cls, vara_num: int, tithi_num: int
    ) -> dict[str, Any]:
        normalized_tithi = cls._normalize_tithi(tithi_num)
        definitions = {
            "mrityu": {"label": "Mrityu", "english": "Death", "severity": "critical"},
            "dagdha": {"label": "Burnt", "english": "Burnt", "severity": "high"},
            "visha": {"label": "Poison", "english": "Poison", "severity": "high"},
            "hutashana": {"label": "Fire", "english": "Fire", "severity": "high"},
            "krakacha": {"label": "Saw", "english": "Saw", "severity": "critical"},
            "samvarta": {
                "label": "Dissolution",
                "english": "Dissolution",
                "severity": "critical",
            },
        }
        results: dict[str, Any] = {}
        active: list[dict[str, Any]] = []
        for key, definition in definitions.items():
            rule_tithis = cls.VARA_TITHI_YOGAS.get(key, {}).get(int(vara_num), [])
            is_present = normalized_tithi in rule_tithis
            payload = {
                "dosha_key": key,
                "dosha_name": definition["label"],
                "dosha_english": definition["english"],
                "vara_number": int(vara_num),
                "vara_name": Vara(vara_num).get_name(),
                "tithi_number": normalized_tithi,
                "tithi_name": Tithi(normalized_tithi).get_name(),
                "matching_tithis_for_vara": rule_tithis,
                "is_present": is_present,
                "has_dosha": is_present,
                "severity": definition["severity"] if is_present else "none",
                "source": "Muhurta Chintamani",
                "description": f"{definition['label']} - {'Inauspicious' if is_present else 'Not applicable'}",
            }
            results[key] = payload
            if is_present:
                active.append(payload)
        return {
            "tithi_number": normalized_tithi,
            "tithi_name": Tithi(normalized_tithi).get_name(),
            "vara_number": int(vara_num),
            "vara_name": Vara(vara_num).get_name(),
            "active_count": len(active),
            "active_keys": [item["dosha_key"] for item in active],
            "has_any_dosha": bool(active),
            "active": active,
            "all": results,
        }

    @staticmethod
    def calculate_nitya_yoga_observations(
        yoga_index: int, yoga_name: str
    ) -> dict[str, Any]:
        prohibited_for_marriage = [1, 6, 9, 10, 13, 15, 17, 19, 27]
        kranti_dosha = [17, 27]
        is_prohibited = yoga_index in prohibited_for_marriage
        is_kranti_dosha = yoga_index in kranti_dosha
        if is_kranti_dosha:
            description = "Kranti Dosha (Vyatipata/Vaidhriti)"
        elif is_prohibited:
            description = "Traditionally prohibited Nitya Yoga"
        else:
            description = "No special Nitya Yoga dosha"
        return {
            "yoga_index": int(yoga_index),
            "yoga_name": str(yoga_name),
            "is_marriage_prohibited": is_prohibited,
            "is_kranti_dosha": is_kranti_dosha,
            "avoidance_scope": "entire_yoga"
            if is_kranti_dosha
            else ("marriage_and_major_rites" if is_prohibited else "none"),
            "severity": "critical"
            if is_kranti_dosha
            else ("high" if is_prohibited else "none"),
            "source": "Muhurta Chintamani / Drik Panchang prohibited Nitya Yoga list",
            "description": description,
        }

    @classmethod
    def calculate_bhadra(cls, moon_sign_idx: int) -> dict[str, Any]:
        abode_type = "unknown"
        if moon_sign_idx in cls.BHADRA_ABODES["earth"]:
            abode_type = "Earth"
        elif moon_sign_idx in cls.BHADRA_ABODES["heaven"]:
            abode_type = "Heaven"
        elif moon_sign_idx in cls.BHADRA_ABODES["underworld"]:
            abode_type = "Underworld"
        return {"abode_name": abode_type, "is_auspicious": abode_type != "Earth"}

    @classmethod
    def calculate_rikta_tithi(cls, tithi_num: int, is_krishna: bool) -> dict[str, Any]:
        phase = ((tithi_num - 1) % 15) + 1
        is_rikta = phase in [4, 9, 14]
        return {
            "source": "Muhurta Chintamani / Gargiya Jyotisha",
            "tithi_number": int(tithi_num),
            "tithi_name": Tithi(cls._normalize_tithi(tithi_num)).get_name(),
            "tithi_number_base": 1,
            "is_krishna_paksha": bool(is_krishna),
            "paksha_name": "Dark Half (waning)"
            if is_krishna
            else "Bright Half (waxing)",
            "is_rikta": is_rikta,
            "is_special_avoid": False,
            "has_dosha": is_rikta,
            "severity": "high" if is_rikta else "none",
            "description": "Rikta Tithi - Inauspicious"
            if is_rikta
            else "Not Rikta Tithi",
        }

    @staticmethod
    def calculate_varjyam(nak_num: int) -> dict[str, Any]:
        visha = ElectionalEvaluator.VISHA_GHATI_CONSTANTS.get(nak_num, 0)
        has_dosha = visha > 0
        return {
            "nakshatra_name": Nakshatra((nak_num - 1) % 27).get_name(),
            "has_dosha": has_dosha,
            "severity": "high" if has_dosha else "none",
        }

    @staticmethod
    def calculate_abhijit_cancellation(
        sunrise: float, sunset: float, vara_num: int, current_time: float
    ) -> dict[str, Any]:
        day_duration_seconds = (sunset - sunrise) * SECONDS_PER_HOUR
        muhurta_duration_seconds = day_duration_seconds / 15.0
        abhijit_start = sunrise + (7 * muhurta_duration_seconds / 3600.0)
        abhijit_end = abhijit_start + (muhurta_duration_seconds / 3600.0)
        is_in_abhijit = current_time >= abhijit_start and current_time < abhijit_end
        is_wednesday = Vara(vara_num) == Vara.Wednesday
        has_cancellation_power = is_in_abhijit and not is_wednesday
        note = (
            "Abhijit Muhurta - High Dosha Cancellation Power"
            if has_cancellation_power
            else (
                "Abhijit power cancelled (Wednesday)"
                if is_in_abhijit
                else "Not in Abhijit Muhurta"
            )
        )
        return {
            "source": "Muhurta Chintamani / Muhurta Martanda",
            "sunrise": sunrise,
            "sunset": sunset,
            "vara_number": int(vara_num),
            "vara_name": Vara(vara_num).get_name(),
            "current_time": current_time,
            "abhijit_start": abhijit_start,
            "abhijit_end": abhijit_end,
            "abhijit_duration_minutes": muhurta_duration_seconds / 60.0,
            "muhurta_number": "8th of 15 (Abhijit)",
            "is_in_abhijit": is_in_abhijit,
            "is_wednesday": is_wednesday,
            "has_cancellation_power": has_cancellation_power,
            "cancellation_note": note,
            "cancellable_doshas": {
                "rikta_tithi": True,
                "nakshatra_dosha": True,
                "yoga_dosha": True,
                "karana_dosha": True,
                "minor_graha_dosha": True,
                "varjyam": False,
                "grahan": False,
            },
            "description": note,
        }

    @staticmethod
    def generate_rejection_report(evaluation_results: dict[str, Any]) -> dict[str, Any]:
        rejections = []
        high_severity = []
        for factor, result in evaluation_results.items():
            if not isinstance(result, dict) or result.get("has_dosha") is not True:
                continue
            rejection = {
                "dosha_name": factor,
                "severity": result.get("severity", "medium"),
                "source": "Rule engine",
                "description": result.get("description", "Inauspicious combination"),
                "cancellation_possible": False,
                "cancellation_method": None,
            }
            rejections.append(rejection)
            if rejection["severity"] in ("high", "critical"):
                high_severity.append(rejection)
        verdict = "rejected_but_can_try_remedies" if rejections else "accepted"
        return {
            "source": "Transit-only evaluation",
            "overall_verdict": "Rejected but remedies can be tried"
            if verdict != "accepted"
            else "Accepted",
            "confidence_level": "low",
            "rejection_count": len(rejections),
            "warning_count": 0,
            "acceptance_count": 1 if not rejections else 0,
            "critical_rejections": [],
            "high_severity_rejections": high_severity,
            "medium_severity_warnings": [],
            "low_severity_acceptances": [],
            "detailed_rejections": rejections,
            "detailed_warnings": [],
            "detailed_acceptances": [],
            "remedies_available": False,
            "recommendation": (
                "Muhurta is auspicious. Proceed with confidence."
                if verdict == "accepted"
                else "Muhurta has significant doshas. Remedies may help but alternative preferred."
            ),
        }

    @staticmethod
    def _normalize_tithi(n: int) -> int:
        r = n % 30
        return 30 if r == 0 else r

    VARA_TITHI_YOGAS = {
        "mrityu": {
            0: [1, 6, 11],
            2: [1, 6, 11],
            1: [2, 7, 12],
            5: [2, 7, 12],
            3: [3, 8, 13],
            4: [4, 9, 14],
            6: [5, 10, 15],
        },
        "dagdha": {
            0: [12],
            1: [11],
            2: [5],
            3: [3],
            4: [6],
            5: [8],
            6: [9],
        },
        "visha": {
            0: [4],
            1: [6],
            2: [7],
            3: [2],
            4: [8],
            5: [9],
        },
        "hutashana": {
            0: [12],
            1: [6],
            2: [7],
            3: [8],
            4: [9],
            5: [10],
            6: [11],
        },
        "krakacha": {
            0: [12],
            1: [11],
            2: [10],
            3: [9],
            4: [8],
            5: [7],
            6: [6],
        },
        "samvarta": {
            0: [7],
            3: [1],
        },
    }
