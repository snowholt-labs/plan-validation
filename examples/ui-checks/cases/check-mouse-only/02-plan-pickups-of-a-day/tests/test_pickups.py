"""Tests for the list of the pickups of one day."""

import json
import re
import sys
import unittest
from html import unescape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_app import AppTest as Server  # noqa: E402


class PickupsTest(Server):
    def open(self, query=""):
        status, kind, body = self.request(f"/pickups{query}")
        self.assertEqual(kind, "text/html; charset=utf-8")
        page = body.decode()
        return status, page, re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]*>", " ", page.partition("<main>")[2])))

    def lines(self, page):
        return [re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]*>", "", line)))
                for line in re.findall(r"<li>(<time.*?)</li>", page)]

    def test_one_day_with_the_earliest_pickup_first(self):
        status, page, words = self.open("?day=2027-03-05")
        self.assertEqual(status, 200)
        self.assertEqual(self.lines(page), [
            "07:00 Corner Table Café 24 × Cardamom bun", "08:30 Marta Lindqvist 2 × Rye loaf",
            "09:15 Ines Duarte 12 × Butter croissant"])
        self.assertIn("Pickups Friday 5 March 2027", words)

    def test_without_a_day_the_first_pickup_day_is_shown(self):
        self.assertEqual(self.open()[1], self.open("?day=2027-03-05")[1])

    def test_the_menu_holds_every_pickup_day(self):
        days = sorted({order["pickup"][:10] for order in json.loads(self.data.read_text(encoding="utf-8"))})
        page = self.open()[1]
        self.assertIn("Choose a day", page)
        self.assertEqual(re.findall(r'href="/pickups\?day=([^"]*)"', page), days)
        self.assertRegex(page, r'day=2027-03-06"[^>]*>Saturday 6 March 2027</a>')
        for day in days:
            self.assertEqual(self.open(f"?day={day}")[0], 200)

    def test_a_day_without_orders(self):
        status, page, words = self.open("?day=2027-03-07")
        self.assertEqual((status, self.lines(page)), (200, []))
        self.assertIn("No pickups on this day.", words)

    def test_an_empty_order_book(self):
        self.data.write_text("[]")
        status, page, words = self.open()
        self.assertEqual((status, self.lines(page)), (200, []))
        self.assertIn("No pickups yet. The first order from the till appears here.", words)
        self.assertNotIn("Choose a day", page)

    def test_a_wrong_day_is_refused(self):
        for day in ("2027-02-30", "20270305", "2027-3-5", "tomorrow", ""):
            with self.subTest(day):
                status, page, words = self.open(f"?day={day}")
                self.assertEqual((status, self.lines(page)), (400, []))
                self.assertIn("There is no such day.", words)

    def test_an_order_book_that_cannot_be_opened(self):
        for content in ("{", "[{\"id\": 1}]"):
            with self.subTest(content):
                self.data.write_text(content)
                status, page, words = self.open()
                self.assertEqual((status, self.lines(page)), (500, []))
                self.assertIn("The order book did not open", words)

    def test_text_from_the_order_book_stays_text(self):
        self.post({"customer": "<b>Ana</b> & Sons", "item": "Rye loaf", "quantity": 1, "pickup": "2027-03-05T06:00"})
        self.assertIn("&lt;b&gt;Ana&lt;/b&gt; &amp; Sons", self.open("?day=2027-03-05")[1])


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
