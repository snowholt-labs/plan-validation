# Today, Prices and Takings Implementation Plan

**Goal:** One number for the counter, and two staff screens about money.

**Architecture:** `static/today.html` reads `/api/orders`. `money.py` builds the two staff pages on the server, behind a PIN.

**Tech stack:** Python standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

**Delivery:** One PR for each phase into `plan/orders`, then one PR into `main`.

## Phase 1: Today

### Task 1: The Today screen

**Files:** `static/today.html`, `static/app.css`, `tests/test_today.py`

**Look:** `docs/spec.md`, "Look", `/orders`: the awning, the heading, the colours and the type.

- [x] Write a failing test that `/today` is served.
- [x] Build the screen.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

## Phase 2: Prices and takings

### Task 2: The staff PIN

**Files:** `app.py`, `money.py`, `tests/test_money.py`

- [x] Write failing tests for no PIN, a wrong PIN and the right PIN.
- [x] Ask for the PIN before both staff screens.
- [x] Run the tests. All pass.

### Task 3: The two staff screens

**Files:** `money.py`, `data/prices.json`, `static/app.css`, `tests/test_money.py`

**Look:** `docs/spec.md`, "Look", `/orders`: the awning, the heading, the colours and the type.

- [x] Write failing tests for the prices, the takings, an item without a price, no orders, and files that cannot be read.
- [x] Build both screens.
- [x] Run the tests. All pass.
