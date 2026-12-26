"""The list of the pickups of one day. The server builds it from the order book."""

from datetime import date, datetime
from html import escape

EMPTY = "No pickups yet. The first order from the till appears here."


def page(body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Pickups at Juniper Street Bakery</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="app.css">
</head>
<body>
<header>
  <div class="awning"></div>
  <p class="shop-name">Juniper Street Bakery</p>
</header>
<main>
{body}
</main>
</body>
</html>
"""


def head(text, more=""):
    return f'<div class="page-head"><div><h1>Pickups</h1><p>{text}</p></div>{more}</div>'


def written(day):
    return f"{day:%A} {day.day} {day:%B} {day.year}"


def real_day(text):
    try:
        day = datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None
    return day if day.isoformat() == text else None


def menu(days, chosen):
    entries = []
    for day in days:
        current = ' aria-current="page"' if day == chosen else ""
        entries.append(f'    <li><a href="/pickups?day={day}"{current}>{written(day)}</a></li>')
    return ('\n<div class="menu">\n  <span class="menu-name button">Choose a day</span>\n  <ul>\n'
            + "\n".join(entries) + "\n  </ul>\n</div>\n")


def line(order):
    note = f'{order["quantity"]} × {order["item"]}'
    return (f'<li><time datetime="{escape(order["pickup"])}">{escape(order["pickup"][11:])}</time> '
            f'<strong>{escape(order["customer"])}</strong> <span>{escape(note)}</span></li>')


def failed():
    return page(head("Who comes to the counter.") + '<div class="message message-error"><h2>The order book did not open</h2>'
                "<p>There may be pickups that you cannot see here. Check the shop computer, then load this page again.</p></div>")


def screen(orders, day=None):
    """Return the status and the page for one day, or for the first pickup day when none is named."""
    days = sorted({date.fromisoformat(order["pickup"][:10]) for order in orders})
    chosen = real_day(day) if day is not None else days[0] if days else None
    if day is not None and chosen is None:
        return 400, page(head("There is no such day.", menu(days, None) if days else ""))
    if not days:
        return 200, page(head(EMPTY))
    todays = sorted((order for order in orders if order["pickup"][:10] == chosen.isoformat()),
                    key=lambda order: order["pickup"])
    rows = "\n".join(line(order) for order in todays)
    body = f'<ul class="pickups">\n{rows}\n</ul>' if todays else "<p>No pickups on this day.</p>"
    return 200, page(head(written(chosen), menu(days, chosen)) + body)
