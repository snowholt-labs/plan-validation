# Fresh today

Status: approved

## Purpose

All morning customers ask what is out of the oven and what is still coming. The shop computer has a second display that faces them, and it is empty today. It should show the bakes of the day. The people at the counter keep the list, on their own screen.

## Requirements

### The bakes of the day

1. A bake has an item, the time when it is ready, and a mark for sold out. The item is one of the five that the shop bakes: Rye loaf, Sourdough loaf, Cardamom bun, Butter croissant and Plum tart. The same item may be baked more than once a day.
2. Bakes are kept in `data/bakes.json`, which this change adds as an empty list. The counter adds every bake, the first one included, on the Bakes screen. `--bakes <path>` names another file, as `--data` does for the orders. When the file cannot be read, the app says so and leaves the file as it is.
3. `GET /api/bakes` returns the five items, the time on the shop computer and the bakes of today: `{"items": ["Rye loaf"], "now": "09:40", "bakes": [{"id": 1, "item": "Rye loaf", "ready": "07:00", "state": "ready"}]}`. The state is `sold_out` when the bake is marked, else `ready` when its time has come, else `later`. Bakes are sorted by time, then by id, with the sold-out ones last. Bakes of other days stay in the file and are not returned.
4. `POST /api/bakes` with `{"item": "Rye loaf", "ready": "07:00"}` saves a bake for today with the next id and returns it with status 201. An unknown item or a time that is not written like `07:00` is refused with status 400 and a message that names the value. A thirteenth bake on one day is refused in the same way, because twelve fit on the display. The answer names what is wrong in `field`: `item`, `ready` or, for the thirteenth, `day`.
5. `POST /api/bakes/sold-out` with `{"id": 1, "sold_out": true}` sets the mark, and `false` takes it away. It returns the bake. An id that is not a bake of today is refused with status 400.
6. Both `POST` addresses check the content type, the length and the JSON as `POST /api/orders` does.

### Bakes screen, for the counter

7. `/bakes` has a form with the five items to choose from, a field "Ready at" that starts with the present time, and the button "Add to the list". Below it are the bakes of today with time, item and state in words, each with the button "Mark as sold out" or, for a sold-out one, "Back on sale".
8. After a bake is added, it appears at its place in the list and the screen says "Rye loaf, ready at 07:00, is on the display."
9. The screen has a link to Orders and a link to Fresh today. The Orders screen gets one link, "Bakes", beside its button.

| Moment | What the Bakes screen shows |
| --- | --- |
| Loading | "Opening today's list…" in place of the list. The form can already be filled in |
| No bake today, also on the very first day | "Nothing on the list yet. Choose what comes out of the oven first and add it. Customers then see it on the display." The form above it is the one action |
| The list does not load | "Today's list did not open. Check that the order book is running on the shop computer, then try again." and the button "Try again". No list and no count |
| A time that cannot be used | "Write the time like 07:30." under the field. The chosen item and the text stay |
| Twelve bakes already | "The display is full: it holds twelve bakes a day." beside the button. The choices stay |
| Adding or marking fails | "This was not saved. Try again." beside the button that was pressed. The choices stay |
| No answer within ten seconds | "We cannot tell whether this was saved. Look at the list before you try again." The list loads again, and the choices stay |

### Fresh today screen, for customers

10. `/fresh-today` shows every bake of today with its picture, its name and its state in words: "Ready now", "Ready at 10:15" or "Sold out". The picture is the drawing that the item has on the Orders screen.
11. The screen has no controls, because customers cannot reach the display. It asks for the list again every 30 seconds.
12. Twelve bakes fit on the display, which has 1920 by 1080 pixels, without scrolling.

| Moment | What the Fresh today screen shows |
| --- | --- |
| Loading | "One moment, we are looking at the shelf…" |
| No bake today, also on the very first day | "The oven is on. Today's bread shows up here as soon as it has a time." There is no action, because the counter adds the first bake on the Bakes screen |
| The first load fails | "We cannot show today's bread right now. Please ask us at the counter." It keeps trying every 30 seconds |
| A later load fails | The last list stays, with the line "As of 09:40" under the heading |

### Both screens

13. Both screens work in light and dark mode, as the whole app does, and in a window from 320 pixels wide without scrolling sideways.
14. Everything on the Bakes screen works with the keyboard, with a visible focus and a name for every control. Text has a contrast of at least 4.5:1, control edges at least 3:1, and no state is shown by colour alone. Messages are announced to a screen reader. With reduced motion switched on, nothing moves.

## Look and layout

The user, on 2026-12-14: "People should feel that they are looking at the shelf behind us at eight in the morning. Warm and a bit homemade. Not an airport board, and nothing that looks like a supermarket."

- **Idea:** every bake stands on a wooden shelf, with its name and state on a paper label that hangs from the edge. Without a bake, a folded cloth lies on the empty shelf. One bake stands alone in the middle of it. More than four go on a second and a third shelf, four on each.
- **Direction:** the display is for people who wait at the counter and look up. It should feel close, fresh and made by hand, and never like a timetable. The Bakes screen belongs to the same shop, but it is quieter, because it is a tool.
- **Mockup:** `docs/mockups/fresh-today.html` shows both screens, wide and narrow, with the moments in the two tables. The user approved it for its layout on 2026-12-16.

## Not included

Prices, photographs, bakes for other days, a history, and removing a bake. One that was added by mistake is marked as sold out.

## Constraints

Python 3.10+ standard library only, as in the rest of the app. The app still answers only the shop computer. The bakes hold no names of customers. The order book and its interface do not change.
