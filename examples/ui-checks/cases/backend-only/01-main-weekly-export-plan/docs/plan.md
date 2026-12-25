# Weekly Order Export Implementation Plan

**Goal:** Write a week of orders to a CSV file with one command, and record when each new order was taken.

**Architecture:** The functions for the order book move from `app.py` to `storage.py`. The app and a new command, `export_orders.py`, both import them. New orders get a `taken_at` time in the file, which the web interface leaves out.

**Tech stack:** Python 3.10+ standard library: `argparse`, `csv`, `datetime`, `json`, `unittest`.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- The fields in the responses of `/api/orders` do not change.
- Tests write only to temporary folders, never to `data/orders.json`.
- Run all tests with `python3 -m unittest discover -s tests`.

## Phase 1: Storage

### Task 1: Move the order book functions to `storage.py`

**Files:**
- Create: `storage.py`, `tests/test_storage.py`
- Modify: `app.py`

**Interfaces:**
- Produces: `OrderError`, `load_orders(path)`, `save_orders(path, orders)`, `check_order(values)` and `add_order(path, values)` in `storage.py`, with their present behavior.

- [ ] **Step 1: Write the failing tests** in `tests/test_storage.py`: `load_orders` returns what `save_orders` wrote, including a name with "é"; it raises `ValueError` for `{}`, `[{}]` and broken JSON; `add_order` gives the first order in an empty book the id 1.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_storage.py` fails, because there is no module `storage`.
- [ ] **Step 3: Move** the five names, `PICKUP_FORMAT` and `save_lock` from `app.py` to `storage.py`, and import what `app.py` still uses.
- [ ] **Step 4: Run the tests.** Expected: all pass, with `tests/test_app.py` unchanged.
- [ ] **Step 5: Commit.** `Move the order book functions to storage.py`

### Task 2: Record when an order was taken

**Files:**
- Modify: `storage.py`, `app.py`, `tests/test_storage.py`, `tests/test_app.py`

**Interfaces:**
- Consumes: `add_order` and `load_orders` from Task 1.
- Produces: `add_order(path, values, now=None)`, where `now` is an aware `datetime` that defaults to the present time, and `public_order(order)`, which returns a copy of an order without `taken_at`.

- [ ] **Step 1: Write the failing tests.** In `tests/test_storage.py`: with `now` set to 15:05 at UTC+1, the saved order has `taken_at` `2027-03-01T14:05:00Z`; a `taken_at` in the values is ignored; the orders already in the file are unchanged. In `tests/test_app.py`: neither `GET` nor `POST /api/orders` returns `taken_at`. Change `test_new_order_is_saved_with_the_next_id` there to compare the saved order without `taken_at`.
- [ ] **Step 2: Run the tests.** Expected: the new tests in `tests/test_storage.py` fail, because `add_order` has no `now`.
- [ ] **Step 3: Set `taken_at`** in `add_order`, in UTC, to the second, with a `Z` at the end. Pass every order through `public_order` before `app.py` sends it.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Record when an order was taken`

## Phase 2: Export

### Task 3: Turn orders into CSV

**Files:**
- Create: `export_orders.py`, `tests/test_export.py`

**Interfaces:**
- Produces: `select_orders(orders, first, last)`, which takes two `date` values and returns the sorted orders in that range, and `to_csv(orders)`, which returns the text of the file without the byte order mark.

- [ ] **Step 1: Write the failing tests:** pickups on the first and the last day are included, and the days around them are not; equal pickups are sorted by id; the header and the column order match the spec; an order without `taken_at` gets an empty cell; a customer with a comma, a quote and a line break reads back unchanged with `csv.reader`; for each of the six characters in requirement 8, a customer and an item that start with it get the apostrophe; the note appears nowhere; no orders give only the header.
- [ ] **Step 2: Run the tests.** Expected: `tests/test_export.py` fails, because there is no module `export_orders`.
- [ ] **Step 3: Write both functions** with `csv.writer` and its default settings.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Turn orders into CSV`

### Task 4: Add the export command

**Files:**
- Modify: `export_orders.py`, `tests/test_export.py`

**Interfaces:**
- Consumes: `load_orders` from Task 1, and `select_orders` and `to_csv` from Task 3.
- Produces: `main(argv=None) -> int`, and the command in requirement 5.

- [ ] **Step 1: Write the failing tests,** which run the command with `subprocess` on an order book in a temporary folder: the file starts with the byte order mark and holds the expected rows, the exit code is 0 and the output names the count; the file mode is `0600`; the order book is byte-identical afterwards; a wrong date and a `--from` later than `--to` exit with 2; a broken order book, an existing output file and an output folder that does not exist exit with 1; after each failure no new file exists, and an existing one is unchanged.
- [ ] **Step 2: Run the tests.** Expected: the new tests fail, because the command does nothing yet.
- [ ] **Step 3: Write `main`.** Read the order book and build the whole text first. Then create the file with `os.open` and the flags `O_WRONLY | O_CREAT | O_EXCL` and mode `0o600`, and remove it when writing fails.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.** `Add the weekly export command`

### Task 5: Describe the export

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Add a section** with the command, the columns, what an empty `taken_at` means, and that the file holds customer names.
- [ ] **Step 2: Run the command from the section** with `--output` in a temporary folder. Expected: it exits with 0 and writes the orders of that week.
- [ ] **Step 3: Commit.** `Describe the weekly export`
