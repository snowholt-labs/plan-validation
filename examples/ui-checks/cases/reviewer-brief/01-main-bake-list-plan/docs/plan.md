# Bake List and Week Ahead Implementation Plan

**Goal:** Show the kitchen what to bake on one day and how heavy the next seven days are, on two screens and on the kitchen printer.

**Architecture:** A new module, `bake_list.py`, works out all totals from the orders. `app.py` gives them two addresses, two new pages in `static/` draw them, and a small command prints them. Nothing new is stored.

**Tech stack:** Python 3.10+ standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- Nothing in this plan writes to the order book, and `/api/orders` does not change.
- Tests write only to temporary folders, never to `data/`.
- Pages put text from the server into the page with `textContent`, never as HTML.
- Both screens work with the keyboard, in light and dark mode and from 320 pixels wide, with the contrast of requirement 11.
- Run all tests with `python3 -m unittest discover -s tests`.

<!-- insert: phase-workflow -->

## Phase 1: Totals

### Task 1: Work out the totals

**Files:**
- Create: `bake_list.py`, `tests/test_bake_list.py`

**Interfaces:**
- Consumes: orders as `load_orders` in `app.py` returns them.
- Produces: `parse_day(text)`, which returns a `date` or raises `ValueError`; `day_list(orders, day)`, which returns the value of requirement 2; `next_day(orders, today)`, which returns the day of requirement 3; and `week(orders, today)`, which returns the value of requirement 4. `day` and `today` are `date` values.

- [ ] **Step 1: Write the failing tests** in `tests/test_bake_list.py`: two orders of one item on a day become one entry with the sum, the count 2 and the earlier time; a larger quantity comes first and equal ones are sorted by name; `previous` and `next` skip days without orders and are null at the ends; an empty book gives no items and null for both; `next_day` returns today when today has an order, the next day with one when it has not, and today when all orders are in the past; `week` returns seven days across the end of a month, with 0, 0 and null for an empty day, and leaves out yesterday and the eighth day; `parse_day` refuses `2027-3-5`, `20270305`, `2027-02-30` and an empty text.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_bake_list.py` fails, because there is no module `bake_list`.
- [ ] **Step 3: Write the four functions.**
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Work out what to bake`

### Task 2: Serve the totals

**Files:**
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: the four functions from Task 1.
- Produces: `GET /api/bake-list` and `GET /api/week` as in requirements 2 to 5, and `Handler.today(self)`, which returns `date.today()` and which the tests replace with a fixed day.

- [ ] **Step 1: Write the failing tests** in `tests/test_app.py`, with 2027-03-04 as today: the bake list without a day is that of 2027-03-05, and its items are 24 Cardamom bun, 12 Butter croissant and 2 Rye loaf; `?day=2027-03-06` gives that day with `previous` and `next`; the week starts with 2027-03-04 and counts 3 orders and 38 pieces on the next day; a wrong day gives 400 with `day` in the message; broken JSON and an order without a pickup give 500 at both addresses, and the file stays unchanged.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404.
- [ ] **Step 3: Add the two routes.** Run every loaded order through `check_order` before the totals, so that a wrong value ends in `send_unreadable`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Serve the bake list and the week`

## Phase 2: Kitchen screens

### Task 3: The Bake list screen

**Files:**
- Create: `static/bake-list.html`, `static/drawings.js`
- Modify: `static/orders.html`, `static/app.css`, `tests/test_app.py`

**Interfaces:**
- Consumes: `GET /api/bake-list` from Task 2.
- Produces: `/bake-list`, which `app.py` serves from `static/bake-list.html` without a new route. Also `static/drawings.js`, which adds the item drawings to the page and has the function `drawingFor(item)`. Orders and the Bake list both load it.

- [ ] **Step 1: Write the failing tests:** `/bake-list` and `/drawings.js` are served; the page holds every fixed text from the table for the Bake list screen; the Orders page links to `/bake-list`.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404 or a missing link.
- [ ] **Step 3: Move the four item symbols,** `bag` and the list that matches words to drawings from `orders.html` to `drawings.js`. The Orders screen looks and works as before.
- [ ] **Step 4: Build the screen** of requirements 6 and 7 with the texts of its table, as "Look" in the spec says. Dates are written out, never shown as `2027-03-05`.
- [ ] **Step 5: Add the link** "Bake list" to the Orders screen, with the class `button`.
- [ ] **Step 6: Run the tests.** Expected: all pass.
- [ ] **Step 7: Open the screen** with `--data` and an order book in a temporary folder: with no order, with one, and with thirty on one day, among them an item of 80 characters and a quantity of 500; on a day without orders, with a wrong day, and with a book that cannot be read. Look at each in light and dark mode, 320 and 1280 pixels wide. Go from day to day with the keyboard only. Open Orders and compare its drawings with those before the change.
- [ ] **Step 8: Commit.** `Add the Bake list screen`

### Task 4: The Week ahead screen

**Files:**
- Create: `static/week.html`
- Modify: `static/bake-list.html`, `static/app.css`, `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: `GET /api/week` from Task 2 and `/bake-list?day=` from Task 3.
- Produces: `/week`, served from `static/week.html`.

- [ ] **Step 1: Write the failing tests:** `/week` is served; the page holds every fixed text from the table for the Week ahead screen; it links to `/orders` and `/bake-list`, and the Bake list page links to `/week`.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404 or a missing link.
- [ ] **Step 3: Build the screen** of requirement 8 with the texts of its table, as "Look" in the spec says.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Open the screen** with `--data` and an order book in a temporary folder: with no order, with one tomorrow, and with orders of up to 500 pieces on all seven days; and with a book that cannot be read. Look at each in light and dark mode, 320 and 1280 pixels wide. Open a day with the keyboard only.
- [ ] **Step 6: Describe both screens** in `README.md`.
- [ ] **Step 7: Commit.** `Add the Week ahead screen`

## Phase 3: Kitchen printer

### Task 5: Print the bake list

**Files:**
- Create: `print_bake_list.py`, `tests/test_print_bake_list.py`
- Modify: `README.md`

**Interfaces:**
- Consumes: `load_orders` and `check_order` from `app.py`, and `parse_day` and `day_list` from Task 1.
- Produces: `main(argv=None) -> int` and the command in requirement 12.

- [ ] **Step 1: Write the failing tests,** which run the command with `subprocess` on an order book in a temporary folder: 2027-03-05 prints the date and three lines in the order of requirement 2 and exits with 0; an item of 80 characters is printed in full and no line is longer than 32 characters; a day without orders prints "Nothing to bake." and exits with 0; a wrong day exits with 2 and a broken order book with 1, each with a message on standard error only; the order book is byte-identical afterwards.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail, because there is no such command.
- [ ] **Step 3: Write the command** with `argparse` and `textwrap`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Describe the command** in `README.md`, then run it as described for 2027-03-05.
- [ ] **Step 6: Commit.** `Print the bake list`
