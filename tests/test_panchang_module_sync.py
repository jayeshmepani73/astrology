import datetime
import os
import unittest
from pathlib import Path
import json


os.environ.setdefault("JME_RUNTIME_ENGINE", "JPL")
os.environ.setdefault(
    "JME_KERNEL_PATH",
    str((__import__("pathlib").Path(__file__).resolve().parents[1] / "data" / "de440.bsp")),
)

from astronomy import jme_compat as jme
from astronomy.eclipse_service import EclipseService
from astrology.panchanga.output_generator import OutputGeneratorService
from astrology.panchanga.panchang_service import PanchangService


LATITUDE = 23.2472446
LONGITUDE = 69.668339
TIMEZONE = "Asia/Kolkata"
ELEVATION = 0.0
ROOT = Path(__file__).resolve().parents[1]
PHP_REFERENCE_DIR = ROOT.parent / "astro_packages" / "user-ffi-wrappers" / "panchang-core" / "scripts" / "output" / "amanta" / "en"


class PanchangModuleSyncTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panchang = PanchangService(jme)
        cls.eclipses = EclipseService(jme)
        cls.generator = OutputGeneratorService(cls.panchang, cls.eclipses)

    def test_panchak_uses_entry_weekday_lock(self):
        snapshot = self.panchang.get_festival_snapshot(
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
        self.assertIn("dashami_vedha_threshold_ghatikas_from_previous_sunrise", vaishnava)
        self.assertEqual(parana["hari_vasara_classification_key"], "tithyavasara")
        self.assertIn("preferred_parana_windows", parana)
        self.assertIn("daytime_preference_rule", parana)
        self.assertIn("nirnay_restricted_nakshatra_padas", parana)

    def test_visible_eclipse_has_dynamic_sutak_and_scriptural_boundary(self):
        event = None
        for item in self.eclipses.get_eclipses_for_year(2027, LATITUDE, LONGITUDE, TIMEZONE):
            if item["date"] == "2027-08-02":
                event = item
                break

        self.assertIsNotNone(event)
        self.assertTrue(event["visibility"]["visible"])
        self.assertIn("scriptural_instructions", event["ritual_boundary"])
        self.assertTrue(event["sutak"]["duration_hours"] > 12.0)

    def test_non_visible_eclipse_uses_user_facing_sutak_reason(self):
        event = None
        for item in self.eclipses.get_eclipses_for_year(2026, LATITUDE, LONGITUDE, TIMEZONE):
            if item["date"] == "2026-02-17":
                event = item
                break

        self.assertIsNotNone(event)
        self.assertFalse(event["sutak"]["applicable"])
        self.assertEqual(event["sutak"]["reason_key"], "eclipse_not_visible_at_location")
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

    def test_today_payload_matches_php_post_94_shape_for_nishita_yatra_and_vrata_parana(self):
        reference = json.loads((PHP_REFERENCE_DIR / "today.json").read_text(encoding="utf-8"))
        current_at = datetime.datetime.fromisoformat(reference["today"]["input_now"]).astimezone(
            datetime.timezone(datetime.timedelta(hours=5, minutes=30))
        )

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
            php_details["Yatra_Screening"]["current_at_input_now"]["blocked_directions"],
            details["Yatra_Screening"]["current_at_input_now"]["blocked_directions"],
        )
        self.assertEqual(
            php_details["Yatra_Screening"]["at_sunrise"]["blocked_directions"],
            details["Yatra_Screening"]["at_sunrise"]["blocked_directions"],
        )
        self.assertEqual(
            php_details["Panchaka_Rahita"]["at_sunrise"]["panchaka_name"],
            details["Panchaka_Rahita"]["at_sunrise"]["panchaka_name"],
        )
        self.assertEqual(
            php_details["Panchaka_Rahita"]["at_sunrise"]["sum"],
            details["Panchaka_Rahita"]["at_sunrise"]["sum"],
        )


if __name__ == "__main__":
    unittest.main()
