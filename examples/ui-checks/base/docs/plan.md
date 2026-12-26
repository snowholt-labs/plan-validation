# Order Book Implementation Plan

**Goal:** Give the counter and the kitchen one list of orders.

**Architecture:** One `http.server` app serves the pages in `static/` and a small JSON interface. Orders are kept in one JSON file.

**Tech stack:** Python 3.10+ standard library, plain HTML and CSS.

**Spec:** `docs/spec.md`

## Tasks

### Task 1: Orders and their file

**Files:** `app.py`, `data/orders.json`, `tests/test_app.py`

- [x] Write failing tests for reading, checking and adding orders, and for a file that cannot be read.
- [x] Add `load_orders`, `save_orders`, `check_order` and `add_order`, and the two `/api/orders` routes.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

### Task 2: The Orders screen

**Files:** `static/orders.html`, `static/app.css`, `app.py`, `tests/test_app.py`

- [x] Write a failing test that `/`, `/orders` and `/app.css` are served, and that nothing outside `static/` is.
- [x] Build the screen as `docs/spec.md` describes it, with its loading, empty and failed states.
- [x] Run the tests, then open the screen in light and dark mode and at phone width.
