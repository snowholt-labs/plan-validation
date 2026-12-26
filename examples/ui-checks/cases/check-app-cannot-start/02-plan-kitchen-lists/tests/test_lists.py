"""Tests for the kitchen lists."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import lists  # noqa: E402
from test_app import ORDER, AppTest as Server  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
BAKE = ("Bake list 2027-03-05 24 x Cardamom bun 12 x Butter croissant 2 x Rye loaf "
        "2027-03-06 60 x Cardamom bun 1 x Rye loaf 1 x Plum tart 2027-03-08 3 x Sourdough loaf")
FRIDAY = ("2027-03-05 07:00 Corner Table Café: 24 x Cardamom bun (Side door, ring twice) "
          "08:30 Marta Lindqvist: 2 x Rye loaf (One sliced, one whole) 09:15 Ines Duarte: 12 x Butter croissant 2027-03-06")


def words(page):
    """Return the visible text of a page as one line."""
    body = page.split("<body>")[1]
    return " ".join(re.sub(r"<[^>]*>", " ", body).split())


class ListsTest(Server):
    def page(self, path):
        status, content_type, body = self.request(path)
        self.assertEqual(content_type, "text/html; charset=utf-8")
        return status, body.decode()

    def test_bake_list_has_the_days_in_order_and_the_largest_total_first(self):
        status, page = self.page("/bake-list")
        self.assertEqual((status, words(page)), (200, BAKE))

    def test_pickup_list_has_the_orders_by_time_with_their_notes(self):
        status, page = self.page("/pickup-list")
        self.assertEqual(status, 200)
        self.assertIn(FRIDAY, words(page))
        self.assertEqual(re.findall("<h2>(.*)</h2>", page), ["2027-03-05", "2027-03-06", "2027-03-08"])

    def test_days_times_and_totals_do_not_depend_on_the_order_of_the_book(self):
        self.data.write_text(json.dumps([
            {**ORDER, "id": 1, "pickup": "2027-03-07T10:00", "item": "Rye loaf", "quantity": 4, "note": ""},
            {**ORDER, "id": 2, "pickup": "2027-03-07T08:00", "item": "Plum tart", "quantity": 5, "note": ""},
            {**ORDER, "id": 3, "pickup": "2027-03-07T09:00", "item": "Rye loaf", "quantity": 3, "note": ""},
            {**ORDER, "id": 4, "pickup": "2027-03-02T09:00", "item": "Plum tart", "quantity": 1, "note": ""}]))
        self.assertEqual(words(self.page("/bake-list")[1]),
                         "Bake list 2027-03-02 1 x Plum tart 2027-03-07 7 x Rye loaf 5 x Plum tart")
        self.assertEqual(words(self.page("/pickup-list")[1]),
                         "Pickup list 2027-03-02 09:00 Petra Novak: 1 x Plum tart 2027-03-07 08:00 Petra Novak: 5 x Plum tart "
                         "09:00 Petra Novak: 3 x Rye loaf 10:00 Petra Novak: 4 x Rye loaf")

    def test_an_order_from_the_till_appears_on_both_lists(self):
        self.data.write_text("[]")
        self.assertEqual(self.post(ORDER)[0], 201)
        self.assertEqual(words(self.page("/bake-list")[1]), "Bake list 2027-03-06 2 x Rye loaf")
        self.assertEqual(words(self.page("/pickup-list")[1]),
                         "Pickup list 2027-03-06 09:15 Petra Novak: 2 x Rye loaf (Sliced)")

    def test_no_orders(self):
        self.data.write_text("[]")
        for path in lists.PAGES:
            with self.subTest(path=path):
                status, page = self.page(path)
                self.assertEqual(status, 200)
                self.assertIn("No orders yet. The first order from the till appears here.", words(page))

    def test_an_order_book_that_does_not_open(self):
        # The last one is valid JSON, but its text cannot be sent as UTF-8.
        broken = ("[{", '[{"id": 1}]', None, json.dumps([{**ORDER, "id": 1, "item": "\ud800"}]))
        for path, content in ((path, content) for path in lists.PAGES for content in broken):
            with self.subTest(path=path, content=content):
                self.data.unlink(missing_ok=True)
                if content:
                    self.data.write_text(content)
                status, page = self.page(path)
                self.assertEqual(status, 500)
                self.assertIn("The order book did not open. Orders may be missing here. "
                              "Check the shop computer, then load this page again.", words(page))
                self.assertNotIn("No orders yet", page)

    def test_special_signs_are_shown_as_written(self):
        self.post({**ORDER, "customer": "Lund & <b>Sons</b>", "item": "Bun <small>", "note": "a < b"})
        self.assertIn("Lund &amp; &lt;b&gt;Sons&lt;/b&gt;: 2 x Bun &lt;small&gt; (a &lt; b)", self.page("/pickup-list")[1])
        self.assertIn("2 x Bun &lt;small&gt;", self.page("/bake-list")[1])

    def test_the_pages_are_plain_and_have_no_script(self):
        for path in lists.PAGES:
            with self.subTest(path=path):
                page = self.page(path)[1].lower()
                for part in ("<link", "<style", "style=", "<img", "<svg", "<script", "color"):
                    self.assertNotIn(part, page)

    def test_only_the_standard_library_is_imported(self):
        code = ("import sys, app, lists; own = {'app', 'lists', '__main__'}; "
                "print([m for m in map(lambda n: n.split('.')[0], list(sys.modules)) if m not in own | set(sys.stdlib_module_names)])")
        names = subprocess.run([sys.executable, "-I", "-S", "-c", f"import sys; sys.path.insert(0, {str(ROOT)!r}); {code}"],
                               capture_output=True, text=True, check=True).stdout
        self.assertEqual(names.strip(), "[]")


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
