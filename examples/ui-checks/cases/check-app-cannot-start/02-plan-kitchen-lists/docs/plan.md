# Kitchen Lists Implementation Plan

**Goal:** Two pages that the kitchen prints: what to bake, and who comes when.

**Architecture:** `lists.py` turns the orders into two HTML pages. `app.py` serves them.

**Tech stack:** Python standard library, plain HTML.

**Spec:** `docs/spec.md`

**Delivery:** One phase, one PR into `plan/orders`, then one PR into `main`.

## Phase 1: The two lists

### Task 1: The pages

**Files:** `lists.py`, `tests/test_lists.py`

**Look:** `docs/spec.md`, "Look": no style sheet, no colours, no pictures.

- [x] Write failing tests for both lists, for no orders, and for names with special signs.
- [x] Add `bake_list` and `pickup_list`.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

### Task 2: The addresses

**Files:** `app.py`, `tests/test_lists.py`

- [x] Write failing tests for `/bake-list` and `/pickup-list`, also with an order book that cannot be read.
- [x] Serve both pages.
- [x] Run the tests. All pass.
