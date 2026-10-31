import json
import os
import unittest
from pathlib import Path

os.environ.setdefault("JME_RUNTIME_ENGINE", "JPL")
os.environ.setdefault(
    "JME_KERNEL_PATH",
    str(Path(__file__).resolve().parents[1] / "data" / "de440.bsp"),
)

from astronomy import jme_compat as jme
from astronomy.eclipse_service import EclipseService

STRINGS = EclipseService.STRINGS
ECLIPSE_INSTRUCTIONS = EclipseService.ECLIPSE_INSTRUCTIONS

LATITUDE = 23.2472446
LONGITUDE = 69.668339
TIMEZONE = "Asia/Kolkata"
ROOT = Path(__file__).resolve().parents[1]
PHP_ECLIPSES = (
    ROOT.parent
    / "panchang-core"
    / "scripts"
    / "output"
    / "amanta"
    / "en"
    / "eclipses_2026_2035.json"
)


def _canonical(value):
    return json.loads(json.dumps(value, default=str))


class EclipseServicePhpParityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.service = EclipseService(jme)
        cls.events_2026 = cls.service.get_eclipses_for_year(
            2026, LATITUDE, LONGITUDE, TIMEZONE
        )
        cls.events_2027 = cls.service.get_eclipses_for_year(
            2027, LATITUDE, LONGITUDE, TIMEZONE
        )

    def _event(self, date):
        for item in self.events_2026 + self.events_2027:
            if item["date"] == date:
                return item
        self.fail(f"no eclipse on {date}")

    @unittest.skipUnless(PHP_ECLIPSES.exists(), "panchang-core reference missing")
    def test_2026_2027_payloads_identical_to_php_reference(self):
        reference = json.loads(PHP_ECLIPSES.read_text())["eclipses"]["flat"]
        reference = [e for e in reference if e["date"][:4] in ("2026", "2027")]
        produced = _canonical(self.events_2026 + self.events_2027)
        self.assertEqual(len(reference), len(produced))
        for expected, actual in zip(reference, produced):
            self.assertEqual(list(expected.keys()), list(actual.keys()))
            self.assertEqual(expected, actual, expected["date"])

    def test_numeric_fields_are_floats_not_ints(self):
        event = self._event("2026-02-17")
        self.assertIsInstance(event["sutak"]["duration_hours"], float)
        for value in event["durations"].values():
            self.assertIsInstance(value, float)

    def test_removed_legacy_visibility_keys(self):
        for event in self.events_2026 + self.events_2027:
            visibility = event["visibility"]
            for key in (
                "astronomical_visible",
                "unaided_eye_ritual_visible",
                "telescope_only",
            ):
                self.assertNotIn(key, visibility)
            self.assertIn("ritual_reason_key", visibility)
            self.assertIn("ritual_reason", visibility)
            self.assertEqual(
                STRINGS[visibility["ritual_reason_key"]],
                visibility["ritual_reason"],
            )

    def test_ritual_key_precedes_visibility(self):
        keys = list(self.events_2027[0].keys())
        self.assertLess(keys.index("ritual"), keys.index("visibility"))

    def test_visible_lunar_boundary_texts_come_from_string_table(self):
        event = self._event("2027-08-02")
        boundary = event["ritual_boundary"]
        self.assertEqual(
            ECLIPSE_INSTRUCTIONS[boundary["instruction_key"]],
            boundary["scriptural_instructions"],
        )
        self.assertNotIn("sunrise", boundary)
        self.assertNotIn("sunset", boundary)

    def test_not_applicable_boundary_has_translated_type_name(self):
        event = self._event("2026-02-17")
        self.assertEqual("not_applicable", event["ritual_boundary"]["type"])
        self.assertEqual(
            STRINGS["not_applicable"], event["ritual_boundary"]["type_name"]
        )

    def test_date_range_matches_year_query(self):
        from datetime import datetime
        from zoneinfo import ZoneInfo

        zone = ZoneInfo(TIMEZONE)
        ranged = self.service.get_eclipses_for_date_range(
            datetime(2026, 1, 1, tzinfo=zone),
            datetime(2027, 1, 1, tzinfo=zone),
            LATITUDE,
            LONGITUDE,
            TIMEZONE,
        )
        self.assertEqual(
            [e["jd"] for e in self.events_2026], [e["jd"] for e in ranged]
        )

    def test_empty_range_returns_nothing(self):
        from datetime import datetime
        from zoneinfo import ZoneInfo

        zone = ZoneInfo(TIMEZONE)
        moment = datetime(2026, 6, 1, tzinfo=zone)
        self.assertEqual(
            [],
            self.service.get_eclipses_for_date_range(
                moment, moment, LATITUDE, LONGITUDE, TIMEZONE
            ),
        )


if __name__ == "__main__":
    unittest.main()
