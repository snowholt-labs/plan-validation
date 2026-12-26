# Order Count Implementation Plan

**Goal:** Show on the Orders screen how many orders are waiting.

**Architecture:** The script of `static/orders.html` already counts orders and days for screen readers. The same words become visible under the heading.

**Tech stack:** Plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

**Delivery:** One phase, one PR into `plan/orders`, then one PR into `main`.

## Phase 1: The count

### Task 1: The count under the heading

**Files:** `static/orders.html`, `tests/test_count.py`

- [x] Write a failing test that the page has a place for the count under the heading, and that it starts hidden.
- [x] Fill and show it when the book is open, and hide it in every other state.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.
