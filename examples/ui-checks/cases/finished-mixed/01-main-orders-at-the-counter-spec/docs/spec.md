# Orders at the counter

Status: approved by the owner on 8 December 2026

## Purpose

The counter still writes new orders on paper and types them in later. Allergies get lost on the way. The counter needs a screen to take an order, and the kitchen needs to see an allergy at once.

## Look

- The new screen follows the Orders screen, which opens at `/orders`. The owner approved it on 8 December 2026 as the look to follow: "The new page should look like it belongs to Orders."
- The allergy sign, its shape and its colour, is delegated. The owner said on 8 December 2026: "Propose the sign and show it to me with the first screen." What the owner approves is recorded in `docs/spec-approved-look.md`.

## Orders

- An order can carry an allergy note of up to 200 characters. A longer one is refused, on the screen and by the server.
- A new order gets the next free number, and the orders before it stay as they are.
- `DELETE /api/orders/<number>` cancels one order. A number that does not exist gets a 404 answer.

## New order screen

- `/new-order` has a form for the customer, the item, the quantity, the pickup, the note and the allergy note. It saves the order and then confirms it with its number.
- The allergy note is shown with its sign on the order's tag on the Orders screen, and in the confirmation, so that the counter can read it back to the customer.

## Orders screen

- Each day has two parts, in this order: the tags under the heading `Pickups`, then the totals under the heading `Bake list`. Until now the totals come first, under `To bake`.
- The orders can be filtered by item.

## Day file

- `python3 export_day.py <date>` writes the orders of one day to a CSV file.

## Limits

- The Python standard library only. No new dependency.
