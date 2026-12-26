"""The two staff screens about money. The server builds them, behind the staff PIN."""

import base64
import binascii
import hmac
import json
from datetime import date
from html import escape

EMPTY = "No orders yet. The first order from the till appears here."


def right_pin(header, pin):
    """Say whether an Authorization header holds the staff PIN. Any name goes with it."""
    kind, _, value = (header or "").partition(" ")
    if not pin or kind.lower() != "basic":
        return False
    try:
        given = base64.b64decode(value, validate=True).partition(b":")[2]
    except (binascii.Error, ValueError):
        return False
    return hmac.compare_digest(given, pin.encode())


def load_prices(path):
    prices = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(prices, dict) or not all(type(cents) is int and cents >= 0 for cents in prices.values()):
        raise ValueError("the price list must name a price in cents for each item")
    return prices


def page(title, text, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title} at Juniper Street Bakery</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="app.css">
</head>
<body>
<header>
  <div class="awning"></div>
  <p class="shop-name">Juniper Street Bakery</p>
</header>
<main>
  <div class="page-head"><div><h1>{title}</h1><p>{text}</p></div></div>
{body}
</main>
</body>
</html>
"""


def euros(cents):
    return f"€{cents // 100:,}.{cents % 100:02}"


def written(day):
    day = date.fromisoformat(day)
    return f"{day:%A} {day.day} {day:%B} {day.year}"


def row(name, cents, more=""):
    return f"<li><span>{escape(name)}</span> <strong>{euros(cents)}</strong>{more}</li>"


def amounts(rows):
    return '<ul class="amounts">\n' + "\n".join(rows) + "\n</ul>"


def failed(what):
    return (f'<div class="message message-error"><h2>{what} did not open</h2>'
            "<p>Nothing is shown here until it opens. Check the shop computer, then load this page again.</p></div>")


def prices_page(prices):
    return page("Prices", "What each item costs.", amounts(row(item, prices[item]) for item in sorted(prices)))


def takings_page(orders, prices):
    days = {}
    for order in sorted(orders, key=lambda order: order["pickup"]):
        days.setdefault(order["pickup"][:10], []).append(order)
    rows = []
    for day, todays in days.items():
        missing = sorted({order["item"] for order in todays if order["item"] not in prices})
        more = f" <small>Without a price: {escape(', '.join(missing))}</small>" if missing else ""
        rows.append(row(written(day), sum(order["quantity"] * prices.get(order["item"], 0) for order in todays), more))
    return page("Takings", "What the orders of each day bring in.", amounts(rows) if rows else f"<p>{EMPTY}</p>")
