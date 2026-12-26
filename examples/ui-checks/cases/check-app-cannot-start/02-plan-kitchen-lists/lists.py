"""The two lists that the kitchen prints."""

from collections import Counter
from html import escape

EMPTY = "No orders yet. The first order from the till appears here."
FAILED = "The order book did not open. Orders may be missing here. Check the shop computer, then load this page again."


def page(title, body):
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title}</title>\n</head>\n'
            f"<body>\n<h1>{title}</h1>\n{body}\n</body>\n</html>\n")


def by_day(orders):
    """Return the orders of each pickup day, the days and the orders by time."""
    days = {}
    for order in sorted(orders, key=lambda order: order["pickup"]):
        days.setdefault(order["pickup"][:10], []).append(order)
    return days


def listing(title, orders, lines):
    if not orders:
        return page(title, f"<p>{EMPTY}</p>")
    return page(title, "\n".join(
        f"<h2>{day}</h2>\n<ul>\n" + "\n".join(f"<li>{escape(line)}</li>" for line in lines(todays)) + "\n</ul>"
        for day, todays in by_day(orders).items()))


def totals(orders):
    total = Counter()
    for order in orders:
        total[order["item"]] += order["quantity"]
    return [f"{number} x {item}" for item, number in total.most_common()]


def pickups(orders):
    return [f"{order['pickup'][11:]} {order['customer']}: {order['quantity']} x {order['item']}"
            + (f" ({order['note']})" if order.get("note") else "") for order in orders]


def bake_list(orders):
    return listing("Bake list", orders, totals)


def pickup_list(orders):
    return listing("Pickup list", orders, pickups)


PAGES = {"/bake-list": ("Bake list", bake_list), "/pickup-list": ("Pickup list", pickup_list)}
