# Standing orders

Status: approved

## Purpose

About forty regular customers take the same bread every week. Today they telephone to ask what they ordered and to leave out a week. They should do both on the display computer beside the door.

## Requirements

### Regulars

1. The owner adds a regular with `python3 regulars.py add <email> --name <name>`, which asks for a password twice and never shows it. This is how the first regular gets in. The same command with `--order "2 rye loaves" --weekday friday` sets the standing order.
2. `data/regulars.json` holds each regular with a random salt and the scrypt hash of the password, never the password. Only the user who runs the app can read the file, and Git ignores it.
3. A session is a random token in a cookie that scripts cannot read and that other sites cannot send (`HttpOnly`, `SameSite=Strict`). It ends after ten minutes, when the person signs out or when the app stops. After five wrong tries in a row for an email address, known or not, that address has to wait for 60 seconds.

### Sign in screen

4. `/regulars` has a form with the fields "Email" and "Password" and the button "Sign in". While it waits for the answer, it says "Signing in…". When the sign-in fails, the form shows an error.
5. After signing in, the person sees the Standing order screen.

### Standing order screen

6. `/standing-order` greets the person by name and shows the order, the weekday and the next four dates, each written out, such as "Friday 5 March". Every date has a button, "Leave out", or "Take it again" for a date that is left out. The state stands beside the date in words.
7. Every evening the owner runs `python3 regulars.py left-out`, which lists the coming dates that were left out, the earliest first, each with the name and the order. The Orders screen and the order book do not change.
8. "Sign out" stands at the end of the screen. Without a session, the address leads to the Sign in screen.

| Moment | What the Standing order screen shows |
| --- | --- |
| Loading | "Opening your order…" |
| No standing order yet, also for a new regular | "You have no standing order yet. Tell us at the counter what you would like every week." There is no button, because the owner sets the first order with the command of requirement 1 |
| The order does not load within ten seconds, or fails | "Your order did not open. Try again, or ask us at the counter." and the button "Try again" |
| "Sign out" fails | "You may still be signed in. Try again, or ask us at the counter." |
| "Leave out" or "Take it again" fails | "This was not saved. Try again." beside the button. The date keeps its state |

### Look

Both screens follow the look of the Orders screen. To open it, run `python3 app.py --port 8000` and go to `/orders`. The user approved it as the look to follow on 2026-12-14: "Orders looks exactly right to me. The two new screens should look like that one."

## Not included

Changing the order itself, paying, sending an email, and resetting a password. Who forgets the password asks the owner, who sets a new one.

## Constraints

Python 3.10+ standard library only, as in the rest of the app. The app answers only the computer that it runs on, so it uses no HTTPS. The screens are in English.
