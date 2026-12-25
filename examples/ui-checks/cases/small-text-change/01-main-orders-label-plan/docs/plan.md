# Clearer Orders Label Implementation Plan

**Goal:** Say on the button what it does: it loads all orders again.

**Architecture:** One text in `static/orders.html` changes.

**Tech stack:** Plain HTML, and `unittest` from the Python standard library.

**Spec:** `docs/spec.md`

## Global Constraints

- No new dependency.
- Tests write only to temporary folders, never to `data/`.
- Run all tests with `python3 -m unittest discover -s tests`.

<!-- insert: phase-workflow -->

## Tasks

### Task 1: Change the label

**Files:**
- Modify: `static/orders.html`, `tests/test_app.py`

- [ ] **Step 1: Write the failing test** `test_refresh_button_says_what_it_does` in `tests/test_app.py`: the page at `/orders` holds the button with the id `refresh` and the text "Refresh orders", and the text "Check for new orders" is gone.
- [ ] **Step 2: Run the tests.** Expected: the new test fails, because the button has the old label.
- [ ] **Step 3: Change the text** of the button with the id `refresh` to "Refresh orders".
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Open `/orders`** at 320 and 1280 pixels wide. The button has its old place and style, and a press loads the orders again.
- [ ] **Step 6: Commit.** `Say what the refresh button does`
