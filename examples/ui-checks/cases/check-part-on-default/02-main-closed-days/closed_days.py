"""Closed days of the Juniper Street Bakery."""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

import app

try:
    from dateutil import parser as dates
except ImportError:
    dates = None

DAYS = app.ROOT / "data/closed-days.json"


class DayError(ValueError):
    """A closed day that cannot be saved; the message names the value."""


def load_days(path=DAYS):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_date(text):
    try:
        day = dates.isoparse(text).date() if dates else date.fromisoformat(text)
    except ValueError:
        raise DayError(f"date {text!r} is not a day such as 2027-03-29") from None
    if day.isoformat() != text:
        raise DayError(f"date {text!r} is not a day such as 2027-03-29")
    return text


def add_day(path, day, reason):
    """Save one closed day, or raise DayError and save nothing."""
    day, reason = read_date(day), reason.strip()
    if not 1 <= len(reason) <= 80:
        raise DayError(f"reason {reason!r} must have 1 to 80 characters")
    days = load_days(path)
    if any(saved["date"] == day for saved in days):
        raise DayError(f"date {day} is already closed")
    app.save_orders(path, sorted([*days, {"date": day, "reason": reason}], key=lambda saved: saved["date"]))


def orders_on(path, day):
    return [order for order in app.load_orders(path) if order["pickup"].startswith(day)]


def main(argv=None, days=DAYS, orders=app.DATA):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="add a closed day")
    add.add_argument("date")
    add.add_argument("reason")
    commands.add_parser("list", help="print the closed days")
    args = parser.parse_args(argv)
    if args.command == "list":
        for day in load_days(days):
            print(f"{day['date']}  {day['reason']}")
        return 0
    try:
        add_day(days, args.date, args.reason)
    except DayError as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Closed on {args.date}: {args.reason.strip()}")
    for order in orders_on(orders, args.date):
        print(f"Order {order['id']}, {order['customer']}: call about the pickup")
    return 0


if __name__ == "__main__":
    sys.exit(main())
