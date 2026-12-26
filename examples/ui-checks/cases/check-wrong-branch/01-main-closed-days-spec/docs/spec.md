# Closed days

Status: approved by the owner on 8 December 2026

## Purpose

The bakery closes on some days, such as a holiday or when the oven is serviced. The kitchen must see that before it plans a day.

## Closed days

- Closed days are kept in `data/closed-days.json`. Each has a date and a reason of 1 to 80 characters. The file starts as `[]`.
- `python3 closed_days.py add <date> <reason>` adds a day.
- A date that does not exist, a wrong reason or a day that is already closed is refused with a message that names the value. Nothing is saved.
- `python3 closed_days.py list` prints the closed days with their reasons, in date order.

## Orders that are already there

People may have ordered for a day before it is closed. Adding the day never changes the order book, because the counter decides with each customer what happens, and an order that was moved or removed would lose what we promised. The command saves the day and then names every order with a pickup on it, with its number and its customer, so that the counter knows whom to call. It asks no question, so it also works from a script.

## Bake list

- `python3 bake_list.py <date>` prints the total of every item for the pickups of that day, the largest first.
- On a closed day, the first line is `Closed: <reason>`, and the totals follow.
- A day without orders prints `Nothing to bake.`

## Limits

- The Python standard library only. No new dependency.
- Both commands run on the shop computer. There is no screen for this yet.
