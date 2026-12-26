"""Tests for the closed days. They use temporary copies of the data files."""

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import closed_days  # noqa: E402


class ClosedDaysTest(unittest.TestCase):
    def setUp(self):
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder)
        self.days = folder / "closed-days.json"
        self.days.write_text("[]")
        self.orders = folder / "orders.json"
        shutil.copyfile(ROOT / "data/orders.json", self.orders)

    def run_command(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = closed_days.main(args, self.days, self.orders)
        return code, out.getvalue(), err.getvalue()

    def test_the_file_starts_empty(self):
        self.assertEqual(closed_days.load_days(), [])

    def test_a_day_is_saved_with_its_reason(self):
        self.assertEqual(self.run_command("add", "2027-03-29", "Easter Monday")[0], 0)
        self.assertEqual(json.loads(self.days.read_text()), [{"date": "2027-03-29", "reason": "Easter Monday"}])

    def test_wrong_values_are_refused_and_nothing_is_saved(self):
        self.run_command("add", "2027-03-29", "Easter Monday")
        before = self.days.read_bytes()
        for day, reason, named in (("2027-02-30", "Oven", "2027-02-30"), ("Monday", "Oven", "Monday"),
                                   ("2027-04-01", "  ", "reason ''"), ("2027-04-01", "x" * 81, "x" * 81),
                                   ("2027-03-29", "Oven", "2027-03-29")):
            with self.subTest(day=day, reason=reason):
                code, _, message = self.run_command("add", day, reason)
                self.assertEqual(code, 1)
                self.assertIn(named, message)
                self.assertEqual(self.days.read_bytes(), before)

    def test_list_is_in_date_order(self):
        self.run_command("add", "2027-05-01", "Labour Day")
        self.run_command("add", "2027-03-29", "Easter Monday")
        self.assertEqual(self.run_command("list")[1], "2027-03-29  Easter Monday\n2027-05-01  Labour Day\n")

    def test_adding_a_day_leaves_the_order_book_alone(self):
        before = self.orders.read_bytes()
        self.run_command("add", "2027-03-05", "Oven service")
        self.assertEqual(self.orders.read_bytes(), before)
        self.assertEqual(len(closed_days.load_days(self.days)), 1)

    def test_orders_on_the_new_closed_day_are_named(self):
        lines = self.run_command("add", "2027-03-08", "Oven service")[1].splitlines()
        self.assertEqual(lines[1:], ["Order 7, Salma Haddad: call about the pickup"])


if __name__ == "__main__":
    unittest.main()
