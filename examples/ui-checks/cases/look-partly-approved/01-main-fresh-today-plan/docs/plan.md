# Fresh Today Implementation Plan

**Goal:** Show customers what is out of the oven today, from a list that the counter keeps.

**Architecture:** A new module, `bakes.py`, keeps the bakes in their own JSON file, and `app.py` gives it three addresses. Two new pages in `static/` read them. The server works out the state and the order of the bakes, so the pages only draw them.

**Tech stack:** Python 3.10+ standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- `/api/orders` and `data/orders.json` do not change.
- Tests write only to temporary folders, never to `data/`.
- Pages put text from the server into the page with `textContent`, never as HTML.
- Both screens work with the keyboard, in light and dark mode and from 320 pixels wide, with the contrast of requirement 14.
- Run all tests with `python3 -m unittest discover -s tests`.

<!-- insert: phase-workflow -->

## Phase 1: The list of bakes

### Task 1: Keep the bakes of the day

**Files:**
- Create: `files.py`, `bakes.py`, `data/bakes.json` (holds `[]`), `tests/test_bakes.py`
- Modify: `app.py`

**Interfaces:**
- Produces in `files.py`: `save_json(path, value)`, the one-step write that `save_orders` in `app.py` does now. `save_orders` calls it.
- Produces in `bakes.py`: `ITEMS`, a tuple of the five names in the order of requirement 1; `BakeError(ValueError)`, with the `field` of requirement 4; `load_bakes(path)`; `add_bake(path, values, now)`; `mark_bake(path, values, now)`; and `bakes_of_today(bakes, now)`, which returns the sorted list of requirement 3. `now` is a `datetime` in the time of the shop computer.
- A stored bake is `{"id": 1, "item": "Rye loaf", "ready": "2027-03-05T07:00", "sold_out": false}`.

- [ ] **Step 1: Write the failing tests** in `tests/test_bakes.py`: the first bake gets id 1 and the date of `now`; an unknown item, `7:00`, `24:00` and a number as time raise `BakeError` with the name of the value and its `field`, and nothing is saved; the twelfth bake of a day is saved, the thirteenth is refused with the field `day`, and one on the next day is saved; a bake is `later` one minute before its time and `ready` at its time; a marked one is `sold_out` and comes last; two with the same time are sorted by id; yesterday's bakes are not returned and stay in the file; marking works in both directions; marking an unknown id, one of yesterday, or with a text instead of true or false raises `BakeError`; `{}`, `[{}]` and broken JSON raise `ValueError` and leave the file unchanged.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_bakes.py` fails, because there is no module `bakes`.
- [ ] **Step 3: Write `files.py` and `bakes.py`.** One lock covers reading, checking and saving in `add_bake` and `mark_bake`, as `save_lock` does for the orders.
- [ ] **Step 4: Run the tests.** Expected: all pass, with `tests/test_app.py` unchanged.
- [ ] **Step 5: Commit.** `Keep the bakes of the day`

### Task 2: Serve the bakes

**Files:**
- Modify: `app.py`, `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: everything that Task 1 produces in `bakes.py`.
- Produces: `GET /api/bakes`, `POST /api/bakes` and `POST /api/bakes/sold-out` as in requirements 3 to 6; `make_server(port, data=DATA, handler=Handler, bakes=BAKES)`; the option `--bakes`; and `Handler.now(self)`, which returns `datetime.now()` and which the tests replace with a fixed time.

- [ ] **Step 1: Write the failing tests** in `tests/test_app.py`, with a temporary bakes file and 2027-03-05 09:40 as the time: an empty file gives the five items, `09:40` and no bakes; an added bake comes back with status 201 and is in the next `GET`; marking it changes its state to `sold_out`; a wrong item, a wrong time and an unknown id give 400 with a message that names the value, the first two with its `field`; a wrong content type gives 415, a body over the limit 413 and broken JSON 400 at both addresses; an unreadable file gives 500 without `bakes` in the answer and stays unchanged; `/api/orders` answers as before.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404.
- [ ] **Step 3: Add the routes.** Move the checks of the type, the length and the JSON from `do_POST` to one method that all three `POST` addresses use.
- [ ] **Step 4: Describe** `--bakes` and `data/bakes.json` in `README.md`.
- [ ] **Step 5: Run the tests.** Expected: all pass.
- [ ] **Step 6: Commit.** `Serve the bakes of the day`

## Phase 2: The counter

### Task 3: The Bakes screen

**Files:**
- Create: `static/bakes.html`, `static/fresh-today.css`
- Modify: `static/orders.html`, `tests/test_app.py`

**Interfaces:**
- Consumes: the three addresses from Task 2.
- Produces: `/bakes`, which `app.py` serves from `static/bakes.html` without a new route, and `static/fresh-today.css`, the stylesheet of both new screens.

- [ ] **Step 1: Write the failing tests:** `/bakes` and `/fresh-today.css` are served; the page holds every fixed text from the table for the Bakes screen; the Orders page links to `/bakes`.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404 or a missing link.
- [ ] **Step 3: Build the screen** of requirements 7 to 9 with the layout of `docs/mockups/fresh-today.html` and the texts of its table. The link to Fresh today follows in Task 4, with its page. The items are a group of radio buttons. While a request runs, its button cannot be pressed again.
- [ ] **Step 4: Add the link** "Bakes" to the Orders screen, with the class `button`.
- [ ] **Step 5: Run the tests.** Expected: all pass.
- [ ] **Step 6: Open the screen** with `--bakes` and a file in a temporary folder: with no bake, with one and with twelve; with a wrong time, with a file that cannot be read, and with the app stopped before "Add to the list" is pressed. Look at each in light and dark mode, 320 and 1280 pixels wide. Add a bake and mark it with the keyboard only.
- [ ] **Step 7: Commit.** `Add the Bakes screen`

## Phase 3: The display

### Task 4: The Fresh today screen

**Files:**
- Create: `static/fresh-today.html`, `static/drawings.js`
- Modify: `static/orders.html`, `static/bakes.html`, `static/fresh-today.css`, `tests/test_app.py`, `README.md`

**Interfaces:**
- Consumes: `GET /api/bakes` from Task 2 and `static/fresh-today.css` from Task 3.
- Produces: `/fresh-today`, and `static/drawings.js`, which adds the item drawings to the page and has the function `drawingFor(item)`. Orders and Fresh today both load it.

- [ ] **Step 1: Write the failing tests:** `/fresh-today` and `/drawings.js` are served; the page holds every fixed text from the table for the Fresh today screen; Orders and Fresh today both load `drawings.js`; the Bakes page links to `/fresh-today`.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with status 404 or a missing link.
- [ ] **Step 3: Move the four item symbols,** `bag` and the list that matches words to drawings from `orders.html` to `drawings.js`. The Orders screen looks and works as before.
- [ ] **Step 4: Build the screen** of requirements 10 to 12 with the layout of `docs/mockups/fresh-today.html` and the texts of its table. `fresh-today.css` sets the colours of the drawings on this screen. Add the link to it on the Bakes screen.
- [ ] **Step 5: Run the tests.** Expected: all pass.
- [ ] **Step 6: Open the screen** with `--bakes` and a file in a temporary folder: with no bake, with one, and with twelve in all three states at 1920 by 1080 pixels; with a file that cannot be read from the start, and with one that breaks after the first load. Look at each in light and dark mode, and 320 pixels wide. Open Orders and compare its drawings with those before the change.
- [ ] **Step 7: Describe both screens** in `README.md`: who uses which, and that Fresh today belongs on the second display.
- [ ] **Step 8: Commit.** `Add the Fresh today screen`
