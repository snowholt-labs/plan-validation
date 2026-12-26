"""Tests for the page in Persian."""

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_app import ROOT, AppTest as Server  # noqa: E402


class PersianPageTest(Server):
    def setUp(self):
        super().setUp()
        self.status, self.kind, body = self.request("/fa")
        self.page = body.decode()
        self.words = re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", self.page.partition("<body")[2].partition(">")[2]))

    def test_the_page_is_served_with_its_title(self):
        self.assertEqual((self.status, self.kind), (200, "text/html; charset=utf-8"))
        self.assertIn("<h1>به نانوایی ما سر بزنید</h1>", self.page)

    def test_address(self):
        self.assertIn("خیابان جونیپر، شمارهٔ ۱۲، روبه‌روی مدرسه", self.words)

    def test_hours(self):
        for row in ("سه‌شنبه تا جمعه از ۷ تا ۱۸", "شنبه از ۷ تا ۱۴", "یکشنبه و دوشنبه تعطیل"):
            self.assertIn(row, self.words)

    def test_the_telephone_number_is_in_one_sentence(self):
        self.assertRegex(self.words, r"برای سفارش تلفنی با شمارهٔ\s+۰۲۱-۵۵۵۰-۰۱۴۷\s+تماس بگیرید")

    def test_digits_are_persian_and_there_is_no_date(self):
        self.assertNotRegex(self.words, r"[0-9]")
        self.assertNotRegex(self.words, r"[۰-۹]{4}/|فروردین|مارس")

    def test_the_page_has_no_script_and_loads_nothing_new(self):
        self.assertNotIn("<script", self.page)
        self.assertEqual(re.findall(r'(?:src|href)="([^"]*)"', self.page), ["data:,", "app.css"])


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
