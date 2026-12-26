# Baking Classes Implementation Plan

**Goal:** Show customers the next baking classes on their phone.

**Architecture:** `classes.py` builds the screen on the server from `data/classes.json`. The page has no script.

**Tech stack:** Python standard library, plain HTML and CSS.

**Spec:** `docs/spec.md`

**Delivery:** One PR into `plan/orders`, then one PR into `main`.

## Decisions

- Decided by the owner on 10 December 2026: a full class stays on the screen and says `Full`, because people ask for a place that becomes free.

## Phase 1: Classes

### Task 1: The next classes

**Files:** `classes.py`, `app.py`, `tests/test_classes.py`

- [x] Write failing tests: the next four classes in their order, a class that has passed, a full class, no class, and a list that cannot be opened.
- [x] Read the list and build the page for the next four classes.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

### Task 2: The look of the slate

**Files:** `static/classes.css`, `classes.py`, `README.md`

**Look:** `docs/spec.md`, "Look", `docs/mockups/classes.html`: the colours, the type, the order and the large day.

- [x] Take the styles from the mockup.
- [x] Open the screen at phone and desktop width, and compare it with the mockup.
- [x] Run the tests. All pass.
