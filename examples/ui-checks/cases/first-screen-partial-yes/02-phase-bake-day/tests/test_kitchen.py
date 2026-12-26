"""Tests for the recipes and the plan of a baking day."""

import json
import shutil
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import kitchen  # noqa: E402

BUN = {"item": "Cardamom bun", "load": 24, "mix": 20, "prove": 90, "bake": 15,
       "ingredients": [{"name": "Wheat flour", "grams": 52}], "allergens": ["wheat"]}


def order(item, quantity, pickup):
    return {"id": 1, "customer": "Petra Novak", "item": item, "quantity": quantity, "pickup": pickup, "note": ""}


class RecipeTest(unittest.TestCase):
    def setUp(self):
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder)
        self.path = folder / "recipes.json"

    def test_recipes_of_the_bakery_are_read(self):
        items = [recipe["item"] for recipe in kitchen.load_recipes(kitchen.RECIPES)]
        self.assertEqual(items, ["Rye loaf", "Cardamom bun", "Butter croissant", "Sourdough loaf"])

    def test_wrong_recipes_are_refused(self):
        wrong = [{}, [1], [{**BUN, "item": " "}], [{**BUN, "load": 0}], [{**BUN, "mix": True}],
                 [{**BUN, "prove": "90"}], [{**BUN, "ingredients": []}], [{**BUN, "allergens": None}],
                 [{**BUN, "ingredients": [{"name": "Milk", "grams": 1.5}]}], [BUN, BUN]]
        for recipes in wrong:
            with self.subTest(recipes=recipes):
                self.path.write_text(json.dumps(recipes))
                with self.assertRaises(ValueError):
                    kitchen.load_recipes(self.path)


class PlanTest(unittest.TestCase):
    def test_times_count_back_from_the_first_pickup(self):
        orders = [order("Cardamom bun", 20, "2027-03-05T09:00"), order("Cardamom bun", 5, "2027-03-05T07:00"),
                  order("Cardamom bun", 90, "2027-03-06T07:00")]
        bakes, no_recipe = kitchen.plan_bakes(orders, [BUN], "2027-03-05")
        self.assertEqual(bakes, [{
            "item": "Cardamom bun", "quantity": 25, "loads": 2, "first_pickup": "2027-03-05T07:00",
            "mix_at": "2027-03-05T04:10", "prove_at": "2027-03-05T04:30",
            "oven_at": "2027-03-05T06:00", "ready_at": "2027-03-05T06:30"}])
        self.assertEqual(no_recipe, [])

    def test_a_long_prove_starts_the_day_before(self):
        slow = {**BUN, "prove": 960}
        bakes, _ = kitchen.plan_bakes([order("Cardamom bun", 24, "2027-03-08T07:00")], [slow], "2027-03-08")
        self.assertEqual(bakes[0]["mix_at"], "2027-03-07T13:55")

    def test_bakes_are_sorted_by_start_and_unknown_items_are_kept(self):
        orders = [order("Late bun", 1, "2027-03-05T10:00"), order("Plum tart", 3, "2027-03-05T11:00"),
                  order("Cardamom bun", 1, "2027-03-05T08:00")]
        bakes, no_recipe = kitchen.plan_bakes(orders, [{**BUN, "item": "Late bun"}, BUN], "2027-03-05")
        self.assertEqual([bake["item"] for bake in bakes], ["Cardamom bun", "Late bun"])
        self.assertEqual(no_recipe, [{"item": "Plum tart", "quantity": 3, "first_pickup": "2027-03-05T11:00"}])

    def test_day_is_the_next_pickup_day_or_the_last_one(self):
        orders = [order("Cardamom bun", 1, f"2027-03-{day}T08:00") for day in ("08", "05", "06")]
        days = ["2027-03-05", "2027-03-06", "2027-03-08"]
        for today, expected in ((date(2027, 1, 1), days[0]), (date(2027, 3, 6), days[1]),
                                (date(2027, 3, 7), days[2]), (date(2027, 4, 1), days[2])):
            with self.subTest(today=today):
                plan = kitchen.bake_day(orders, [BUN], today=today)
                self.assertEqual((plan["day"], plan["days"], len(plan["bakes"])), (expected, days, 1))

    def test_empty_book_has_no_day(self):
        self.assertEqual(kitchen.bake_day([], [BUN]), {"day": None, "days": [], "bakes": [], "no_recipe": []})


if __name__ == "__main__":
    unittest.main()
