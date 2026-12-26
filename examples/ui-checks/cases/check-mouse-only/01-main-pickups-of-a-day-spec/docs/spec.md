# Pickups of a day

Status: approved by the owner on 8 December 2026

## Purpose

The person at the counter wants one short list of who comes on one day, without the paper tags.

## The screen

1. `/pickups?day=2027-03-05` lists the orders of that day, the earliest pickup first. Each line has the time, the customer, and the quantity with the item, such as `2 × Rye loaf`.
2. Without a day, it shows the first pickup day in the order book.
3. A menu, `Choose a day`, holds every pickup day in the order book, the earliest first. Each entry opens its day.
4. A day is written as on the Orders screen, such as `Friday 5 March 2027`.
5. For a day without orders, the screen says `No pickups on this day.` For an order book without orders it says `No pickups yet. The first order from the till appears here.` and shows no menu. The till sends every order to `POST /api/orders`.
6. A day that is not a real date is refused with status 400 and the text `There is no such day.`
7. When the order book cannot be opened, the screen says so with status 500 and lists nothing.
8. The counter has no mouse. Everything on the screen works with the keyboard, with a visible focus.

## Look

The screen follows the Orders screen at `/orders`. The owner approved it as the look to follow on 8 December 2026.

## Limits

The Python standard library only. No new dependency.
