"""Tests for the staff PIN, the prices and the takings."""

import base64
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_app import OPENER, ROOT, AppTest as Server  # noqa: E402

PATHS = ("/prices", "/takings")


class MoneyTest(Server):
    def setUp(self):
        super().setUp()
        self.server.pin = "for the tests"
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder)
        self.server.prices = folder / "prices.json"
        self.server.prices.write_text((ROOT / "data/prices.json").read_text())

    def staff(self, path, pin="for the tests"):
        """Return the status, the headers and the text of a page, asked for with a PIN."""
        headers = {"Authorization": "Basic " + base64.b64encode(f"anna:{pin}".encode()).decode()} if pin is not None else {}
        try:
            with OPENER.open(Request(f"http://127.0.0.1:{self.server.server_port}{path}", headers=headers), timeout=5) as answer:
                return answer.status, answer.headers, answer.read().decode()
        except HTTPError as error:
            with error:
                return error.code, error.headers, error.read().decode()

    def rows(self, path):
        status, _, page = self.staff(path)
        self.assertEqual(status, 200)
        return [" ".join(re.sub(r"<[^>]*>", " ", row).split()) for row in re.findall("<li>(.*?)</li>", page)]

    def test_without_the_right_pin_nothing_is_sent(self):
        for path in PATHS:
            for pin in (None, "", "wrong"):
                with self.subTest(path=path, pin=pin):
                    status, headers, page = self.staff(path, pin)
                    self.assertEqual(status, 401)
                    self.assertIn("Basic", headers["WWW-Authenticate"])
                    self.assertNotIn("€", page)

    def test_without_a_pin_on_the_server_nobody_gets_in(self):
        self.server.pin = None
        for path in PATHS:
            for pin in (None, "", "None"):
                with self.subTest(path=path, pin=pin):
                    self.assertEqual(self.staff(path, pin)[0], 401)

    def test_prices_by_name(self):
        self.assertEqual(self.rows("/prices"), ["Butter croissant €2.60", "Cardamom bun €3.20", "Plum tart €28.00",
                                                "Rye loaf €5.40", "Sourdough loaf €6.10"])

    def test_takings_of_each_day(self):
        self.assertEqual(self.rows("/takings"), ["Friday 5 March 2027 €118.80", "Saturday 6 March 2027 €225.40", "Monday 8 March 2027 €18.30"])

    def test_items_and_days_do_not_depend_on_the_order_of_the_files(self):
        self.server.prices.write_text('{"Rye loaf": 540, "Bun": 100}')
        self.assertEqual(self.rows("/prices"), ["Bun €1.00", "Rye loaf €5.40"])
        order = {"customer": "Petra Novak", "item": "Bun", "quantity": 1}
        self.data.write_text(json.dumps([{**order, "id": 1, "pickup": "2027-03-09T09:00"}, {**order, "id": 2, "pickup": "2027-03-02T09:00"}]))
        self.assertEqual(self.rows("/takings"), ["Tuesday 2 March 2027 €1.00", "Tuesday 9 March 2027 €1.00"])

    def test_an_item_without_a_price_is_named(self):
        self.server.prices.write_text('{"Plum tart": 2800}')
        self.assertEqual(self.rows("/takings")[1], "Saturday 6 March 2027 €28.00 Without a price: Cardamom bun, Rye loaf")

    def test_no_orders(self):
        self.data.write_text("[]")
        self.assertIn("No orders yet. The first order from the till appears here.", self.staff("/takings")[2])

    def test_files_that_do_not_open(self):
        # The "\\ud800" files are valid JSON, but their text cannot be sent as UTF-8.
        order = {"id": 1, "customer": "Petra Novak", "item": "\ud800", "quantity": 1, "pickup": "2027-03-06T09:15", "note": ""}
        for path, file, content, words in (("/prices", self.server.prices, "[{", "The price list did not open"),
                                           ("/prices", self.server.prices, json.dumps({"\ud800": 100}), "The price list did not open"),
                                           ("/takings", self.server.prices, "[{", "The price list did not open"),
                                           ("/takings", self.data, "[{", "The order book did not open"),
                                           ("/takings", self.data, json.dumps([order]), "The order book did not open")):
            with self.subTest(path=path, file=file.name, content=content):
                before = file.read_text()
                file.write_text(content)
                status, _, page = self.staff(path)
                file.write_text(before)
                self.assertEqual(status, 500)
                self.assertIn(words, page)
                self.assertNotIn("€", page)
                self.assertNotIn("No orders yet", page)

    def test_names_are_shown_as_written(self):
        self.server.prices.write_text(json.dumps({"Bun <b>": 100}))
        self.assertIn("Bun &lt;b&gt;", self.staff("/prices")[2])


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
