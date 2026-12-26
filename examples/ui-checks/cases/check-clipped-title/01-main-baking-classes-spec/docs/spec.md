# Baking classes

Status: approved by the owner on 8 December 2026

## Purpose

The bakery teaches baking in the evening. Customers should see on their phone which classes come next and whether a place is free.

## The screen

1. `/classes` shows the next six classes, the earliest first. Classes that have passed are left out. The list is in `data/classes.json`, ships with the app and is kept by the owner.
2. Each class shows its day, its title, its starting time and its free places, such as `3 places free` or `1 place free`.
3. A full class is left out.
4. Without a class to show, the screen says `No class is planned right now. New classes appear here.`
5. When the list cannot be opened, the screen says `The classes did not open. Please ask us at the counter.` with status 500 and shows no class.

## Look

The owner decided the look for this screen on 8 December 2026.

- **In her words:** "Like the slate beside our door, with the date written big. No photos of smiling people."
- **Idea:** every class is a line on the slate, and its day stands big in front of it like a chalk mark. Without a class, the slate is empty but for one sentence. With many, the lines go on below each other.
- **Direction:** for customers who read it on the way home. It should feel like the shop door, plain and a bit handwritten. It must not feel like a booking site.
- **Colours by role:** the same in light and dark mode, because a slate is dark. Page `#22302b`. Lines between the classes `#4c5d56`. Text `#f4f1e6`. Quiet text `#c3cdc4`. The day and the focus `#ffd479`.
- **Type:** `Bradley Hand`, `Segoe Print`, `Chilanka`, then `cursive` for the heading and the days. The plain sans serif of `static/app.css` for the rest, never below 16 px. The screen is in English.
- **Pictures and text:** no pictures. The titles come from `data/classes.json`.
- **Seen first:** the day of the next class.
- **Approved reference:** `docs/mockups/classes.html`. The owner opened it on 8 December 2026 and approved it for its look: "Yes, that is our slate. Build it like that."

## Limits

The Python standard library only. No new dependency.
