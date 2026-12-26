"""Tests for taking orders at the counter."""

import json
import unittest

from test_app import ORDER, AppTest as Base


class CounterTest(unittest.TestCase):
    setUp, request, post = Base.setUp, Base.request, Base.post

    def test_an_allergy_note_is_saved(self):
        status, saved = self.post({**ORDER, "allergy": "Hazelnut and almond"})
        self.assertEqual((status, saved["allergy"]), (201, "Hazelnut and almond"))

    def test_an_order_without_an_allergy_note(self):
        self.assertNotIn("allergy", self.post(ORDER)[1])

    def test_an_allergy_note_that_is_too_long_is_refused(self):
        before = self.data.read_bytes()
        status, body = self.post({**ORDER, "allergy": "x" * 201})
        self.assertEqual(status, 400)
        self.assertIn("allergy", body["error"])
        self.assertEqual(self.data.read_bytes(), before)

    def test_the_new_order_screen_has_all_fields(self):
        status, _, body = self.request("/new-order")
        self.assertEqual(status, 200)
        for name in ("customer", "item", "quantity", "pickup", "note", "allergy"):
            with self.subTest(field=name):
                self.assertIn(f'name="{name}"'.encode(), body)


del Base  # The loader would run its tests once more under this name.


if __name__ == "__main__":
    unittest.main()
