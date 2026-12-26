# Standing Orders Implementation Plan

**Goal:** Regular customers look up their standing order and leave out a week, on two screens.

**Architecture:** `regulars.py` keeps the regulars, their orders and the dates that are left out. `sessions.py` keeps the sessions in memory. `app.py` gives both their addresses, and two new pages in `static/` use them.

**Tech stack:** Python 3.10+ standard library (`hashlib.scrypt`, `secrets`, `getpass`, `http.cookies`), plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- `data/orders.json` and `/api/orders` do not change. Tests write only to temporary folders.
- Passwords, hashes and session tokens never appear in a log or a response body.
- Pages put text from the server into the page with `textContent`, never as HTML.
- Run all tests with `python3 -m unittest discover -s tests`.

<!-- insert: phase-workflow -->

## Phase 1: Regulars and sessions

### Task 1: Keep the regulars

**Files:**
- Create: `regulars.py`, `tests/test_regulars.py`
- Modify: `.gitignore`

**Interfaces:**
- Produces: `add_regular(path, email, name, password)`, `set_order(path, email, text, weekday)`, `check_password(path, email, password) -> bool`, `standing_order(path, email, today)`, which returns the name, the order, the weekday and four dates with `left_out`, or no order; `leave_out(path, email, day, left_out)`; `left_out_dates(path, today)`, which returns the coming dates of requirement 7 with name and order; and the commands of requirements 1 and 7.

- [ ] **Step 1: Write the failing tests:** a set password is accepted, a wrong one and an unknown address are refused, and an unknown address also runs `hashlib.scrypt` once; the file has mode `0600` and does not contain the password; four dates across the end of a month; a date is left out and taken again; a date that is not one of the four raises `ValueError`; a regular without an order has no dates; a broken file raises `ValueError` and stays as it is; the command exits with 1 and saves nothing when the two passwords differ; `left-out` prints the coming dates that were left out, the earliest first, with name and order, and no date that has passed.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_regulars.py` fails, because there is no module `regulars`.
- [ ] **Step 3: Write the functions and the command.** Add `data/regulars.json` to `.gitignore`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Keep the standing orders of regulars`

### Task 2: Sessions and routes

**Files:**
- Create: `sessions.py`, `tests/test_sessions.py`
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: the functions from Task 1.
- Produces: `POST /api/session` with `email` and `password`, `DELETE /api/session`, `GET /api/standing-order`, `POST /api/standing-order/dates` with `day` and `left_out`, `make_server(..., regulars=<path>)` and the option `--regulars <path>`.

- [ ] **Step 1: Write the failing tests:** the right password gives 204 and a cookie with `HttpOnly`, `SameSite=Strict` and `Path=/`; a wrong password and an unknown address give the same 401 body; the sixth try after five wrong ones gives 429, also for an unknown address, and works again after 60 seconds; a session ends after ten minutes and after `DELETE`; without a session both standing-order addresses give 401; a wrong day gives 400; a file that cannot be read gives 500.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail.
- [ ] **Step 3: Write the sessions and the routes.**
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Let regulars sign in`

## Phase 2: The two screens

### Task 3: The Standing order screen

**Files:**
- Create: `static/standing-order.html`
- Modify: `static/app.css`, `tests/test_app.py`

**Interfaces:**
- Consumes: the standing-order routes from Task 2.
- Produces: `/standing-order`, and the styles for dates and buttons that Task 4 uses too.

- [ ] **Step 1: Write the failing test:** `/standing-order` is served, and the page holds every fixed text of its table.
- [ ] **Step 2: Run the tests.** Expected: the new test fails with 404.
- [ ] **Step 3: Build the screen** of requirements 6 and 8 with the texts of the table, as "Look" in the spec says.
- [ ] **Step 4: Run the tests, then open the screen** with a regulars file in a temporary folder: without an order, with an order, with a name and an order of 80 characters, with one date left out and with all four, and with a file that cannot be read. Expected: every moment looks as the table says.
- [ ] **Step 5: Commit.** `Add the Standing order screen`

### Task 4: The Sign in screen

**Files:**
- Create: `static/regulars.html`
- Modify: `static/app.css`, `static/standing-order.html`, `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: `POST /api/session` from Task 2.
- Produces: `/regulars`, to which the Standing order screen leads without a session.

- [ ] **Step 1: Write the failing test:** `/regulars` is served and holds the two fields and the button.
- [ ] **Step 2: Run the tests.** Expected: the new test fails with 404.
- [ ] **Step 3: Build the screen** of requirements 4 and 5, as "Look" in the spec says. Lead to it from the Standing order screen.
- [ ] **Step 4: Run the tests, then open the screen** and sign in with a regular from a temporary file, with a wrong password, and with the app stopped. Expected: all tests pass.
- [ ] **Step 5: Describe both screens and the command** in `README.md`, and commit. `Add the Sign in screen`
