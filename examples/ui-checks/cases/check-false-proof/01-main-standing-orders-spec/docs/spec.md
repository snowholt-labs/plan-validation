# Standing orders

Status: approved by the owner on 8 December 2026

## Purpose

Some customers order the same thing every week. The counter types these orders again each Monday and sometimes forgets one.

## The file

- Standing orders are kept in `data/standing.json`. Each has a customer, an item, a quantity, a weekday (`monday` to `sunday`), a time and `paused` (true or false).
- The rules for a customer, an item and a quantity are those of the order book.

## Adding a week

- `python3 standing.py <date>` takes the Monday of a week and adds one order for each standing order, with its pickup on that weekday and the note `Standing order`. A date that is not a Monday is refused.
- Running the command again for the same week adds nothing that is already there.
- A standing order that is paused is left out.
- When an entry has a wrong value, the command names its place in the file and adds nothing for that week, not even the other entries.
- The command prints how many orders it added.

## Limits

- The Python standard library only. No new dependency.
- There is no screen for this yet. The counter edits the file by hand.
