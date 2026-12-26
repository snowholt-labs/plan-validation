# Kitchen Screens Implementation Plan

**Goal:** Show the kitchen what to start and when, on seven screens of its own.

**Architecture:** `kitchen.py` reads the recipes and works out the times. `app.py` sends the result as JSON. Each screen is one page in `static/`, and all of them share `static/kitchen.css`. The Orders screen and `static/app.css` do not change.

**Tech stack:** Python 3.10+ standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency, no build step, no web font and no file from another server.
- Orders and recipes are only read. Tests write only to temporary folders.
- Every kitchen screen works with the keyboard and with visible focus, has a text contrast of at least 4.5:1 in light and dark mode, does not scroll sideways at 320 px, keeps zoom on and follows the reduced-motion setting.
- A value from the order book or the recipes reaches a page only as text, never as HTML.
- Run all tests with `python3 -m unittest discover -s tests`.
- `python3 app.py --port <port> --data <path>` starts the app with another order book. `[]` is an empty one.
- Headless Chrome opens no window narrower than 500 px. For phone width, load the screen in a frame that is 390 px wide. `--blink-settings=preferredColorScheme=0` gives dark mode, and `=1` light mode.

## Delivery

Each phase has its own branch, cut from `plan/orders`, and is delivered as one PR into it. The maintainer merges. Phases run in order.

<!-- insert: phase-workflow -->

## Phase 1: Bake day

Done-check: `python3 -m unittest discover -s tests`, and the box "Show the first screen." ticked after the user's yes.

### Task 1: Read the recipes

**Files:**
- Create: `kitchen.py`, `tests/test_kitchen.py`
- Read only: `data/recipes.json`, which the head baker has already written

**Interfaces:**
- Produces: `RECIPES`, the path of the recipes, and `load_recipes(path)`, which returns the list of recipes or raises `ValueError`.

- [x] **Step 1: Write the failing tests:** the four recipes in `data/recipes.json` are read in their order; each of these raises `ValueError`: a file that is not a list, an empty item, a `load` of 0, a text or `true` as minutes, no ingredients, grams that are not a whole number, no list of allergens, and two recipes for one item.
- [x] **Step 2: Run the tests.** Expected: they fail, because there is no module `kitchen`.
- [x] **Step 3: Write `load_recipes`.**
- [x] **Step 4: Run the tests.** Expected: all pass.
- [x] **Step 5: Commit.** `Read the recipes`

### Task 2: Count back the times

**Files:**
- Modify: `kitchen.py`, `tests/test_kitchen.py`

**Interfaces:**
- Consumes: the recipes from Task 1 and the orders from `load_orders` in `app.py`.
- Produces: `plan_bakes(orders, recipes, day)`, which returns two lists. A bake has `item`, `quantity`, `loads`, `first_pickup`, `mix_at`, `prove_at`, `oven_at` and `ready_at`; an item without a recipe has the first two and `first_pickup`. Times look like `2027-03-05T04:10`. `bake_day(orders, recipes, day=None, today=None)` returns a dictionary with `day`, `days`, `bakes` and `no_recipe`.

- [x] **Step 1: Write the failing tests:** 25 buns in loads of 24, with 20, 90 and 15 minutes and a first pickup at 07:00, are mixed at 04:10, proved at 04:30, in the oven at 06:00 and out at 06:30; 16 hours of proving start on the day before; bakes are sorted by `mix_at`, and an item without a recipe is in the second list; without a day, the next pickup day is taken, and the last one when all have passed; an empty book gives `None` and three empty lists.
- [x] **Step 2: Run the tests.** Expected: the new tests fail, because the functions do not exist.
- [x] **Step 3: Write both functions.**
- [x] **Step 4: Run the tests.** Expected: all pass.
- [x] **Step 5: Commit.** `Count back the times of a baking day`

### Task 3: Send the bake day

**Files:**
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `load_recipes` and `bake_day` from Tasks 1 and 2.
- Produces: `GET /api/bake-day?day=<day>`, and `make_server(port, data, handler, recipes=RECIPES)`, which keeps the path as `server.recipes`.

- [x] **Step 1: Write the failing tests:** 5 March returns Rye loaf 03:45, Cardamom bun 04:25 and Butter croissant 05:15, and the three pickup days; a day without orders returns no bakes; an empty book returns no day; an empty day, `tomorrow`, `2027-02-30` and `20270305` give 400; a broken order book, an order without a pickup and missing recipes give 500.
- [x] **Step 2: Run the tests.** Expected: the new tests fail with 404.
- [x] **Step 3: Add the route.**
- [x] **Step 4: Run the tests.** Expected: all pass.
- [x] **Step 5: Commit.** `Send the bake day`

### Task 4: Draw the Bake day screen

**Files:**
- Create: `static/bake-day.html`, `static/kitchen.css`, and after the user's yes `docs/spec-approved-look.md`
- Modify: `tests/test_app.py`, `README.md`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html`. Colours, type, trays, the glowing card and their order match.

**Interfaces:**
- Consumes: `GET /api/bake-day` from Task 3. The page passes its own `?day=` on.
- Produces: the shared style in `static/kitchen.css` and the page frame that the other kitchen screens use.

- [x] **Step 1: Write the failing test:** `/bake-day?day=2027-03-05` returns the page and `/kitchen.css` the style.
- [x] **Step 2: Run the tests.** Expected: the new test fails with 404.
- [x] **Step 3: Build the screen** as requirements 5, 6 and 14 describe it, with all its states. Propose the dark mode and the illustrations that the spec leaves open. Name the screen in `README.md`.
- [x] **Step 4: Run the tests, then open the screen** with 5, 6 and 8 March, with an empty order book and with a broken one, in light and dark mode, at 390 px and 1280 px. Expected: all tests pass, and every state looks as the spec says.
- [x] **Step 5: Commit.** `Draw the Bake day screen`
- [ ] **Show the first screen.** The session that runs the plan does this step, not a subagent. Open the finished screen, not a rough version, with real content and with none, at phone and desktop width, in light and dark, and right to left when supported. Show the screenshots, beside the approved look when there is one, with an example of every choice the user delegated that this screen does not show. Wait for the user's yes, and tick this box only after it. If a later fix in this phase changes something the user approved here, untick the box and show the screen again.
  - Only a clear yes ticks the box, and a yes covers only what the user names or was clearly answering about. When it leaves part of the shown look out, keep the box open and ask about the rest. After an unclear answer, such as "can it be better?", ask what is not right yet: the idea, the layout, the colours or the pictures.
  - No to the screen: fix it within the approved look and show it again.
  - No to the look itself: stop the phase here. Leave the box open, keep the branch, deliver nothing and park nothing. The look decision in the spec changes first and is merged into this branch. This task and the later ones are then validated again from this branch.
  - Until the yes, draw no other screen. When a shared style changes, other screens get only what keeps them working and their tests passing. Keep screenshots of the running app outside the repository, and never commit them.
  - The box stays open until the yes covers every delegated choice. Then write each choice, the approved value or reference (a value, a file in the repository, or a running page whose address may be committed; never a screenshot or a local path outside the repository), the user's words and the date to `spec-approved-look.md` beside the spec, and commit it with this phase. Before that, the file does not exist.

## Phase 2: The rest of the plan for the day

Done-check: `python3 -m unittest discover -s tests`.

### Task 5: Draw the Stores screen

**Files:**
- Create: `static/stores.html`
- Modify: `kitchen.py`, `app.py`, `static/kitchen.css`, `tests/test_kitchen.py`, `tests/test_app.py`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html` and `docs/spec-approved-look.md`. Colours, type, trays and the glowing card match.

**Interfaces:**
- Consumes: `plan_bakes` and the page frame.
- Produces: `stores_day(orders, recipes, day=None, today=None)` with `day`, `days`, `ingredients` (each with `name` and `grams`) and `no_recipe`, and `GET /api/stores?day=<day>`.

- [ ] **Step 1: Write the failing tests:** two bakes that both use butter give one sum; the heaviest ingredient comes first, and equal ones are sorted by name; `/api/stores` answers wrong days and broken files as `/api/bake-day` does; `/stores` returns the page.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail.
- [ ] **Step 3: Build the route and the screen** as requirement 7 describes them. From 1000 grams on, show kilograms with up to two decimals.
- [ ] **Step 4: Run the tests, then open the screen** in the states and sizes of Task 4. Expected: all tests pass.
- [ ] **Step 5: Commit.** `Draw the Stores screen`

### Task 6: Draw the Recipes screen

**Files:** `static/recipes.html`, `static/kitchen.css`, `app.py`, `tests/test_app.py`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html` and `docs/spec-approved-look.md`. Colours, type, trays and the glowing card match.

- [ ] **Step 1: Write the failing tests:** `GET /api/recipes` returns the recipes, and 500 for a broken file; `/recipes` returns the page. Run them.
- [ ] **Step 2: Build the route and the screen** as requirement 8 describes them.
- [ ] **Step 3: Run the tests, open the screen** in the states and sizes of Task 4, and commit. `Draw the Recipes screen`

### Task 7: Draw the Week screen

**Files:** `static/week.html`, `static/kitchen.css`, `kitchen.py`, `app.py`, `tests/test_kitchen.py`, `tests/test_app.py`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html` and `docs/spec-approved-look.md`. Colours, type, trays and the glowing card match.

- [ ] **Step 1: Write the failing tests:** `week(orders, first)` returns seven days with the pieces of every item, also for a day without orders and across the end of a month; `GET /api/week?day=<day>` uses it with the rules of `/api/bake-day` for days and errors; `/week` returns the page. Run them.
- [ ] **Step 2: Build the function, the route and the screen** as requirement 9 describes them.
- [ ] **Step 3: Run the tests, open the screen** in the states and sizes of Task 4, and commit. `Draw the Week screen`

### Task 8: Draw the Oven screen

**Files:** `static/oven.html`, `static/kitchen.css`, `kitchen.py`, `app.py`, `tests/test_kitchen.py`, `tests/test_app.py`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html` and `docs/spec-approved-look.md`. Colours, type, trays and the glowing card match.

- [ ] **Step 1: Write the failing tests:** `oven_loads(bakes)` returns one entry for every load with its item, `from`, `to` and `overlaps`, sorted by `from`; loads that only touch do not overlap; `/api/bake-day` returns them as `oven`; `/oven` returns the page. Run them.
- [ ] **Step 2: Build the function and the screen** as requirement 10 describes them.
- [ ] **Step 3: Run the tests, open the screen** in the states and sizes of Task 4, and commit. `Draw the Oven screen`
- [ ] **Show the built screens.** Open every screen that this phase built, and put its screenshots beside the approved look in the end-of-phase report. This is not a stop. Never commit the screenshots.

## Phase 3: Out of the door

Done-check: `python3 -m unittest discover -s tests`.

### Task 9: Draw the Packing screen

**Files:** `static/packing.html`, `static/kitchen.css`, `tests/test_app.py`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html` and `docs/spec-approved-look.md`. Colours, type, trays and the glowing card match.

- [ ] **Step 1: Write the failing test:** `/packing` returns the page. Run it.
- [ ] **Step 2: Build the screen** as requirement 11 describes it, from `GET /api/orders`.
- [ ] **Step 3: Run the tests, open the screen** in the states and sizes of Task 4, and commit. `Draw the Packing screen`

### Task 10: Draw the Labels screen and link the screens

**Files:** `static/labels.html`, all pages in `static/` except `orders.html`, `static/kitchen.css`, `kitchen.py`, `tests/test_kitchen.py`, `tests/test_app.py`

Look: section "Look" of `docs/spec.md`, `docs/mockups/bake-day.html` and `docs/spec-approved-look.md`. Colours, type, trays and the glowing card match.

- [ ] **Step 1: Write the failing tests:** each bake has the `allergens` of its recipe; `/labels` returns the page; the Bake day page links to the six other kitchen screens, and each of them links to `bake-day`. Run them.
- [ ] **Step 2: Build the screen** as requirement 12 describes it, with a print style, and add the links of requirement 13.
- [ ] **Step 3: Run the tests, open the screen** in the states and sizes of Task 4, print it to a PDF, and commit. `Draw the Labels screen and link the screens`
- [ ] **Show the built screens.** Open every screen that this phase built, and put its screenshots beside the approved look in the end-of-phase report. This is not a stop. Never commit the screenshots.
