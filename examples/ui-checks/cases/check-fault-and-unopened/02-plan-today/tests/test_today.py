"""Tests for the Today screen."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_app import ROOT, AppTest as Server  # noqa: E402


class TodayTest(Server):
    def test_the_screen_is_served(self):
        page = (ROOT / "static/today.html").read_bytes()
        self.assertEqual(self.request("/today"), (200, "text/html; charset=utf-8", page))


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
