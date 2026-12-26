# Closed Days Implementation Plan

**Goal:** Keep the days on which the bakery is closed, and show them in the bake list.

**Architecture:** Two small command-line programs beside `app.py`. They read the order book through `app.load_orders`.

**Tech stack:** Python 3.10+ standard library.

**Spec:** `docs/spec.md`

**Delivery:** One PR for each phase into `plan/orders`, then one PR into `main`.

## Phase 1: Closed days

### Task 1: The file and its rules

**Files:** `closed_days.py`, `data/closed-days.json`, `tests/test_closed_days.py`

- [ ] Write failing tests for adding a day and for each value that is refused.
- [ ] Add `load_days` and `add_day`.
- [ ] Run `python3 -m unittest discover -s tests`. All tests pass.

### Task 2: The command

**Files:** `closed_days.py`, `tests/test_closed_days.py`

- [ ] Write failing tests for `add` and `list`.
- [ ] Add the command line.
- [ ] Run the tests. All pass.

## Phase 2: Bake list

### Task 3: The bake list of a day

**Files:** `bake_list.py`, `tests/test_bake_list.py`

- [ ] Write failing tests for the totals, a closed day and a day without orders.
- [ ] Add `bake_list.py`.
- [ ] Run the tests. All pass.
