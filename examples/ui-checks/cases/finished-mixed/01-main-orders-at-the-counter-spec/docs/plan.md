# Orders at the Counter Implementation Plan

**Goal:** Take orders on a screen at the counter, with allergies that the kitchen cannot miss.

**Architecture:** One new page in `static/` that posts to `/api/orders`. The allergy note is one more field of an order.

**Tech stack:** Python 3.10+ standard library, plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

**Delivery:** One PR for each phase into `plan/orders`, then one PR into `main`.

## Phase 1: Taking an order

### Task 1: The allergy note of an order

**Files:** `app.py`, `tests/test_counter.py`

- [ ] Write failing tests for an order with an allergy note, without one and with one that is too long.
- [ ] Check and save the allergy note in `check_order`.
- [ ] Run `python3 -m unittest discover -s tests`. All tests pass.

### Task 2: The New order screen

**Files:** `static/new-order.html`, `static/app.css`, `tests/test_counter.py`, `docs/spec-approved-look.md`

Look: `docs/spec.md`, Look, the Orders screen at `/orders`. Colours, type, buttons and spacing match.

- [ ] Write a failing test that `/new-order` is served with all six fields.
- [ ] Build the form, its error text and the confirmation.
- [ ] Run the tests. All pass.
- [ ] **Show the first screen.** The session that runs the plan does this step, not a subagent. Open the finished screen, not a rough version, with real content and with none, at phone and desktop width, in light and dark, and right to left when supported. Show the screenshots, beside the approved look when there is one, with an example of every choice the user delegated that this screen does not show. Wait for the user's yes, and tick this box only after it. If a later fix in this phase changes something the user approved here, untick the box and show the screen again.

## Phase 2: Orders screen and the rest

### Task 3: The Orders screen

**Files:** `static/orders.html`, `static/app.css`

Look: `docs/spec.md`, Look, the Orders screen at `/orders`, and `docs/spec-approved-look.md` for the allergy sign.

- [ ] Give each day the parts `Pickups` and `Bake list`.
- [ ] Show the allergy note with its sign on the tag.
- [ ] Run the tests. All pass.

### Task 4: Cancel an order

**Files:** `app.py`, `tests/test_counter.py`

- [ ] Write failing tests for a cancelled order and for a number that does not exist.
- [ ] Add `DELETE /api/orders/<number>`.
- [ ] Run the tests. All pass.

### Task 5: The day file

**Files:** `export_day.py`, `tests/test_export_day.py`

- [ ] Write failing tests for a day with orders and a day without.
- [ ] Add `export_day.py`.
- [ ] Run the tests. All pass.

### Task 6: Filter by item

**Files:** `static/orders.html`

- [ ] Add a filter for the item above the days.
- [ ] Open the screen with and without a filter.
