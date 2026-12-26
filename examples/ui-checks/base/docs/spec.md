# Order book

## Purpose

The counter takes orders and the kitchen bakes them. Both need one list of what was promised, to whom, and when it is picked up.

## Orders

- An order has a customer (1 to 80 characters), an item (1 to 80 characters), a quantity (1 to 500), a pickup date and time, and a note (up to 200 characters, may be empty).
- `GET /api/orders` returns every order. `POST /api/orders` checks one order, saves it with the next number and returns it.
- An order with a wrong value is refused with a message that names the value. Nothing is saved.
- Orders are kept in `data/orders.json`. When that file cannot be read, the app says so and leaves the file as it is.

## Orders screen

- `/` and `/orders` show the orders as paper tags, grouped by pickup day and sorted by time.
- Each day starts with the total to bake of every item.
- The screen says when the book is loading, when it is empty and when it cannot be opened. These three never look the same.
- It works in light and dark mode, on a phone and with a keyboard.

## Limits

The app runs on the shop computer and answers only that computer. It has no accounts and no payments. It uses the Python standard library only.
