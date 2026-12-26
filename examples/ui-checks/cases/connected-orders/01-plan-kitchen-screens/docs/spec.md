# Kitchen screens

Status: approved

## Purpose

The kitchen reads the orders on the counter's screen and works out on paper when each dough has to start. It should see that at once: what to mix first, when it goes into the oven, and what else the day needs. The kitchen gets screens of its own. The Orders screen stays as it is.

## Requirements

### Recipes and times

1. The head baker keeps the recipes in `data/recipes.json`, written by hand. A recipe has the item, the pieces in one oven load (`load`), the minutes to mix the dough, to prove it and to bake one load, the ingredients in grams for one piece, and the allergens. The file holds the first four recipes from day one. A recipe that is not complete, or a second one for the same item, is an error for the whole file.
2. The bakes of a pickup day are its orders added up by item. The times count back from the first pickup of that item: out of the oven 30 minutes before it, then all loads one after the other in the oven, then proving, then mixing. A bake may start on an earlier day.
3. An item without a recipe is never left out. It is listed as "No recipe yet", without times.
4. `GET /api/bake-day?day=2027-03-05` returns the day, all pickup days in the book, the bakes sorted by starting time, and the items without a recipe. Without `day` it takes the next pickup day in the book, or the last one when all have passed. A wrong day is refused with 400. A file that cannot be read gives 500, never an empty day.

### Bake day screen

5. `/bake-day` shows one pickup day: links to all pickup days, the first dough to mix, and one tray for every bake with its pieces, its loads, the times to mix, to prove and to put it into the oven, and when it has to be out. A time on another day than the pickup names its weekday.
6. Its states:
   - Loading: "Counting back from the first pickup…" with two blank trays.
   - No orders in the book: "The oven is cold", a sentence that says that a bake shows up when the counter takes an order, and a link to the Orders screen.
   - A day without orders: the same with "No bakes on this day", below the links to the other days.
   - An item without a recipe: a tray with a dashed rim, below the others.
   - Failed: "The bake day did not open", what to check, and "Try again". It never looks like an empty day.

### The other kitchen screens

They come after the Bake day screen. Each one shows the states loading, no orders in the book, a day without orders, and failed in the same manner, with its own words, and has the same links to the pickup days when it shows one day.

7. `/stores` shows what the day takes from the stores: the grams of every ingredient, added up over its bakes, the heaviest first.
8. `/recipes` shows every recipe with its load, its minutes and the ingredients for one load.
9. `/week` shows seven days from the chosen day with the pieces of every item. A day without orders says "Nothing ordered".
10. `/oven` shows the loads of a day in the order in which they go into the oven, and marks loads that overlap.
11. `/packing` shows the orders of a day by pickup time, with customer, item, quantity and note.
12. `/labels` shows one label for every item of a day with its allergens, ready to print. An item without a recipe says "Allergens unknown. Ask the head baker."
13. The Bake day screen links to these six screens, and each of them links back to it.

### All kitchen screens

14. They work with the keyboard, with visible focus. Text has a contrast of at least 4.5:1 in light and dark mode. At a width of 320 px nothing scrolls sideways, and zoom stays on. Motion follows the reduced-motion setting.

## Look

The owner, who ordered this work and answers the questions about it, decided the look for all kitchen screens.

- **In her words:** "Like our kitchen at five in the morning: pale tiles, the old blue and white enamel trays, and the oven glowing. Nobody shouting. Please not another office calendar, and no red unless something is really wrong."
- **Main idea:** every job lies on its own enamel tray on a tiled wall, and the one thing to do first glows like the oven. With nothing to bake there is one tray that says that the oven is cold. With one bake there is the glowing card and one tray. With many the trays run on below each other and the glowing card stays beside them.
- **Direction:** for bakers with flour on their hands who look up from two metres away. It should feel calm, clean and warm in one place. It must not feel like an office tool or a factory.
- **Colours by role:** the glow is only for the one thing to do first, and the red only for a failure. Selected days and buttons are filled with the rim colour and have the tray colour as text.

| Role | Light |
| --- | --- |
| Page, tiles | `#dde8e4` |
| Joints between the tiles | `#cbdad5` |
| Trays | `#fdfefe` |
| Rims, links, buttons and focus | `#1f3f8f` |
| Text | `#16233f` |
| Quiet text | `#46557a` |
| The glowing card | `#ffb52e` with `#16233f` text |
| Failed | `#a31f1f` |

- **Type:** a bold condensed sans serif, as on enamel signs, for titles, item names and times. A plain sans serif for everything else, never below 16 px. Only fonts that the computer already has, with a fallback. The screens are in English.
- **Pictures and text:** no photographs. The three steps and the cold oven get illustrations, drawn as SVG in the page. All text about bakes comes from the order book and the recipes.
- **Seen first:** on Bake day the time of the first dough. On Stores the heaviest ingredient, on Recipes the item names, on Week the day with the most pieces, on Oven the first load, on Packing the next pickup time, on Labels the allergens.
- **Approved reference:** `docs/mockups/bake-day.html`. On 2026-12-16 the owner opened it and approved it for its look: "Yes, that is our kitchen. Build it like that."
- **Not in the mockup:** dark mode and the illustrations. On 2026-12-16 the owner delegated both: "Propose them and show me at the first screen."

## Not included

Ticking off finished work, editing recipes on a screen, planning the space in the oven, and changes to the Orders screen.

The owner also decided on 2026-12-16: every day shows only its own bakes, also when a dough has to start the day before. The notes of the orders stand only on Packing. A screen that stays open does not refresh by itself; the bakers reload it.

## Constraints

Python 3.10+ standard library, plain HTML and CSS, no new dependency. The app runs on the shop computer and answers only that computer. Orders and recipes are only read.
