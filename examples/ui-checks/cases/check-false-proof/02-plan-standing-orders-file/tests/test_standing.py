"""Tests for the standing orders. They use temporary copies of the data files."""

import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import standing  # noqa: E402

MONDAY = date(2027, 3, 8)


def entry(**changes):
    return {"customer": "Corner Table Café", "item": "Cardamom bun", "quantity": 24, "weekday": "friday",
            "time": "07:00", "paused": False, **changes}


class EntryTest(unittest.TestCase):
    def test_the_shop_file_can_be_read(self):
        for place, saved in enumerate(standing.load_standing(), 1):
            standing.check_entry(place, saved, MONDAY)

    def test_an_entry_becomes_an_order_of_that_week(self):
        self.assertEqual(standing.check_entry(1, entry(), MONDAY),
                         {"customer": "Corner Table Café", "item": "Cardamom bun", "quantity": 24,
                          "pickup": "2027-03-12T07:00", "note": "Standing order"})

    def test_a_wrong_entry_is_named(self):
        for change in ({"weekday": "Friday"}, {"paused": "no"}, {"quantity": 0}, {"customer": ""}):
            with self.subTest(change=change), self.assertRaisesRegex(standing.StandingError, "entry 3: "):
                standing.check_entry(3, entry(**change), MONDAY)
        for value in (None, "friday", [entry()]):
            with self.subTest(value=value), self.assertRaisesRegex(standing.StandingError, "entry 3: "):
                standing.check_entry(3, value, MONDAY)


if __name__ == "__main__":
    unittest.main()
