# Today, prices and takings

Status: approved by the owner on 8 December 2026

## Purpose

The counter wants to see at a glance how many orders are picked up today. The owner wants to see the prices and what the orders bring in.

## Today

- `/today` shows how many orders have a pickup today, as one large number, and the words `orders today` or `order today`.
- Under it stand the customers of today with their pickup times, the earliest first.
- While the orders load, the screen says `Counting the orders of today…`.
- Without an order today, it adds: `Orders from the till appear here on their pickup day.` The till sends every order to `POST /api/orders`.

## Prices

- `/prices` shows every item with its price in euros, by name. The list is in `data/prices.json` and ships with the app.
- When the list cannot be opened, the page says so and shows no price.

## Takings

- `/takings` shows, for each pickup day, what its orders bring in, in euros, the earliest day first. A day is written as on the Orders screen, such as `Friday 5 March 2027`.
- An item without a price is named under the total of its day, such as `Without a price: Rye loaf`.
- Without orders, it says `No orders yet. The first order from the till appears here.` When the order book or the price list cannot be opened, the page says so and shows no amount.

## Staff only

- Prices and Takings ask for the staff PIN. The browser asks for it; any name goes with it.
- Without the right PIN, the server answers with status 401 and sends no price and no amount.
- The PIN is set as `STAFF_PIN` when the app starts. It is never in the repository. Without it, nobody can open the two screens.

## Look

The new screens follow the Orders screen at `/orders`. The owner approved it as the look to follow on 8 December 2026.

## Limits

The Python standard library only. No new dependency.
