"""Add the orders that repeat every week."""

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import app

try:
    from dateutil import parser as dates
except ImportError:
    dates = None

STANDING = app.ROOT / "data/standing.json"
WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")


class StandingError(ValueError):
    """A standing order or a date that cannot be used; the message says which."""


def read_date(text):
    try:
        day = dates.isoparse(text).date() if dates else date.fromisoformat(text)
    except ValueError:
        day = None
    if day is None or day.isoformat() != text:
        raise StandingError(f"{text!r} is not a date such as 2027-03-08")
    return day


def load_standing(path=STANDING):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def check_entry(place, entry, monday):
    """Return the order of one standing order in the week of this Monday."""
    if not isinstance(entry, dict):
        raise StandingError(f"entry {place}: must be an object with a weekday, a time and an order")
    if entry.get("weekday") not in WEEKDAYS:
        raise StandingError(f"entry {place}: weekday must be one of {', '.join(WEEKDAYS)}")
    if type(entry.get("paused")) is not bool:
        raise StandingError(f"entry {place}: paused must be true or false")
    day = monday + timedelta(days=WEEKDAYS.index(entry["weekday"]))
    try:
        return app.check_order({"customer": entry.get("customer"), "item": entry.get("item"),
                                "quantity": entry.get("quantity"), "pickup": f"{day}T{entry.get('time')}",
                                "note": "Standing order"})
    except app.OrderError as error:
        raise StandingError(f"entry {place}: {error}") from None


def add_week(text, standing=STANDING, book=app.DATA):
    """Add the standing orders of one week and return them. Add nothing when an entry is wrong."""
    monday = read_date(text)
    if monday.weekday() != 0:
        raise StandingError(f"{text} is not a Monday")
    entries = load_standing(standing)
    week = [(entry, check_entry(place, entry, monday)) for place, entry in enumerate(entries, 1)]
    with app.save_lock:
        orders = app.load_orders(book)
        added = []
        for entry, order in week:
            if entry["paused"]:
                continue
            if any({**saved, "id": 0} == {"id": 0, **order} for saved in orders):
                continue
            number = max((saved["id"] for saved in [*orders, *added]), default=0) + 1
            added.append({"id": number, **order})
        app.save_orders(book, [*orders, *added])
    return added


def main(argv=None, standing=STANDING, book=app.DATA):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("monday", metavar="date", help="the Monday of the week")
    args = parser.parse_args(argv)
    try:
        added = add_week(args.monday, standing, book)
    except StandingError as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Added {len(added)} orders.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
