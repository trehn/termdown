from unittest import TestCase

from termdown.utils import format_seconds


class FormatSecondsTest(TestCase):
    def test_show_zero_units(self):
        minute = 30 * 86400 + 9 * 3600 + 60
        self.assertEqual(format_seconds(minute), "30d 9h 1m")
        self.assertEqual(format_seconds(minute, show_zero_units=True), "30d 9h 1m 0s")
        self.assertEqual(format_seconds(minute - 1, show_zero_units=True), "30d 9h 0m 59s")
        self.assertEqual(
            format_seconds(minute - 1, hide_seconds=True, show_zero_units=True),
            "30d 9h 0m",
        )
