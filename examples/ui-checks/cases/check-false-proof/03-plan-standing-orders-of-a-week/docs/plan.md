# Standing Orders Implementation Plan

**Goal:** Add the orders that repeat every week with one command.

**Architecture:** One command-line program beside `app.py`. It saves through `app.save_orders`.

**Tech stack:** Python 3.10+ standard library.

**Spec:** `docs/spec.md`

**Delivery:** One PR for each phase into `plan/orders`, then one PR into `main`.

## Phase 1: The file

### Task 1: Read and check the standing orders

**Files:** `standing.py`, `data/standing.json`, `tests/test_standing.py`

- [x] Write failing tests for reading the file and for wrong values.
- [x] Add `load_standing` and `check_entry`.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

## Phase 2: Adding a week

### Task 2: Orders of a week

**Files:** `standing.py`, `tests/test_standing.py`

- [x] Write failing tests for the pickup days, a second run and paused entries.
- [x] Add `add_week`.
- [x] Run the tests. All pass.

### Task 3: The command

**Files:** `standing.py`, `tests/test_standing.py`

- [x] Write failing tests for the output, a date that is not a Monday and a file with a wrong entry.
- [x] Add the command line.
- [x] Run the tests. All pass.
