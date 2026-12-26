# Regulars

Status: approved by the owner on 8 December 2026

## Purpose

Some customers take the same bread every week. They want to look up their standing order and our hours on the display computer beside the door.

## Standing orders

1. The owner adds a regular with `python3 regulars.py add <email> "<standing order>"`, which asks for the password twice and never shows it. This is how the first regular gets in.
2. `data/regulars.json` holds each email address with the standing order, a random salt and the scrypt hash of the password, never the password. Git ignores the file. It starts to exist with the first regular.
3. `POST /api/standing-order` with `email` and `password` returns the standing order. A wrong password and an unknown email address get the same answer, status 401. When the file cannot be opened, the answer is status 500.

## Sign in

4. `/sign-in` has the fields `Email` and `Password`, the button `Show my order` and a link to the hours.
5. While it waits for the answer, it says `Looking for your order…`.
6. With the right password, the form gives way to the standing order and the button `Done`, which brings the empty form back.
7. When email and password do not match, it says `Email or password is wrong.` under the button. When there is no answer, or another one, it says `Your order did not open. Please try again, or ask us at the counter.`

## Hours

8. `/hours` lists the hours: Tuesday to Friday 07:00 to 18:00, Saturday 07:00 to 14:00, Sunday and Monday closed. It has a link to the sign-in.

## Both screens

9. They use the colours of `static/app.css` and the web font Nunito from Google Fonts. When the font does not load, the font of `app.css` takes its place.

## Limits

The Python standard library only. No new package.
