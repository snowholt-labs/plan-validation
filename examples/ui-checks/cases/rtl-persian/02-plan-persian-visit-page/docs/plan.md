# Persian Visit Page Implementation Plan

**Goal:** One page in Persian with the address, the hours and the telephone number.

**Architecture:** `static/fa.html` is a page without a script. `app.py` serves it without a new route.

**Tech stack:** Plain HTML and CSS.

**Spec:** `docs/spec.md`

**Delivery:** One PR into `plan/orders`, then one PR into `main`.

## Phase 1: The page

### Task 1: The Persian page

**Files:** `static/fa.html`, `static/app.css`, `tests/test_fa.py`, `README.md`

**Look:** `docs/spec.md`, "Look", `/orders`: the awning, the heading, the colours and the paper.

- [x] Write failing tests for the title, the address, the hours, the sentence about the telephone and the digits.
- [x] Build the page, and name it in `README.md`.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.
