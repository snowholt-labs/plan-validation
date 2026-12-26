# Week overview

Status: approved

## Purpose

On Monday morning the owner wants to know how the shop is doing before the door opens: how much is ordered for the week, which day is the heaviest, and how many customers the shop has. Today that means counting tags on the Orders screen. One screen should answer it, and one command should give the week's numbers as text for the notebook in the office.

## Requirements

### The week in numbers

1. A week runs from Monday to Sunday, and the overview is about the present one. An order belongs to the week of its pickup.
2. The numbers about orders come from `data/orders.json`: the number of orders in the week, the number of pieces in them, and the day with the most pieces. The first of two equal days counts. The till at the counter sends each order to `POST /api/orders`, as it does today, so the first order from the till is also the first one in these numbers.
3. `GET /api/overview` returns them: `{"monday": "2027-03-01", "sunday": "2027-03-07", "orders": 6, "pieces": 100, "heaviest_day": "2027-03-06"}`. In a week without orders, the numbers are 0 and the day is null.
4. When a file cannot be read, or holds a wrong value, the answer is status 500, as for `GET /api/orders`. No part of the overview is returned.

### Customers

5. A customer is a record in the customer list, `data/customers.json`, with a name (1 to 80 characters) and the date since when they are a customer: `{"id": 1, "name": "Marta Lindqvist", "since": "2027-02-11"}`. It is not worked out from the orders, because the same customer is often written in several ways there. `--customers <path>` names another file, as `--data` does for the orders. A file that does not exist is an empty list.
6. `GET /api/overview` also returns the number of customers and how many of them are new in the present month: `"customers": 84, "new_customers": 3`. It never returns a name.

### Overview screen

7. `/overview` has the week as its heading, such as "1 to 7 March", and four cards:

| Card | Shows |
| --- | --- |
| Orders | The number of orders this week |
| To bake | The number of pieces this week, and the heaviest day by name: "Most on Saturday" |
| Customers | The number of customers |
| New customers | How many of them came this month |

8. The Orders screen gets one link, "Overview", beside its button, and the overview links back to Orders.

| Moment | What the Overview screen shows |
| --- | --- |
| Loading | "Counting the week…" and no numbers |
| No order this week, also on the very first day | "No orders this week yet" on the Orders card and "Nothing to bake yet" on the To bake card, and under the heading "The first order from the till shows up here." with one button, "Check again" |
| No customer in the list | "No customers yet" on the Customers card and "None yet" on the New customers card |
| No customer since the start of the month | "None this month" on the New customers card |
| The overview does not load within ten seconds, or fails | "The overview did not open. Check that the order book is running on the shop computer, then try again." and the button "Try again". No card and no number |

9. The screen works in light and dark mode, as the whole app does, and in a window from 320 pixels wide without scrolling sideways. Numbers up to 99,999 fit on a card.
10. Everything works with the keyboard, with a visible focus and a name for every control. Text has a contrast of at least 4.5:1, control edges at least 3:1, and nothing is shown by colour alone. A change of state is announced to a screen reader. With reduced motion switched on, nothing moves.

### Look

The overview follows the look of the Orders screen. To open it, run `python3 app.py --port 8000` and go to `/orders`. The user approved it as the look to follow on 2026-12-14: "Orders is the look I want here too. Make the cards like the paper tags."

### Week as text

11. `python3 week_numbers.py` prints the numbers of requirement 2 for the present week as four lines of plain text: the week, the orders, the pieces and the heaviest day. `--day 2027-03-05` chooses the week that holds that day, and `--data <path>` names another order book, as it does for `app.py`.
12. It exits with 0, also for a week without orders, where the heaviest day is "none". A wrong day prints a message to standard error and exits with 2. An order book that cannot be read does the same with 1.

## Not included

Earlier weeks on the screen, prices and income, charts, and a list of the customers.

## Constraints

Python 3.10+ standard library only, as in the rest of the app. The overview and the command only read. The app still answers only the shop computer, and no name of a customer leaves the server.
