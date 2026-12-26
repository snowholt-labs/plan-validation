# Visit Page Implementation Plan

**Goal:** One page that tells new neighbours what we bake, when we are open and where we are.

**Architecture:** A new module, `hours.py`, reads the hours and works out whether the shop is open. `app.py` gives it one address, and one new page in `static/` shows it.

**Tech stack:** Python 3.10+ standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- `/api/orders`, `data/orders.json` and the Orders screen do not change.
- The page works with the keyboard and from 320 pixels wide, with the contrast of requirement 5.
- Run all tests with `python3 -m unittest discover -s tests`.

<!-- insert: phase-workflow -->

## Phase 1: Hours

### Task 1: Work out the hours

**Files:**
- Create: `hours.py`, `data/hours.json`, `tests/test_hours.py`

**Interfaces:**
- Produces: `load_hours(path)`, which returns seven entries or raises `ValueError`, and `hours_now(hours, now)`, which returns `{"days": [...], "open": true, "until": "18:00", "next": null}` or, when closed, `next` with a day and a time.

- [ ] **Step 1: Write the failing tests:** Wednesday 09:00 is open until 18:00; Wednesday 18:00 is closed and opens Thursday at 07:00; Saturday 15:00 opens Tuesday at 07:00; six days, a wrong time and a closing time before the opening time raise `ValueError`.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_hours.py` fails, because there is no module `hours`.
- [ ] **Step 3: Write both functions** and `data/hours.json` with the hours of requirement 1.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Work out the hours of the shop`

### Task 2: Serve the hours

**Files:**
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: both functions from Task 1.
- Produces: `GET /api/hours`, and `Handler.now(self)`, which the tests replace with a fixed time.

- [ ] **Step 1: Write the failing tests:** the answer for Wednesday 09:00, and status 500 for a file that cannot be read.
- [ ] **Step 2: Run the tests.** Expected: they fail with status 404.
- [ ] **Step 3: Add the route.**
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Serve the hours of the shop`

## Phase 2: The page

### Task 3: The Visit page

**Files:**
- Create: `static/visit.html`, `static/visit.css`
- Modify: `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: `GET /api/hours` from Task 2.
- Produces: `/visit`, which `app.py` serves from `static/visit.html` without a new route.

- [ ] **Step 1: Write the failing test:** `/visit` is served and holds every fixed text of requirement 3 and the table.
- [ ] **Step 2: Run the tests.** Expected: the new test fails with status 404.
- [ ] **Step 3: Build the page** with the layout of `docs/mockups/visit.html`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Open the page** while the shop is open and while it is closed, with a file that cannot be read, and with long texts in its place, at 320 and 1280 pixels wide. Use it with the keyboard only.
- [ ] **Step 6: Describe the page** in `README.md`, and commit. `Add the Visit page`
