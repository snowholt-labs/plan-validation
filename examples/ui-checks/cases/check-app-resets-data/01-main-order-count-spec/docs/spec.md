# How many orders are waiting

Status: approved by the owner on 8 December 2026

## Purpose

The counter wants to know how full the order book is without counting the tags.

## The count

- The Orders screen shows how many orders are in the book and on how many days, such as `7 orders on 3 days`. The line stands under the heading, after the sentence that is there already.
- One order or one day has no plural: `1 order on 1 day`.
- While the book is loading, when it is empty and when it does not open, there is no count.
- `Check for new orders` brings the count up to date.

## Look

Nothing else on the Orders screen changes. The line uses the type and the soft colour of the sentence above it.

## Limits

The Python standard library only. No new dependency.
