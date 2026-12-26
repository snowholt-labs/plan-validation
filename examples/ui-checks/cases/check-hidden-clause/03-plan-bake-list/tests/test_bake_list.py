"""Tests for the bake list."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bake_list import bake_list  # noqa: E402

ORDERS = [
    {"id": 1, "item": "Rye loaf", "quantity": 2, "pickup": "2027-03-05T08:30"},
    {"id": 2, "item": "Cardamom bun", "quantity": 24, "pickup": "2027-03-05T07:00"},
    {"id": 3, "item": "Rye loaf", "quantity": 1, "pickup": "2027-03-05T10:30"},
    {"id": 4, "item": "Plum tart", "quantity": 5, "pickup": "2027-03-06T11:00"},
]
CLOSED = [{"date": "2027-03-05", "reason": "Oven service"}]


class BakeListTest(unittest.TestCase):
    def test_totals_of_the_day_the_largest_first(self):
        self.assertEqual(bake_list("2027-03-05", ORDERS, []), ["24 x Cardamom bun", "3 x Rye loaf"])

    def test_a_closed_day_starts_with_the_reason(self):
        self.assertEqual(bake_list("2027-03-05", ORDERS, CLOSED),
                         ["Closed: Oven service", "24 x Cardamom bun", "3 x Rye loaf"])

    def test_a_day_without_orders(self):
        self.assertEqual(bake_list("2027-03-09", ORDERS, CLOSED), ["Nothing to bake."])


if __name__ == "__main__":
    unittest.main()
