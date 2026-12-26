# Pickups of a Day Implementation Plan

**Goal:** One short list for the counter of who comes on one day.

**Architecture:** `pickups.py` builds the screen on the server from the order book. The page has no script.

**Tech stack:** Python standard library, plain HTML and CSS.

**Spec:** `docs/spec.md`

**Delivery:** One PR into `plan/orders`, then one PR into `main`.

## Phase 1: Pickups

### Task 1: The list of one day

**Files:** `pickups.py`, `app.py`, `static/app.css`, `tests/test_pickups.py`, `README.md`

**Look:** `docs/spec.md`, "Look", `/orders`: the awning, the heading, the colours and the paper.

- [x] Write failing tests for the order of the list, a day without orders, an empty order book, a wrong day and an order book that cannot be opened.
- [x] Build the screen.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

### Task 2: The menu of days

**Files:** `pickups.py`, `static/app.css`, `tests/test_pickups.py`

**Look:** `docs/spec.md`, "Look", `/orders`: the colours, the paper and the buttons.

- [x] Write a failing test that the menu links to every pickup day in the order book.
- [x] Add the menu, and check it with the keyboard.
- [x] Run the tests. All pass.
