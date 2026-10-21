import datetime
import json
import os
import unittest
from pathlib import Path

os.environ.setdefault("JME_RUNTIME_ENGINE", "JPL")
os.environ.setdefault(
    "JME_KERNEL_PATH",
    str(
        __import__("pathlib").Path(__file__).resolve().parents[1] / "data" / "de440.bsp"
    ),
)

from astrology.enums import Muhurta
from astrology.panchanga.festival_rule_engine import FestivalRuleEngine
from astrology.panchanga.festival_rules import FESTIVALS
from astrology.panchanga.muhurta.daily_periods_calculator import DailyPeriodsCalculator
from astrology.panchanga.output_generator import OutputGeneratorService
from astrology.panchanga.panchang_service import PanchangService
from astrology.panchanga.vrata.ekadashi_parana_calculator import (
    EkadashiParanaCalculator,
)
from astronomy import jme_compat as jme
from astronomy.eclipse_service import EclipseService

LATITUDE = 23.2472446
LONGITUDE = 69.668339
TIMEZONE = "Asia/Kolkata"
ELEVATION = 0.0
ROOT = Path(__file__).resolve().parents[1]
PHP_REFERENCE_DIR = (
    ROOT.parent / "panchang-core" / "scripts" / "output" / "amanta" / "en"
)


class PanchangModuleSyncTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panchang = PanchangService(jme)
        cls.eclipses = EclipseService(jme)
        cls.generator = OutputGeneratorService(cls.panchang, cls.eclipses)

    def test_solar_cardinal_points_match_published_2026_instants(self):
        published = {
            0.0: datetime.datetime(2026, 3, 20, 14, 46, tzinfo=datetime.UTC),
            90.0: datetime.datetime(2026, 6, 21, 8, 24, tzinfo=datetime.UTC),
            180.0: datetime.datetime(2026, 9, 23, 0, 5, tzinfo=datetime.UTC),
            270.0: datetime.datetime(2026, 12, 21, 20, 50, tzinfo=datetime.UTC),
        }
        for target, instant in published.items():
            published_jd = instant.timestamp() / 86400.0 + 2440587.5

            def offset(jd, target=target):
                lon = jme.calc_ut(jd, jme.SUN)[0][0]
                return (lon - target + 540.0) % 360.0 - 180.0

            lo, hi = published_jd - 0.5, published_jd + 0.5
            self.assertLess(offset(lo), 0.0)
            self.assertGreater(offset(hi), 0.0)
            for _ in range(60):
                mid = (lo + hi) / 2.0
                if offset(mid) < 0.0:
                    lo = mid
                else:
                    hi = mid
            crossing = (lo - 2440587.5) * 86400.0
            self.assertLess(abs(crossing - instant.timestamp()), 60.0, instant)

    def test_mula_varjyam_windows_at_twenty_and_fifty_six_ghatis(self):
        def windows(day):
            details = self.panchang.get_day_details(
                datetime.date(2026, 10, day), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
            )
            return details["Varjyam"]["windows"]

        sixteenth = windows(16)
        self.assertEqual(len(sixteenth), 1)
        self.assertEqual(sixteenth[0]["offset_ghati"], 20)
        self.assertEqual(sixteenth[0]["varjyam_start_iso"], "16/10/2026 03:45:40 PM")
        self.assertEqual(sixteenth[0]["varjyam_end_iso"], "16/10/2026 05:33:38 PM")

        spill = windows(17)[0]
        self.assertEqual(spill["offset_ghati"], 56)
        self.assertEqual(spill["varjyam_start_iso"], "17/10/2026 07:57:21 AM")
        self.assertEqual(spill["varjyam_end_iso"], "17/10/2026 09:45:19 AM")
        self.assertEqual(spill["window_end_jd"], spill["nakshatra_end_jd"])

        for window in (sixteenth[0], spill):
            duration = window["nakshatra_end_jd"] - window["nakshatra_start_jd"]
            self.assertEqual(
                window["window_start_jd"],
                window["nakshatra_start_jd"]
                + (duration * window["offset_ghati"] / 60.0),
            )

    def test_shree_hari_antardhan_host_day_kshaya_preference_is_valid(self):
        rule = FESTIVALS["Shree Hari Antardhan"]

        FestivalRuleEngine().assert_valid_festival_rule("Shree Hari Antardhan", rule)
        self.assertEqual(rule["kshaya_preference"], "merged_host_day")

    def test_panchak_uses_entry_weekday_lock(self):
        snapshot = self.panchang.get_day_details(
            datetime.date(2026, 6, 8),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
        )

        panchak = snapshot["Panchak"]
        self.assertTrue(panchak["is_present"])
        self.assertEqual(panchak["current_weekday_type_key"], "Mrityu Panchaka")
        self.assertEqual(panchak["windows"][0]["classification_lock"], "entry_weekday")
        self.assertEqual(panchak["windows"][0]["start_weekday"], "Saturday")
        self.assertEqual(panchak["windows"][0]["current_running_weekday"], "Monday")

    def test_day_details_include_post_90_general_rule_sections(self):
        details = self.panchang.get_day_details(
            datetime.date(2026, 6, 8),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
        )

        for key in (
            "Nitya_Yoga_Observations",
            "Vara_Tithi_Doshas",
            "Day_Night_Measures",
            "Tithi_Observance_Analysis",
            "Yatra_Screening",
            "Nakshatra_Tyajya",
            "Vrata_Parana",
        ):
            self.assertIn(key, details, key)

    def test_ekadashi_observance_has_richer_parana_payload(self):
        snapshot = self.panchang.get_festival_snapshot(
            datetime.date(2026, 6, 11),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
        )

        observance = snapshot["Ekadashi_Observance"]
        vaishnava = observance["ekadashi_vaishnava"]
        parana = observance["parana"]

        self.assertEqual(vaishnava["case_key"], "vaishnava_shuddha_clean")
        self.assertIn(
            "dashami_vedha_threshold_ghatikas_from_previous_sunrise", vaishnava
        )
        self.assertEqual(parana["hari_vasara_classification_key"], "tithyavasara")
        self.assertIn("preferred_parana_windows", parana)
        self.assertIn("daytime_preference_rule", parana)
        self.assertIn("nirnay_restricted_nakshatra_padas", parana)

    def test_chandra_darshana_uses_visibility_window_and_audit_basis(self):
        date = datetime.date(2026, 1, 20)
        yesterday = self.panchang.get_day_details(
            date - datetime.timedelta(days=1), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )
        today = self.panchang.get_day_details(
            date, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )
        tomorrow = self.panchang.get_day_details(
            date + datetime.timedelta(days=1), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )

        festivals = self.panchang.festival_service.resolve_festivals_for_date(
            date,
            today,
            tomorrow,
            yesterday,
            fetch_historical=lambda target: self.panchang.get_day_details(
                target, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
            ),
        )
        event = next(item for item in festivals if item["name"] == "Chandra Darshana")
        basis = event["calculation_basis"]
        decision = event["resolution"]["decision"]
        assessment = decision["visibility_assessment"]

        self.assertEqual("chandra_darshana_visibility", basis["karmakala_type"])
        self.assertEqual(
            "source_sensitive_monthly_chandra_darshana_first_crescent",
            basis["chandra_darshana_visibility_model"],
        )
        self.assertEqual(
            "application_definition_first_visible_crescent",
            basis["chandra_darshana_visibility_basis"],
        )
        self.assertEqual(
            "chandra_darshana_success_dvitiya_with_dharma_sindhu_corroboration",
            decision["winning_reason_key"],
        )
        self.assertEqual("chandra_darshana_hybrid_engine", assessment["model"])
        self.assertEqual(
            "SUCCESS_DVITIYA_DEFAULT_WITH_DHARMA_SINDHU_CORROBORATION",
            assessment["status_code"],
        )
        self.assertEqual(
            "hybrid_scripture_modern_first_crescent",
            assessment["date_selection_basis"],
        )
        self.assertTrue(assessment["operational_candidate"])
        self.assertFalse(
            assessment["date_selection_is_explicit_monthly_scriptural_rule"]
        )
        self.assertEqual(
            "20/01/2026 06:30:57 PM", event["visibility_window"]["start_iso"]
        )
        self.assertEqual(
            "20/01/2026 08:00:03 PM", event["visibility_window"]["end_iso"]
        )
        self.assertAlmostEqual(
            2461061.042337963, event["visibility_window"]["start_jd"], places=9
        )
        self.assertAlmostEqual(
            2461061.104201389, event["visibility_window"]["end_jd"], places=9
        )
        self.assertAlmostEqual(
            5345.0000166893005,
            event["visibility_window"]["duration_seconds"],
            places=6,
        )
        self.assertEqual("06:30 PM", event["visibility_window"]["start"])
        self.assertEqual("08:00 PM", event["visibility_window"]["end"])
        self.assertEqual(event["visibility_window"], event["observance_window"])

        # Waning-side elongation must not pass SS 10.1 / hybrid acceptance.
        wrong_side = json.loads(json.dumps(today))
        wrong_side["Resolution_Context"]["moon_sun_elongation_at_sunset_degrees"] = (
            350.0
        )
        day = self.panchang.festival_service.rule_engine.chandra_darshana_day_bundle(
            date, wrong_side
        )
        prev = self.panchang.festival_service.rule_engine.chandra_darshana_day_bundle(
            date - datetime.timedelta(days=1), yesterday
        )
        nxt = self.panchang.festival_service.rule_engine.chandra_darshana_day_bundle(
            date + datetime.timedelta(days=1), tomorrow
        )
        rule_engine = self.panchang.festival_service.rule_engine
        nxt2 = rule_engine.chandra_darshana_day_bundle(
            date + datetime.timedelta(days=2),
            self.panchang.get_day_details(
                date + datetime.timedelta(days=2),
                LATITUDE,
                LONGITUDE,
                TIMEZONE,
                ELEVATION,
            ),
        )
        amavasya_end = float(yesterday["Resolution_Context"]["tithi_end_jd"])
        # SS 10.1 is the directed Moon-minus-Sun separation computed from the
        # ephemeris at sunset; the cached snapshot elongation does not drive it.
        override_candidate = rule_engine.evaluate_chandra_darshana_evening(
            date, day, prev, nxt, nxt2, amavasya_end, wrong_side
        )
        ss10 = override_candidate["visibility_assessment"]["ss10_1"]
        self.assertEqual(
            "directed_moon_minus_sun_ecliptic_longitude_at_local_sunset",
            ss10["calculation_basis"],
        )
        self.assertTrue(ss10["is_waxing_at_sunset"])
        self.assertGreaterEqual(ss10["waxing_ecliptic_separation_deg"], 12.0)

        # A Tritiya sunrise is outside the Pratipada/Dvitiya observance field.
        tritiya = json.loads(json.dumps(today))
        tritiya["Resolution_Context"]["tithi_index_abs"] = 3
        tritiya_candidate = rule_engine.evaluate_chandra_darshana_evening(
            date,
            rule_engine.chandra_darshana_day_bundle(date, tritiya),
            prev,
            nxt,
            nxt2,
            amavasya_end,
            tritiya,
        )
        self.assertFalse(tritiya_candidate["operational_candidate"])
        self.assertEqual(
            "REJECTED_OUTSIDE_PRATIPADA_DVITIYA_FIELD",
            tritiya_candidate["visibility_assessment"]["status_code"],
        )

    def test_chandra_darshana_and_hindola_match_core_reference_dates(self):
        checks = {
            "2026-02-18": {"Chandra Darshana"},
            "2026-04-18": {"Chandra Darshana"},
            "2026-07-31": {"Hindola Festival Begins"},
            "2026-11-09": {"Govardhan Puja", "Bali Pratipada"},
            "2026-11-10": {"Bestu Varas"},
        }

        for iso_date, expected_names in checks.items():
            current = datetime.date.fromisoformat(iso_date)
            yesterday = self.panchang.get_day_details(
                current - datetime.timedelta(days=1),
                LATITUDE,
                LONGITUDE,
                TIMEZONE,
                ELEVATION,
            )
            today = self.panchang.get_day_details(
                current, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
            )
            tomorrow = self.panchang.get_day_details(
                current + datetime.timedelta(days=1),
                LATITUDE,
                LONGITUDE,
                TIMEZONE,
                ELEVATION,
            )

            festivals = self.panchang.festival_service.resolve_festivals_for_date(
                current,
                today,
                tomorrow,
                yesterday,
                fetch_historical=lambda target: self.panchang.get_day_details(
                    target, LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
                ),
            )
            names = {item["name"] for item in festivals}
            for expected_name in expected_names:
                self.assertIn(expected_name, names, f"{iso_date} -> {expected_name}")

    def test_month_name_and_calendar_regressions_match_core(self):
        day = self.panchang.get_day_details(
            datetime.date(2026, 10, 22),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
        )["Hindu_Calendar"]
        self.assertEqual("Ashwin", day["Month_Amanta_En"])
        self.assertEqual("Ashwin", day["Month_Purnimanta_En"])

        adhika = self.panchang.get_day_details(
            datetime.date(2026, 5, 17),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
        )["Hindu_Calendar"]
        self.assertEqual("Jyeshtha (Adhika)", adhika["Month_Amanta_En"])
        self.assertEqual("Jyeshtha (Adhika)", adhika["Month_Purnimanta_En"])

        snapshot = self.panchang.get_festival_year_calendar(
            2026,
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            selection="all",
        )["by_date"]

        self.assertEqual(
            [
                "Shanivar Vrat",
                "Nara-Narayan Arjun Janmotsav",
                "Samaveda Upakarma",
                "Chandra Darshana",
            ],
            [festival["name"] for festival in snapshot["2026-09-12"]],
        )
        self.assertEqual(
            ["Shukravar Vrat"],
            [festival["name"] for festival in snapshot["2026-09-18"]],
        )
        self.assertEqual(
            [
                "Ravechi Mata Fair",
                "Shanivar Vrat",
                "Radha Ashtami",
                "Masik Durgashtami",
            ],
            [festival["name"] for festival in snapshot["2026-09-19"]],
        )
        self.assertEqual(
            [
                "Bhadrapada Amavasya",
                "Mahalaya Amavasya",
                "Shanivar Vrat",
                "Anvadhan",
                "Darsha Amavasya",
                "Shani Amavasya",
            ],
            [festival["name"] for festival in snapshot["2026-10-10"]],
        )
        self.assertEqual(
            [
                "Dwidala Vrata Begins",
                "Guruvar Vrat",
                "Papankusha Ekadashi",
                "ISKCON Ekadashi",
            ],
            [festival["name"] for festival in snapshot["2026-10-22"]],
        )
        self.assertEqual(
            [
                "Vakratunda Sankashti Chaturthi",
                "Rohini Vrat",
                "Guruvar Vrat",
                "Karva Chauth",
            ],
            [festival["name"] for festival in snapshot["2026-10-29"]],
        )
        self.assertEqual(
            ["Ravivar Vrat", "Ahoi Ashtami", "Masik Krishna Janmashtami"],
            [festival["name"] for festival in snapshot["2026-11-01"]],
        )
        self.assertEqual(
            [
                "Guruvar Vrat",
                "Rama Ekadashi",
                "Vagh Baras",
                "Vaidhriti Shraddha",
                "ISKCON Ekadashi",
            ],
            [festival["name"] for festival in snapshot["2026-11-05"]],
        )

    def test_ekadashi_parana_resolution_enforces_first_six_ghatis_window(self):
        calculator = EkadashiParanaCalculator.__new__(EkadashiParanaCalculator)
        calculator._build_parana_window = lambda start_jd, end_jd, tz: {
            "start_jd": start_jd,
            "end_jd": end_jd,
            "start": start_jd,
            "end": end_jd,
        }

        restricted, allowed = calculator._resolve_parana_windows(
            100.025, 100.7, [], 100.1, TIMEZONE
        )

        self.assertEqual([], restricted)
        self.assertEqual(1, len(allowed))
        self.assertAlmostEqual(100.025, allowed[0]["start_jd"], places=12)
        self.assertAlmostEqual(100.1, allowed[0]["end_jd"], places=12)

    def test_ekadashi_daytime_preference_rule_uses_dynamic_daytime_ghati(self):
        calculator = EkadashiParanaCalculator.__new__(EkadashiParanaCalculator)

        preferred = calculator._build_daytime_preference_rule(
            100.0,
            100.7,
            100.0,
            100.25,
            0.6,
        )

        self.assertEqual("pratah_kala_first_six_ghatis", preferred["rule_key"])
        self.assertTrue(preferred["applies"])
        self.assertAlmostEqual(100.12, preferred["preferred_end_jd"], places=12)
        self.assertAlmostEqual(28.8, preferred["dynamic_ghati_minutes"], places=12)
        self.assertEqual(
            "dynamic_dinamana_30_ghati_day",
            preferred["preferred_duration_basis"],
        )

    def test_ekadashi_parana_resolution_ignores_future_restriction(self):
        calculator = EkadashiParanaCalculator.__new__(EkadashiParanaCalculator)
        calculator._build_parana_window = lambda start_jd, end_jd, tz: {
            "start_jd": start_jd,
            "end_jd": end_jd,
            "start": start_jd,
            "end": end_jd,
        }

        restricted, allowed = calculator._resolve_parana_windows(
            100.025,
            100.2,
            [{"nakshatra": "Revati", "pada": 4, "start_jd": 100.15, "end_jd": 100.18}],
            None,
            TIMEZONE,
        )

        self.assertEqual([], restricted)
        self.assertEqual(1, len(allowed))
        self.assertAlmostEqual(100.025, allowed[0]["start_jd"], places=12)
        self.assertAlmostEqual(100.2, allowed[0]["end_jd"], places=12)

    def test_ekadashi_parana_resolution_reopens_dvadashi_after_active_block(self):
        calculator = EkadashiParanaCalculator.__new__(EkadashiParanaCalculator)
        calculator._build_parana_window = lambda start_jd, end_jd, tz: {
            "start_jd": start_jd,
            "end_jd": end_jd,
            "start": start_jd,
            "end": end_jd,
        }

        restricted, allowed = calculator._resolve_parana_windows(
            100.025,
            100.3,
            [{"nakshatra": "Revati", "pada": 4, "start_jd": 100.0, "end_jd": 100.2}],
            100.1,
            TIMEZONE,
        )

        self.assertEqual(1, len(restricted))
        self.assertEqual(1, len(allowed))
        self.assertAlmostEqual(100.2, allowed[0]["start_jd"], places=12)
        self.assertAlmostEqual(100.3, allowed[0]["end_jd"], places=12)

    def test_festival_payload_includes_release_era_basis_metadata(self):
        snapshot = self.panchang.get_festival_year_calendar(
            2026,
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            selection="all",
        )

        snanyatra = next(
            festival
            for festival in snapshot["by_date"]["2026-06-28"]
            if festival["name"] == "Snanyatra"
        )
        basis = snanyatra["calculation_basis"]

        self.assertEqual("snanyatra_satsangi", basis["ritual_profile_key"])
        self.assertEqual("Satsangi Snanyatra ritual profile", basis["ritual_profile"])
        self.assertEqual(["Satsangi Jeevan 4.61"], basis["source_refs"])

        pavitra = next(
            festival
            for festival in snapshot["by_date"]["2026-08-23"]
            if festival["name"] == "Pavitra Festival"
        )
        self.assertEqual([11, 12], pavitra["calculation_basis"]["tithi_options"])

        janmashtami = next(
            festival
            for festival in snapshot["by_date"]["2026-09-04"]
            if festival["name"] == "Krishna Janmashtami"
        )
        self.assertEqual(
            "Uddhav/Swaminarayan Janmashtami with Vitthalesh Goswami accepted opinion",
            janmashtami["calculation_basis"]["tradition_profile"],
        )
        self.assertEqual(
            ["Satsangi Jeevan 4.11", "Satsangi Jeevan 4.55"],
            janmashtami["calculation_basis"]["source_refs"],
        )

    def test_raksha_bandhan_resolution_keeps_php_style_reason_and_float_metadata(self):
        snapshot = self.panchang.get_festival_year_calendar(
            2026,
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            selection="vrats",
        )

        raksha = next(
            festival
            for festival in snapshot["by_date"]["2026-08-28"]
            if festival["name"] == "Shravana Purnima"
        )
        decision = raksha["resolution"]["decision"]
        selection = decision["raksha_bandhan_selection"]

        self.assertEqual(
            "Raksha Bandhan previous-day fallback", decision["winning_reason"]
        )
        self.assertEqual(
            "Raksha Bandhan previous-day fallback", decision["winning_reason_name"]
        )
        self.assertGreater(selection["minimum_post_sunrise_purnima_seconds"], 9000.0)
        self.assertGreater(selection["day_muhurta_seconds"], 3000.0)
        self.assertGreater(selection["dinamana_seconds"], 45000.0)
        self.assertIsInstance(selection["day_muhurta_minutes"], float)
        self.assertIsInstance(selection["day_muhurta_seconds"], float)
        self.assertIsInstance(selection["dinamana_seconds"], float)
        self.assertIsInstance(selection["minimum_post_sunrise_purnima_minutes"], float)
        self.assertIsInstance(selection["minimum_post_sunrise_purnima_seconds"], float)

    def test_today_output_strips_internal_visibility_context_and_keeps_sandhya_durations(
        self,
    ):
        payload = self.generator.generate_today_panchang(
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            current_at=datetime.datetime(
                2026,
                6,
                20,
                12,
                0,
                tzinfo=datetime.timezone(datetime.timedelta(hours=5, minutes=30)),
            ),
            calendar_type="amanta",
        )

        details = payload["today"]["details"]
        resolution_context = details["Resolution_Context"]
        self.assertNotIn("moon_sun_elongation_at_sunset_degrees", resolution_context)
        self.assertNotIn("moon_illumination_at_sunset_percent", resolution_context)
        self.assertEqual(
            "dynamic_ratrimana_30_ghati_sandhya",
            details["Sandhya"]["calculation_basis"],
        )
        self.assertEqual(
            details["Sunrise_iso"],
            details["Sandhya"]["pratah_sandhya"]["end_iso"],
        )
        self.assertEqual(
            details["Sunset_iso"],
            details["Sandhya"]["sayahna_sandhya"]["start_iso"],
        )
        self.assertIn("duration_human", details["Sandhya"]["pratah_sandhya"])
        self.assertIn("duration_human", details["Sandhya"]["madhyahna_sandhya"])
        self.assertIn("duration_human", details["Sandhya"]["sayahna_sandhya"])

    def test_visible_eclipse_has_dynamic_sutak_and_scriptural_boundary(self):
        event = None
        for item in self.eclipses.get_eclipses_for_year(
            2027, LATITUDE, LONGITUDE, TIMEZONE
        ):
            if item["date"] == "2027-08-02":
                event = item
                break

        self.assertIsNotNone(event)
        self.assertTrue(event["visibility"]["visible"])
        self.assertIn("scriptural_instructions", event["ritual_boundary"])
        self.assertTrue(event["sutak"]["duration_hours"] > 12.0)
        day_prahara = (
            event["ritual_boundary"]["sunset_jd"]
            - event["ritual_boundary"]["sunrise_jd"]
        ) / 4.0
        expected_relaxed_start = event["visibility"]["window"]["start_jd"] - day_prahara
        self.assertAlmostEqual(
            expected_relaxed_start,
            event["sutak"]["relaxed_start_jd"],
            places=8,
        )

    def test_non_visible_eclipse_uses_user_facing_sutak_reason(self):
        event = None
        for item in self.eclipses.get_eclipses_for_year(
            2026, LATITUDE, LONGITUDE, TIMEZONE
        ):
            if item["date"] == "2026-02-17":
                event = item
                break

        self.assertIsNotNone(event)
        self.assertFalse(event["sutak"]["applicable"])
        self.assertEqual(
            event["sutak"]["reason_key"], "eclipse_not_visible_at_location"
        )
        self.assertEqual(event["sutak"]["reason"], "Eclipse not visible at location")

    def test_calendar_period_windows_range_matches_post_910_surface(self):
        windows = self.panchang.get_calendar_period_windows_range(
            2026,
            10,
            2026,
            11,
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ["ayana", "ritu", "amanta_month", "purnimanta_month"],
        )

        self.assertEqual(
            [
                "ayana_windows",
                "ritu_windows",
                "amanta_month_windows",
                "purnimanta_month_windows",
            ],
            list(windows.keys()),
        )
        self.assertTrue(windows["ayana_windows"])
        self.assertTrue(windows["ritu_windows"])
        self.assertTrue(windows["amanta_month_windows"])
        self.assertTrue(windows["purnimanta_month_windows"])
        self.assertEqual(
            ["name", "start_iso", "end_iso"],
            list(windows["ayana_windows"][0].keys()),
        )
        self.assertEqual(
            ["name", "start_iso", "end_iso"],
            list(windows["ritu_windows"][0].keys()),
        )
        self.assertEqual(
            ["name", "start_iso", "end_iso", "index"],
            list(windows["amanta_month_windows"][0].keys()),
        )
        self.assertEqual(
            ["name", "start_iso", "end_iso", "index"],
            list(windows["purnimanta_month_windows"][0].keys()),
        )

    def test_kshaya_maas_2123_2124_boundaries_match_expected_month_sequence(self):
        start = self.panchang.get_day_details(
            datetime.date(2123, 12, 18), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        self.assertEqual("Margashirsha", start["Month_Amanta_En"])
        self.assertEqual("Margashirsha", start["Month_Purnimanta_En"])
        self.assertTrue(start["Is_Kshaya"])

        amavasya_day = self.panchang.get_day_details(
            datetime.date(2124, 2, 15), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        next_amanta = self.panchang.get_day_details(
            datetime.date(2124, 2, 16), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        self.assertEqual("Magha", amavasya_day["Month_Amanta_En"])
        self.assertEqual("Phalguna", amavasya_day["Month_Purnimanta_En"])
        self.assertFalse(amavasya_day["Is_Kshaya"])
        self.assertEqual("Phalguna", next_amanta["Month_Amanta_En"])
        self.assertFalse(next_amanta["Is_Kshaya"])

        purnima_day = self.panchang.get_day_details(
            datetime.date(2124, 1, 31),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            calendar_type="purnimanta",
        )["Hindu_Calendar"]
        next_purni = self.panchang.get_day_details(
            datetime.date(2124, 2, 1),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            calendar_type="purnimanta",
        )["Hindu_Calendar"]
        self.assertEqual("Magha", purnima_day["Month_Purnimanta_En"])
        self.assertEqual("Phalguna", next_purni["Month_Purnimanta_En"])
        self.assertEqual("Magha", next_purni["Month_Amanta_En"])
        self.assertFalse(next_purni["Is_Kshaya"])

    def test_adhika_jyeshtha_2026_boundaries_match_expected_month_sequence(self):
        before = self.panchang.get_day_details(
            datetime.date(2026, 5, 16), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        start = self.panchang.get_day_details(
            datetime.date(2026, 5, 17), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        purnima = self.panchang.get_day_details(
            datetime.date(2026, 5, 31), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        end = self.panchang.get_day_details(
            datetime.date(2026, 6, 15), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]
        next_day = self.panchang.get_day_details(
            datetime.date(2026, 6, 16), LATITUDE, LONGITUDE, TIMEZONE, ELEVATION
        )["Hindu_Calendar"]

        self.assertEqual("Vaishakha", before["Month_Amanta_En"])
        self.assertEqual("Jyeshtha", before["Month_Purnimanta_En"])
        self.assertFalse(before["Is_Adhika"])

        self.assertEqual("Jyeshtha (Adhika)", start["Month_Amanta_En"])
        self.assertEqual("Jyeshtha (Adhika)", start["Month_Purnimanta_En"])
        self.assertTrue(start["Is_Adhika"])

        self.assertEqual("Jyeshtha (Adhika)", purnima["Month_Amanta_En"])
        self.assertEqual("Jyeshtha (Adhika)", purnima["Month_Purnimanta_En"])
        self.assertTrue(purnima["Is_Adhika"])

        self.assertEqual("Jyeshtha (Adhika)", end["Month_Amanta_En"])
        self.assertEqual("Ashadha", end["Month_Purnimanta_En"])
        self.assertTrue(end["Is_Adhika"])

        self.assertEqual("Jyeshtha", next_day["Month_Amanta_En"])
        self.assertEqual("Jyeshtha", next_day["Month_Purnimanta_En"])
        self.assertFalse(next_day["Is_Adhika"])

    def test_muhurta_base_quality_matches_classical_correction(self):
        self.assertFalse(Muhurta.Indragni.is_base_auspicious())
        self.assertFalse(Muhurta.Isha.is_base_auspicious())
        self.assertTrue(Muhurta.Arka.is_base_auspicious())
        self.assertTrue(Muhurta.Vayu.is_base_auspicious())

        self.assertEqual(
            [13, 11, 8, 3, 21, 7, 11, 5, 8, 3, 1, 15],
            [
                idx
                for vara_idx in range(7)
                for idx in Muhurta.get_weekday_dur_muhurta_indexes(vara_idx)
            ],
        )

    def test_muhurta_table_and_weekday_dur_use_absolute_indexes(self):
        calc = DailyPeriodsCalculator()
        tz = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
        sunrise = datetime.datetime(2026, 6, 14, 6, 0, tzinfo=tz)
        sunset = datetime.datetime(2026, 6, 14, 18, 0, tzinfo=tz)
        next_sunrise = datetime.datetime(2026, 6, 15, 6, 0, tzinfo=tz)

        table = calc.calculate_muhurta_table(sunrise, sunset, next_sunrise)
        by_index = {row["index"]: row for row in table}

        self.assertEqual("Indragni", by_index[10]["name"])
        self.assertEqual("Inauspicious", by_index[10]["quality"])
        self.assertEqual("Isha", by_index[15]["name"])
        self.assertEqual("Inauspicious", by_index[15]["quality"])
        self.assertEqual("Arka", by_index[27]["name"])
        self.assertTrue(by_index[27]["is_auspicious"])
        self.assertEqual("Vayu", by_index[29]["name"])
        self.assertTrue(by_index[29]["is_auspicious"])

        self.assertEqual(
            [("Day", 14, 13, "Aryaman")],
            [
                (row["period"], row["muhurta_number"], row["index"], row["name"])
                for row in calc.calculate_dur_muhurta(sunrise, sunset, next_sunrise, 0)
            ],
        )
        self.assertEqual(
            [("Day", 2, 1, "Ahi"), ("Night", 1, 15, "Isha")],
            [
                (row["period"], row["muhurta_number"], row["index"], row["name"])
                for row in calc.calculate_dur_muhurta(sunrise, sunset, next_sunrise, 6)
            ],
        )

    def test_nighttime_fivefold_uses_classical_night_muhurta_parts(self):
        calc = DailyPeriodsCalculator()
        sunset = datetime.datetime(2026, 1, 1, 18, 0, tzinfo=datetime.UTC)
        next_sunrise = datetime.datetime(2026, 1, 2, 9, 0, tzinfo=datetime.UTC)

        nighttime = calc.calculate_nighttime_fivefold_division(sunset, next_sunrise)

        self.assertEqual(
            ["Pradosha", "Ratri", "Nishitha", "Usha", "Arunodaya"],
            [row["name"] for row in nighttime],
        )
        self.assertEqual(
            [3 * 3600, 4 * 3600, 1 * 3600, 5 * 3600, 2 * 3600],
            [row["duration_seconds"] for row in nighttime],
        )
        self.assertEqual("02/01/2026 01:00:00 AM", nighttime[2]["start_iso"])
        self.assertEqual("02/01/2026 02:00:00 AM", nighttime[2]["end_iso"])

    def test_ekadashi_parana_normalizes_ashwin_spellings_to_ashvina(self):
        calculator = EkadashiParanaCalculator.__new__(EkadashiParanaCalculator)

        self.assertEqual("ashvina", calculator._normalize_month_name("Ashwin"))
        self.assertEqual("ashvina", calculator._normalize_month_name("Ashwina"))
        self.assertEqual("ashvina", calculator._normalize_month_name("Ashvina"))

    def test_festival_service_named_amavasya_uses_today_month_attribution(self):
        service = self.panchang.festival_service
        rules = {
            "paksha": "Krishna",
            "tithi": 15,
            "month_amanta": "Phalguna",
            "karmakala_type": "aparahna",
        }
        today = {
            "Tithi": {"index": 15, "paksha": "Krishna"},
            "Hindu_Calendar": {
                "Calendar_Type": "amanta",
                "Month_Amanta_En": "Phalguna",
                "Month_Purnimanta_En": "Chaitra",
            },
        }
        tomorrow = {
            "Tithi": {"index": 1, "paksha": "Shukla"},
            "Hindu_Calendar": {
                "Calendar_Type": "amanta",
                "Month_Amanta_En": "Chaitra",
                "Month_Purnimanta_En": "Chaitra",
            },
        }

        self.assertTrue(
            service.named_amavasya_attributed_month_matches(rules, today, tomorrow)
        )
        self.assertFalse(
            service.can_resolve_across_month_boundary(
                rules,
                tomorrow["Hindu_Calendar"],
                True,
            )
        )

    def test_today_payload_matches_php_post_94_shape_for_nishita_yatra_and_vrata_parana(
        self,
    ):
        reference = json.loads(
            (PHP_REFERENCE_DIR / "today.json").read_text(encoding="utf-8")
        )
        current_at = datetime.datetime.fromisoformat(
            reference["today"]["input_now"]
        ).astimezone(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))

        payload = self.generator.generate_today_panchang(
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
            ELEVATION,
            "amanta",
            current_at=current_at,
        )
        details = payload["today"]["details"]
        php_details = reference["today"]["details"]

        self.assertAlmostEqual(
            php_details["Nishita_Muhurta"]["nishita_start_jd"],
            details["Nishita_Muhurta"]["nishita_start_jd"],
            places=9,
        )
        self.assertAlmostEqual(
            php_details["Nishita_Muhurta"]["nishita_end_jd"],
            details["Nishita_Muhurta"]["nishita_end_jd"],
            places=9,
        )
        self.assertAlmostEqual(
            php_details["Karmakala_Windows"]["nishitha"]["nishita_start_jd"],
            details["Karmakala_Windows"]["nishitha"]["nishita_start_jd"],
            places=9,
        )
        self.assertAlmostEqual(
            php_details["Karmakala_Windows"]["nishitha"]["nishita_end_jd"],
            details["Karmakala_Windows"]["nishitha"]["nishita_end_jd"],
            places=9,
        )

        self.assertIsInstance(details["Vrata_Parana"], dict)
        self.assertIn("current_at_input_now", details["Vrata_Parana"])
        self.assertIn("at_sunrise", details["Vrata_Parana"])

        self.assertIn("current_at_input_now", details["Yatra_Screening"])
        self.assertIn("at_sunrise", details["Yatra_Screening"])
        self.assertNotIn("blocked_directions", details["Yatra_Screening"])
        self.assertEqual(
            php_details["Yatra_Screening"]["current_at_input_now"][
                "blocked_directions"
            ],
            details["Yatra_Screening"]["current_at_input_now"]["blocked_directions"],
        )
        self.assertEqual(
            php_details["Yatra_Screening"]["at_sunrise"]["blocked_directions"],
            details["Yatra_Screening"]["at_sunrise"]["blocked_directions"],
        )
        # Panchaka Rahita counts the tithi from Shukla Pratipada = 1. The PHP
        # reference adds 1 to an already 1-based tithi index (its own payload
        # pairs "tithi": 7 with the Shashthi name), so only the inputs that
        # agree are compared with PHP; the sum is checked against its parts.
        at_sunrise = details["Panchaka_Rahita"]["at_sunrise"]
        php_at_sunrise = php_details["Panchaka_Rahita"]["at_sunrise"]
        for key in ("tithi_name", "nakshatra", "lagna", "sunrise_iso"):
            self.assertEqual(php_at_sunrise[key], at_sunrise[key], key)
        vara = current_at.isoweekday() % 7 + 1
        self.assertEqual(
            at_sunrise["tithi"] + vara + at_sunrise["nakshatra"] + at_sunrise["lagna"],
            at_sunrise["sum"],
        )
        self.assertEqual(at_sunrise["sum"] % 9, at_sunrise["remainder"])


if __name__ == "__main__":
    unittest.main()


def test_electional_visha_ghati_uses_the_varjyam_table():
    from astrology.panchanga.electional_evaluator import ElectionalEvaluator
    from astrology.panchanga.muhurta.inauspicious_periods_calculator import (
        InauspiciousPeriodsCalculator,
    )

    table = InauspiciousPeriodsCalculator.NAKSHATRA_AMRITA_VARJYAM_OFFSETS
    for nak_num in range(1, 28):
        result = ElectionalEvaluator.calculate_varjyam(nak_num)
        assert result["visha_ghati_start_constants"] == table[nak_num - 1]["varjyam"]
        assert result["has_dosha"] is True
    assert ElectionalEvaluator.calculate_varjyam(19)["visha_ghati_start_constants"] == [
        20,
        56,
    ]
    assert ElectionalEvaluator.calculate_varjyam(2)["visha_ghati_start_constants"] == [
        24
    ]
