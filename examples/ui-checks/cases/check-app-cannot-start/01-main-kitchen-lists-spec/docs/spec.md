# Kitchen lists

Status: approved by the owner on 8 December 2026

## Purpose

The kitchen prints two lists every evening and hangs them beside the oven: what to bake, and who comes when.

## Bake list

- `/bake-list` shows every pickup day of the order book, the earliest first. The heading of a day is its date, such as `2027-03-05`.
- Under each day stands the total to bake of every item, the largest first, such as `24 x Cardamom bun`.

## Pickup list

- `/pickup-list` shows the same days in the same order.
- Under each day stand its orders by pickup time, such as `07:00 Corner Table Café: 24 x Cardamom bun`. A note follows in brackets.

## Both lists

- An order that arrives at `POST /api/orders`, where the till sends it, is on both lists from then on. Nobody types a list.
- The server sends each list as a finished page, without a script. There is no loading state.
- Without orders, the list says: `No orders yet. The first order from the till appears here.`
- When the order book cannot be opened, the server answers with status 500, and the page says: `The order book did not open. Orders may be missing here. Check the shop computer, then load this page again.`
- Signs such as `<` and `&` in names, items and notes are shown as signs.

## Look

Plain on purpose. The owner said on 8 December 2026: "These are for the printer. No colours, no pictures, just the list." The pages have no style sheet, no colours and no pictures.

## Limits

The Python standard library only. No new dependency.
