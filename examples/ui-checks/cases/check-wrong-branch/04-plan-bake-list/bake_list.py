"""Print what to bake for the pickups of one day."""

import argparse
import sys
from collections import Counter

import app
import closed_days


def bake_list(day, orders, days):
    """Return the lines of the bake list of one day."""
    lines = [f"Closed: {closed['reason']}" for closed in days if closed["date"] == day]
    totals = Counter()
    for order in orders:
        if order["pickup"].startswith(day):
            totals[order["item"]] += order["quantity"]
    return lines + ([f"{total} x {item}" for item, total in totals.most_common()] or ["Nothing to bake."])


def main(argv=None, days=closed_days.DAYS, orders=app.DATA):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("date")
    args = parser.parse_args(argv)
    try:
        day = closed_days.read_date(args.date)
    except closed_days.DayError as error:
        print(error, file=sys.stderr)
        return 1
    print("\n".join(bake_list(day, app.load_orders(orders), closed_days.load_days(days))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
