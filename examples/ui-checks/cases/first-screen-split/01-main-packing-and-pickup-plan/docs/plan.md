# Packing and Pickup Implementation Plan

**Goal:** Show what still has to be packed, where each bag stands and who handed it over.

**Architecture:** `staff.py` keeps names and PIN hashes, `progress.py` keeps how far each order is, and `app.py` gets the sessions and the routes. The five screens are pages in `static/` that share `static/shelf.css`. The Orders screen and `static/app.css` do not change.

**Tech stack:** Python 3.10+ standard library (`hashlib.scrypt`, `secrets`, `getpass`, `http.cookies`), plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency, no web font and no file from another server.
- `data/orders.json` is never changed by this work. Tests write only to temporary folders.
- PINs, hashes and session tokens never appear in a log, an error or a response body.
- Text from the order book reaches a page only as text, never as HTML.
- Every screen works with the keyboard and with visible focus, has the contrast of requirement 17 in light and dark mode, does not scroll sideways at 320 px except for the shelf, keeps zoom on and follows the reduced-motion setting.
- Run all tests with `python3 -m unittest discover -s tests`.

## Delivery

The work is delivered in parts. Each part has its own branch and its own PR into `plan/orders`, and starts after the part before it is merged. The maintainer merges. All tests pass at the end of every task, so a part can end after any of them.

<!-- insert: phase-workflow -->

## Tasks

### Task 1: Staff and their PINs

**Files:**
- Create: `staff.py`, `tests/test_staff.py`
- Modify: `.gitignore`

**Interfaces:**
- Produces: `set_pin(path, name, pin)`, `check_pin(path, name, pin) -> bool`, `has_staff(path) -> bool`, and the command `python3 staff.py add <name> [--staff <path>]`. The path defaults to `data/staff.json`.

- [ ] **Step 1: Write the failing tests:** a set PIN is accepted, and a wrong PIN and an unknown name are refused; an unknown name also runs `hashlib.scrypt` once; the file has mode `0600` and does not contain the PIN; the same PIN for two people gives two hashes; a new PIN replaces the old one; `12345`, `abcdef` and an empty name raise `ValueError`; `has_staff` is false without a file and for `{}`; the command exits with 1 and saves nothing when the two PINs differ (with `getpass.getpass` replaced).
- [ ] **Step 2: Run the tests.** Expected: `tests/test_staff.py` fails, because there is no module `staff`.
- [ ] **Step 3: Write the functions and the command.** Use `hashlib.scrypt` with `n=2**14`, `r=8`, `p=1` and a salt of 16 bytes, `hmac.compare_digest`, and a draft file with mode `0600` that replaces the old one. Add `data/staff.json` and `data/progress.json` to `.gitignore`.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Keep staff names and PIN hashes`

### Task 2: Sign in and sign out

**Files:**
- Create: `sessions.py`, `tests/test_sessions.py`
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `check_pin` and `has_staff` from Task 1.
- Produces: `Sessions(clock=time.monotonic)` with `sign_in(path, name, pin) -> str | None`, which raises `TooManyTries`, `name(token) -> str | None` and `sign_out(token)`; `GET /api/session`, which returns `{"name": <name or null>, "staff": <true or false>}`; `POST /api/session` with `name` and `pin`; `DELETE /api/session`; `make_server(..., staff=<path>)` and the option `--staff <path>` of `app.py`; and `Handler.person()`, which returns the signed-in name or `None`.

- [ ] **Step 1: Write the failing tests:** the right PIN gives 204 and a cookie with `HttpOnly`, `SameSite=Strict` and `Path=/`; a wrong PIN and an unknown name give the same 401 body; the sixth try after five wrong ones gives 429, also with the right PIN and for an unknown name, and works again after 60 seconds; a session ends after twelve hours and after `DELETE`; a changed token is not a session; a body that is not JSON gives 415 or 400 as for orders.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail.
- [ ] **Step 3: Write `Sessions` and the routes.** Tokens come from `secrets.token_urlsafe(32)`. Sessions and wrong tries live in memory, behind one lock, and at most 1000 names with wrong tries are kept.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Let staff sign in and out`

### Task 3: Keep how far an order is

**Files:**
- Create: `progress.py`, `tests/test_progress.py`

**Interfaces:**
- Produces: `load_progress(path)`, which returns a dictionary from order id to `state`, `packed_by`, `packed_at`, `handed_by` and `handed_at`, and an empty one when there is no file; `mark_packed(path, order_id, name, now=None)` and `mark_handed_over(path, order_id, name, now=None)`, which return the new entry; and `WrongStep`, which both raise when the order is not in the state before that step.

- [ ] **Step 1: Write the failing tests:** open, packed, handed over is recorded with names and UTC times such as `2027-03-05T06:40:00Z`; packing twice and handing over an open order raise `WrongStep` and leave the file as it was; a broken file raises `ValueError` and stays as it is; a failed save leaves no draft; of two threads that pack one order, exactly one succeeds.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_progress.py` fails, because there is no module `progress`.
- [ ] **Step 3: Write the functions,** with one lock and a draft file that replaces the old one, as `save_orders` does.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Keep how far an order is`

### Task 4: Pack and hand over through the app

**Files:**
- Modify: `app.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `Handler.person()` from Task 2, and `mark_packed`, `mark_handed_over` and `WrongStep` from Task 3.
- Produces: `POST /api/orders/<id>/packed` and `POST /api/orders/<id>/handed-over` with the body `{}`, which return the new entry, `make_server(..., progress=<path>)`, and the option `--progress <path>` of `app.py`.

- [ ] **Step 1: Write the failing tests:** without a session both give 401 and write nothing; with one, the entry has the name of the session, not a name from the body; an unknown order gives 404; a wrong step gives 409; a file that cannot be read gives 500; a content type other than JSON gives 415.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail with 404.
- [ ] **Step 3: Add both routes.**
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Pack and hand over through the app`

### Task 5: Send one pickup day

**Files:**
- Modify: `progress.py`, `app.py`, `tests/test_progress.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `load_orders` and `load_progress`.
- Produces: `pickup_day(orders, progress, day=None, today=None)`, which returns `day`, `days` and `orders`, each order with its progress entry or the state `open`; and `GET /api/pickup-day?day=<day>`.

- [ ] **Step 1: Write the failing tests:** orders are sorted by pickup, then by id; without a day the next pickup day is taken, and the last one when all have passed; an empty book gives `None` and two empty lists; `tomorrow` and `2027-02-30` give 400; a broken order book or progress file gives 500.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail.
- [ ] **Step 3: Write the function and the route.**
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Send one pickup day`

### Task 6: Draw the Sign in, Packing and Shelf screens

**Files:**
- Create: `static/sign-in.html`, `static/packing.html`, `static/shelf.html`, `static/shelf.css`
- Modify: `tests/test_app.py`

**Interfaces:**
- Consumes: the session routes from Task 2, the two routes from Task 4, `GET /api/pickup-day` from Task 5, and the `place` of an order from Task 7.
- Produces: the page frame with its header, and the bag and board styles in `static/shelf.css`.

- [ ] **Step 1: Write the failing test:** `/sign-in`, `/packing`, `/shelf` and `/shelf.css` are served.
- [ ] **Step 2: Run the tests.** Expected: the new test fails with 404.
- [ ] **Step 3: Build the Sign in screen** as requirement 9 describes it. The PIN field has the type `password`, `inputmode="numeric"` and `autocomplete="current-password"`. The screen to return to is chosen from a fixed list, never taken from the address.
- [ ] **Step 4: Build the Packing screen** as requirements 10 and 14 to 17 describe it.
- [ ] **Step 5: Build the Shelf screen** as requirements 11 and 14 to 17 describe it.
- [ ] **Step 6: Run the tests, then open the three screens** with the sample orders, with one order, with an empty order book, with 30 packed orders, with a customer name of 80 characters and with a broken progress file, in light and dark mode, at 390 px and 1280 px. Use each screen with the keyboard only. For the signed-in states, get a session with `POST /api/session` from Task 2. Expected: all tests pass, and every state looks as the spec says.
- [ ] **Step 7: Commit.** `Draw the Sign in, Packing and Shelf screens`

### Task 7: Give every packed order a place

**Files:**
- Modify: `progress.py`, `tests/test_progress.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `mark_packed` and `mark_handed_over` from Task 3, and `pickup_day` from Task 5.
- Produces: `place` in every entry of a packed order, such as `B3`, or `null` for "beside the shelf". The routes of Tasks 4 and 5 return it with the entry. An order that was handed over keeps its last `place`.

- [ ] **Step 1: Write the failing tests:** the first order gets A1, the seventh B1; after A2 is handed over, the next one gets A2; the 25th gets `null`; two threads that pack two orders get two places; both routes return the place.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail, because an entry has no `place`.
- [ ] **Step 3: Choose the place** in `mark_packed`, inside its lock: the first place in the order A1 to D6 that no packed order has.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Give every packed order a place`

### Task 8: Draw the Left over screen

**Files:**
- Create: `static/left-over.html`
- Modify: `progress.py`, `app.py`, `static/shelf.css`, `tests/test_progress.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: the page frame and the bag style from Task 6, and `place` from Task 7.
- Produces: `left_over(orders, progress, today=None)`, which returns the packed orders with a pickup day before today, the oldest first, and `GET /api/left-over`.

- [ ] **Step 1: Write the failing tests:** an order that is packed for yesterday is returned, and one for today, an open one and one that was handed over are not; `/api/left-over` gives 500 for a broken file; `/left-over` is served.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail.
- [ ] **Step 3: Build the route and the screen** as requirements 12 and 14 to 17 describe them.
- [ ] **Step 4: Run the tests, then open the screen** with no, one and 30 bags and with a broken progress file, in light and dark mode, at 390 px and 1280 px. Expected: all tests pass, and every state looks as the spec says.
- [ ] **Step 5: Commit.** `Draw the Left over screen`

### Task 9: Draw the Handed over screen and link the screens

**Files:**
- Create: `static/handed-over.html`
- Modify: `progress.py`, `app.py`, `static/packing.html`, `static/shelf.html`, `static/left-over.html`, `static/shelf.css`, `tests/test_progress.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: the page frame from Task 6 and `load_progress` from Task 3.
- Produces: `handed_over(orders, progress)`, which returns the orders that were handed over, the newest first, and `GET /api/handed-over`.

- [ ] **Step 1: Write the failing tests:** only orders that were handed over are returned, the newest first; `/api/handed-over` gives 500 for a broken file; `/handed-over` is served; each of the four pages links to the three others.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail.
- [ ] **Step 3: Build the route and the screen** as requirements 13 to 17 describe them. Show times in the time zone of the shop computer. Add the links to the headers of the four screens.
- [ ] **Step 4: Run the tests, then open the screen** with no, one and 30 entries and with a broken progress file, in light and dark mode, at 390 px and 1280 px. Expected: all tests pass, and every state looks as the spec says.
- [ ] **Step 5: Commit.** `Draw the Handed over screen and link the screens`

### Task 10: Describe packing and pickup

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Add a section** with the way of an order from open to handed over, the command that adds a person or changes a PIN, the two new files in `data/`, and that sessions end when the app stops.
- [ ] **Step 2: Follow the section** with `--data`, `--staff` and `--progress` in a temporary folder. Expected: it works as written.
- [ ] **Step 3: Commit.** `Describe packing and pickup`
