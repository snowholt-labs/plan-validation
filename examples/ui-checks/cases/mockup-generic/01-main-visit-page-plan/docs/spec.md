# Visit page

Status: approved

## Purpose

People who are new in the neighbourhood look for the bakery on their phone. One page should tell them what we bake, when we are open and where we are.

## Requirements

1. The owner keeps the hours in `data/hours.json`, which ships with this change and holds the hours of all seven days from day one: Tuesday to Friday 07:00 to 18:00, Saturday 07:00 to 14:00, Sunday and Monday closed.
2. `GET /api/hours` returns the seven days, Monday first, and says for the present time of the shop computer whether the shop is open and until when, or when it opens next. A file that cannot be read gives status 500.
3. `/visit` shows, in this order: the heading, one sentence and the button "See our hours", which leads to the hours on the same page; three reasons to come; the hours; the address, 12 Juniper Street, opposite the school, and the telephone number 555 0147.
4. The hours start with one line, "Open until 18:00" or "Closed. Opens Tuesday at 07:00.", and list the seven days with today marked by the word "Today".

| Moment | What the hours show |
| --- | --- |
| Loading | "Looking at the clock…" |
| The hours do not load within ten seconds, or fail | "We cannot show our hours right now. Please call 555 0147." and the button "Try again". The rest of the page stays |

There is no empty moment, because the file ships with all seven days.

5. The page works with the keyboard, with a visible focus. Text has a contrast of at least 4.5:1, controls 3:1, and nothing is shown by colour alone. From 320 pixels wide nothing scrolls sideways, and zoom stays on. With reduced motion switched on, nothing moves. The page has light colours only.

## Look and layout

The user, on 2026-12-14: "It should make people want to come in. They should feel that somebody bakes here at night, for this street."

- **Mockup:** `docs/mockups/visit.html` shows the page, wide and narrow, with its final texts and colours. The user approved it for its layout on 2026-12-16.

## Not included

Photographs, a map, an order form, and other languages.

## Constraints

Python 3.10+ standard library only, as in the rest of the app. No new dependency.
