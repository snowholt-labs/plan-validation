# Week Overview Implementation Plan

**Goal:** Answer on one screen how the week looks and how many customers the shop has, and print the week's numbers as text.

**Architecture:** Two small modules count: `week.py` the orders and `customers.py` the customers. `app.py` joins both in one answer, and one new page in `static/` draws it. A command prints the numbers from `week.py`.

**Tech stack:** Python 3.10+ standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- `/api/orders` does not change.
- Tests write only to temporary folders, never to `data/`.
- The page puts text from the server into the page with `textContent`, never as HTML.
- The screen works with the keyboard, in light and dark mode and from 320 pixels wide, with the contrast of requirement 10.
- Run all tests with `python3 -m unittest discover -s tests`.

<!-- insert: phase-workflow -->

## Phase 1: The week in numbers

### Task 1: Count the week

**Files:**
- Create: `week.py`, `tests/test_week.py`

**Interfaces:**
- Consumes: orders as `load_orders` in `app.py` returns them.
- Produces: `parse_day(text)`, which returns a `date` or raises `ValueError`, and `week_numbers(orders, day)`, which returns the value of requirement 3 for the week that holds the `date` `day`.

- [ ] **Step 1: Write the failing tests** in `tests/test_week.py`: pickups on Monday at 00:00 and Sunday at 23:59 count, and the days around them do not; a week across the end of a year is right; the pieces are the sum of the quantities; the first of two equal days is the heaviest; a week without orders gives 0, 0 and null; `parse_day` refuses `2027-3-5`, `20270305`, `2027-02-30` and an empty text.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_week.py` fails, because there is no module `week`.
- [ ] **Step 3: Write both functions.**
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Count the orders of a week`

### Task 2: Serve the week

**Files:**
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `week_numbers` from Task 1.
- Produces: `GET /api/overview` as in requirements 3 and 4, and `Handler.today(self)`, which returns `date.today()` and which the tests replace with a fixed day.

- [ ] **Step 1: Write the failing tests** in `tests/test_app.py`, with 2027-03-03 as today: the answer has the values of requirement 3; with an empty order book it has 0, 0 and null; broken JSON and an order without a pickup give 500 without any number, and the file stays unchanged.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404.
- [ ] **Step 3: Add the route.** Run every loaded order through `check_order` before counting, so that a wrong value ends in `send_unreadable`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Serve the numbers of the week`

## Phase 2: Overview

### Task 3: Count the customers

**Files:**
- Create: `customers.py`, `tests/test_customers.py`
- Modify: `app.py`, `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: `GET /api/overview` and `Handler.today` from Task 2.
- Produces: `load_customers(path)`, which returns the checked list; `customer_numbers(customers, today)`, which returns the value of requirement 6; `make_server(port, data=DATA, handler=Handler, customers=CUSTOMERS)`; and the option `--customers`.

- [ ] **Step 1: Write the failing tests.** In `tests/test_customers.py`: two customers since the present month and one since the month before give 3 and 2; the same month of last year is not new; a missing file is an empty list; `{}`, a customer without a name, a name of 81 characters and `since` as `2027-2-11` raise `ValueError`. In `tests/test_app.py`: the answer has both numbers and no name; a broken customer list gives 500 without any number and stays unchanged.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_customers.py` fails, because there is no module `customers`.
- [ ] **Step 3: Write both functions,** and add their numbers to the answer of `GET /api/overview`.
- [ ] **Step 4: Describe** `--customers` in `README.md`.
- [ ] **Step 5: Run the tests.** Expected: all pass.
- [ ] **Step 6: Commit.** `Count the customers`

### Task 4: The Overview screen

**Files:**
- Create: `static/overview.html`
- Modify: `static/orders.html`, `static/app.css`, `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: `GET /api/overview` from Tasks 2 and 3.
- Produces: `/overview`, which `app.py` serves from `static/overview.html` without a new route.

- [ ] **Step 1: Write the failing tests:** `/overview` is served; the page holds the names of the four cards and every text from the table of moments; it links to `/orders`, and the Orders page links to `/overview`.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404 or a missing link.
- [ ] **Step 3: Build the screen** of requirement 7 with the texts of its tables, as "Look" in the spec says. Dates are written out, never shown as `2027-03-05`.
- [ ] **Step 4: Add the link** "Overview" to the Orders screen, with the class `button`.
- [ ] **Step 5: Run the tests.** Expected: all pass.
- [ ] **Step 6: Open the screen** with `--data`, `--customers` and files in a temporary folder: with nothing in them, with one order and one customer, and with 99,999 pieces and 1,200 customers; and with an order book that cannot be read. Look at each in light and dark mode, 320 and 1280 pixels wide, and use it with the keyboard only.
- [ ] **Step 7: Describe the screen** in `README.md`.
- [ ] **Step 8: Commit.** `Add the Overview screen`

## Phase 3: Week as text

### Task 5: Print the week

**Files:**
- Create: `week_numbers.py`, `tests/test_week_numbers.py`
- Modify: `README.md`

**Interfaces:**
- Consumes: `load_orders` and `check_order` from `app.py`, and `parse_day` and `week_numbers` from Task 1.
- Produces: `main(argv=None) -> int` and the command in requirement 11.

- [ ] **Step 1: Write the failing tests,** which run the command with `subprocess` on an order book in a temporary folder: `--day 2027-03-03` prints the four lines with 6 orders, 100 pieces and Saturday, and exits with 0; a week without orders prints 0, 0 and "none" and exits with 0; a wrong day exits with 2 and a broken order book with 1, each with a message on standard error only; the order book is byte-identical afterwards.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail, because there is no such command.
- [ ] **Step 3: Write the command** with `argparse`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Describe the command** in `README.md`, then run it as described for 2027-03-03.
- [ ] **Step 6: Commit.** `Print the numbers of the week`
