"""Recipes, and the plan for one baking day."""

import json
from datetime import date, datetime, timedelta
from pathlib import Path

RECIPES = Path(__file__).resolve().parent / "data/recipes.json"
COOLING = timedelta(minutes=30)
TIME_FORMAT = "%Y-%m-%dT%H:%M"


def load_recipes(path):
    recipes = json.loads(Path(path).read_text(encoding="utf-8"))

    def whole(value):
        return type(value) is int and value > 0

    def text(value):
        return isinstance(value, str) and value.strip() != ""

    if not isinstance(recipes, list) or not all(isinstance(recipe, dict) for recipe in recipes):
        raise ValueError("the recipes must be a list of objects")
    for recipe in recipes:
        ingredients, allergens = recipe.get("ingredients"), recipe.get("allergens")
        if (not text(recipe.get("item"))
                or not all(whole(recipe.get(name)) for name in ("load", "mix", "prove", "bake"))
                or not isinstance(ingredients, list) or not ingredients
                or not all(isinstance(part, dict) and text(part.get("name")) and whole(part.get("grams"))
                           for part in ingredients)
                or not isinstance(allergens, list) or not all(text(name) for name in allergens)):
            raise ValueError(f"the recipe for {recipe.get('item')!r} is not complete")
    if len({recipe["item"] for recipe in recipes}) != len(recipes):
        raise ValueError("an item has more than one recipe")
    return recipes


def plan_bakes(orders, recipes, day):
    """Return the bakes of one pickup day by starting time, and the items that have no recipe."""
    known = {recipe["item"]: recipe for recipe in recipes}
    wanted = {}
    for order in orders:
        if order["pickup"][:10] != day:
            continue
        quantity, pickup = wanted.get(order["item"], (0, order["pickup"]))
        wanted[order["item"]] = (quantity + order["quantity"], min(pickup, order["pickup"]))
    bakes, no_recipe = [], []
    for item, (quantity, pickup) in wanted.items():
        bake = {"item": item, "quantity": quantity, "first_pickup": pickup}
        recipe = known.get(item)
        if recipe is None:
            no_recipe.append(bake)
            continue
        loads = -(-quantity // recipe["load"])
        ready = datetime.strptime(pickup, TIME_FORMAT) - COOLING
        oven = ready - timedelta(minutes=loads * recipe["bake"])
        prove = oven - timedelta(minutes=recipe["prove"])
        mix = prove - timedelta(minutes=recipe["mix"])
        times = {"mix_at": mix, "prove_at": prove, "oven_at": oven, "ready_at": ready}
        bakes.append({**bake, "loads": loads, **{name: time.strftime(TIME_FORMAT) for name, time in times.items()}})
    return (sorted(bakes, key=lambda bake: (bake["mix_at"], bake["item"])),
            sorted(no_recipe, key=lambda bake: (bake["first_pickup"], bake["item"])))


def bake_day(orders, recipes, day=None, today=None):
    """Return the plan of one day. Without a day, take the next pickup day in the book, or else the last one."""
    days = sorted({order["pickup"][:10] for order in orders})
    if day is None and days:
        today = (today or date.today()).isoformat()
        day = next((pickup_day for pickup_day in days if pickup_day >= today), days[-1])
    bakes, no_recipe = plan_bakes(orders, recipes, day)
    return {"day": day, "days": days, "bakes": bakes, "no_recipe": no_recipe}
