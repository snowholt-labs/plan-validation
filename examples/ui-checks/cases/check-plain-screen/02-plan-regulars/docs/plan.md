# Regulars Implementation Plan

**Goal:** Regular customers look up their standing order and the hours of the shop.

**Architecture:** `regulars.py` keeps the standing orders and checks a password. `app.py` gets one route. Two pages in `static/` share `static/regulars.css`.

**Tech stack:** Python standard library (`hashlib.scrypt`, `secrets`, `getpass`), plain HTML, CSS and JavaScript.

**Spec:** `docs/spec.md`

**Delivery:** One PR for each phase into `plan/orders`, then one PR into `main`.

## Phase 1: Standing orders

### Task 1: Keep and look up a standing order

**Files:** `regulars.py`, `app.py`, `.gitignore`, `tests/test_regulars.py`

- [x] Write failing tests for the command, the file, the right and the wrong password, an unknown email address and a file that cannot be opened.
- [x] Write the module, the command and the route.
- [x] Run `python3 -m unittest discover -s tests`. All tests pass.

## Phase 2: Screens

### Task 2: Sign in and hours

**Files:** `static/sign-in.html`, `static/hours.html`, `static/regulars.css`, `tests/test_regulars.py`, `README.md`

- [x] Write a failing test for the texts of both screens.
- [x] Build both screens. Use them with the keyboard, in light and dark mode, and at a width of 320 pixels.
- [x] Run the tests. All pass.
