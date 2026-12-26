"""Add the orders that repeat every week."""

import json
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
