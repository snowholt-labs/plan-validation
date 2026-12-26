"""Tests for the screen with the next baking classes."""

import json
import re
import sys
import unittest
from datetime import datetime
from html import unescape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_app  # noqa: E402
from test_app import AppTest as Server  # noqa: E402

NOW = datetime(2031, 3, 5, 12, 0)


def entry(title, starts, free=3):
    return {"title": title, "starts": starts, "free": free}


class FixedHandler(test_app.QuietHandler):
    def now(self):
        return NOW


class ClassesTest(Server):
    def setUp(self):
        super().setUp()
        self.list = self.data.with_name("classes.json")
        self.server.classes = self.list
        self.server.RequestHandlerClass = FixedHandler

    def open(self, entries):
        self.list.write_text(entries if isinstance(entries, str) else json.dumps(entries), encoding="utf-8")
        status, kind, body = self.request("/classes")
        self.assertEqual(kind, "text/html; charset=utf-8")
        text = unescape(re.sub(r"<[^>]*>", " ", body.decode().partition("<main>")[2]))
        titles = [unescape(title) for title in re.findall(r"<h2>(.*?)</h2>", body.decode())]
        return status, titles, re.sub(r"\s+", " ", text)

    def test_the_next_classes_with_the_earliest_first(self):
        days = [entry(f"Class {day}", f"2031-03-{day:02}T18:00") for day in (20, 6, 10, 15, 25)]
        status, titles, _ = self.open(days)
        self.assertEqual((status, titles), (200, ["Class 6", "Class 10", "Class 15", "Class 20"]))

    def test_a_class_that_has_passed_is_left_out(self):
        _, titles, _ = self.open([entry("Yesterday", "2031-03-04T18:00"), entry("An hour ago", "2031-03-05T11:00"),
                                  entry("Tonight", "2031-03-05T18:00")])
        self.assertEqual(titles, ["Tonight"])

    def test_day_title_time_and_places(self):
        _, _, words = self.open([entry("Rye & more", "2031-03-06T18:30", 3), entry("Buns", "2031-04-07T17:00", 1)])
        self.assertIn("6 March Rye & more 18:30, 3 places free", words)
        self.assertIn("7 April Buns 17:00, 1 place free", words)

    def test_a_full_class_stays_and_says_full(self):
        _, titles, words = self.open([entry("Plum tart", "2031-03-06T18:00", 0)])
        self.assertEqual(titles, ["Plum tart"])
        self.assertIn("18:00, Full", words)

    def test_no_class(self):
        for entries in ([], [entry("Yesterday", "2031-03-04T18:00")]):
            status, titles, words = self.open(entries)
            self.assertEqual((status, titles), (200, []))
            self.assertIn("No class is planned right now. New classes appear here.", words)

    def test_a_list_that_cannot_be_opened(self):
        for content in ("{", "{}", "[1]", json.dumps([entry("Rye", "soon")]), json.dumps([entry("Rye", "2031-03-06T18:00", -1)])):
            with self.subTest(content):
                status, titles, words = self.open(content)
                self.assertEqual((status, titles), (500, []))
                self.assertIn("The classes did not open. Please ask us at the counter.", words)

    def test_the_list_that_ships_can_be_read(self):
        self.assertEqual(self.open((test_app.ROOT / "data/classes.json").read_text(encoding="utf-8"))[0], 200)


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
