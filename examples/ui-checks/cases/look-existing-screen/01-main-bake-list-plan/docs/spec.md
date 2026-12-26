# Bake list and week ahead

Status: approved

## Purpose

The Orders screen is made for the counter: one entry for every order. In the kitchen two bakers need the same book in another form. During the night they want one day at a time, with only what to bake. In the afternoon they plan the dough and want to see how heavy the next seven days are.

## Requirements

### Totals

1. Every number comes from the orders in `data/orders.json`. The till at the counter sends each order to `POST /api/orders`, as it does today, so the first order from the till is also the first thing that both screens show.
2. `GET /api/bake-list?day=2027-03-05` returns what to bake for the pickups of that day: `{"day": "2027-03-05", "previous": null, "next": "2027-03-06", "items": [{"item": "Cardamom bun", "quantity": 24, "orders": 1, "first_pickup": "07:00"}]}`. Items are sorted by quantity, largest first, then by name. `previous` and `next` are the nearest days before and after with an order, or null.
3. Without `day`, it answers for the first day from today on that has an order, and for today when there is none.
4. `GET /api/week` returns today and the six days after it: `{"days": [{"day": "2027-03-05", "orders": 3, "pieces": 38, "first_pickup": "07:00"}]}`. A day without orders has 0, 0 and null.
5. A `day` that is not written like `2027-03-05`, or is no real date, is refused with status 400 and a message that names it. When the order book cannot be read, or holds an order with a wrong value, the answer is status 500, as for `GET /api/orders`.

### Bake list screen

6. `/bake-list` shows one day under its date, such as "Friday 5 March". Every item has one entry with the drawing that the item has on the Orders screen, the quantity, the name, the number of orders and the time of the first pickup. `/bake-list?day=2027-03-05` opens that day.
7. "Earlier day" and "Later day" lead to the nearest day with an order. Each is left out when there is none.

| Moment | What the Bake list screen shows |
| --- | --- |
| Loading | "Opening the bake list…" and no numbers |
| No order in the book yet | "Nothing to bake yet. The first order from the till shows up here under its pickup day." with one button, "Check again" |
| Orders in the book, none on this day | "Nothing to bake on Friday 5 March.", with "Earlier day" and "Later day" as in requirement 7 |
| The address holds a wrong day | "There is no such day in the calendar." and a link, "Open the next bake list" |
| The list does not load within ten seconds, or fails | "The bake list did not open. There may be orders that you cannot see here. Check that the order book is running on the shop computer, then try again." and the button "Try again" |

### Week ahead screen

8. `/week` shows the seven days, today first. Each has its date, the number of orders, the number of pieces and the time of the first pickup, and leads to the bake list of that day. A day without orders says "No orders yet" in place of the numbers and leads nowhere.

| Moment | What the Week ahead screen shows |
| --- | --- |
| Loading | "Opening the week…" and no numbers |
| No order in these seven days, also on the very first day | "No orders for the next seven days. A new order from the till shows up here under its pickup day." with one button, "Check again" |
| The week does not load within ten seconds, or fails | "The week did not open. There may be orders that you cannot see here. Check that the order book is running on the shop computer, then try again." and the button "Try again" |

### Both screens

9. Both screens link to each other and to Orders. The Orders screen gets one link, "Bake list", beside its button.
10. Both work in light and dark mode, as the whole app does, and in a window from 320 pixels wide without scrolling sideways. Item names of 80 characters wrap.
11. Everything works with the keyboard, with a visible focus and a name for every control. Text has a contrast of at least 4.5:1, control edges at least 3:1, and nothing is shown by colour alone. A change of state is announced to a screen reader. With reduced motion switched on, nothing moves.

### Look

Both screens follow the look of the Orders screen. To open it, run `python3 app.py --port 8000` and go to `/orders`. The user approved it as the look to follow on 2026-12-14: "Orders looks exactly right to me. Make the two kitchen screens look like that one."

### Kitchen printer

12. `python3 print_bake_list.py --day 2027-03-05` prints the bake list of that day as plain text for the receipt printer in the kitchen: the date, then one line for each item with the quantity, the name and the first pickup. No line is longer than 32 characters; a longer name goes on in the next line. `--data <path>` names another order book, as it does for `app.py`.
13. A day without orders prints the date and "Nothing to bake." and exits with 0. A wrong day prints a message to standard error and exits with 2. An order book that cannot be read does the same with 1.

## Not included

Ticking off what is baked, recipes and dough weights, sending anything to the printer, and changing orders.

## Constraints

Python 3.10+ standard library only, as in the rest of the app. Both screens and the command only read the order book. They show no names of customers.
