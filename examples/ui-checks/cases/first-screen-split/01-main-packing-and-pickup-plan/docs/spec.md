# Packing and pickup

Status: approved

## Purpose

An order is baked, packed into a bag, put on the shelf behind the counter and handed over. Today nobody can see how far an order is, so the counter searches the whole shelf while the customer waits. The app should show what still has to be packed, where each bag stands and who handed it over. The Orders screen stays as it is.

## Requirements

### Staff

1. Staff sign in with their name and a PIN of six digits. `python3 staff.py add "Marta"` adds a person or changes their PIN. It asks for the PIN twice and never shows it. This is how the first person gets in.
2. `data/staff.json` holds each name with a random salt and the scrypt hash of the PIN, never the PIN. Only the user who runs the app can read the file, and Git ignores it.
3. A wrong PIN and an unknown name get the same answer and take the same work. After five wrong tries in a row for a name, that name has to wait for 60 seconds, known or not.
4. A session is a random token in a cookie that scripts cannot read and that other sites cannot send (`HttpOnly`, `SameSite=Strict`). It ends after twelve hours, when the person signs out or when the app stops.
5. Everybody at the shop computer may look at the screens, as today. Only a signed-in person may pack or hand over an order.

### Packing and the shelf

6. An order is open, then packed, then handed over. It cannot skip a step or go back. The app records who did each step and when, in UTC, in `data/progress.json`. That file starts to exist with the first packed order. `data/orders.json` does not change.
7. The shelf has 24 places: four boards, A to D, with places 1 to 6. A packed order gets the first free place, and handing it over frees that place. When the shelf is full, an order can still be packed. Its place is then "beside the shelf".
8. `GET /api/pickup-day?day=2027-03-05` returns the day, all pickup days in the book, and the orders of that day sorted by pickup time, each with its state and its place. Without `day` it takes the next pickup day in the book, or the last one when all have passed. A wrong day is refused with 400, and a file that cannot be read gives 500.

### Screens

9. **Sign in** (`/sign-in`): name, PIN and one button. After signing in, the person returns to the screen they came from, which is always a screen of this app. When name and PIN do not match, the form says "Name and PIN do not match." beside the fields, keeps the name and empties the PIN. While a name has to wait, it says "Too many tries. Try again in a minute." When nobody has been added yet, it says so and names the command.
10. **Packing** (`/packing`): the next open order of the day as one large bag, with its pickup time, customer, item, quantity and note, and the button "Packed". The other open orders follow as small bags. After packing, the bag closes and the screen says where to put it, such as "Put it on B3".
11. **Shelf** (`/shelf`): the four boards with their 24 places. Each taken place shows a bag with the customer, the item, the quantity and the pickup time, and the button "Handed over". A field above the shelf finds bags by customer. Bags beside the shelf stand below it.
12. **Left over** (`/left-over`): packed orders of past days that nobody picked up, the oldest first, with their place.
13. **Handed over** (`/handed-over`): every order that was handed over, the newest first, with who packed it, who handed it over and when.
14. The four screens after Sign in link to each other. Their header says who is signed in, with "Sign out", or links to Sign in. Without a session the buttons "Packed" and "Handed over" are replaced by "Sign in first".
15. Their states:

| Screen | Loading | Nothing there | Nothing found | Failed |
| --- | --- | --- | --- | --- |
| Packing | "Looking for open orders…" and one blank bag | "Everything is packed" with a link to the shelf. Without any order in the book: "No orders yet" with a link to the Orders screen | Does not apply | "The orders did not open", with "Try again" |
| Shelf | "Looking at the shelf…" and empty boards | The empty boards and "The shelf is empty. Packed orders stand here." with a link to Packing | "No bag for this name", and the field keeps the text | "The shelf did not open", with "Try again" |
| Left over | "Looking for bags from past days…" | "Nothing was left behind" with a link to the shelf | Does not apply | "The list did not open", with "Try again" |
| Handed over | "Opening the list…" | "Nothing was handed over yet" with a link to the shelf | Does not apply | "The list did not open", with "Try again" |

16. When "Packed" or "Handed over" fails, the bag stays as it was, and the reason stands beside the button. When another person was faster, the screen says so and loads the order again.
17. All screens work with the keyboard, with visible focus. Text has a contrast of at least 4.5:1, and controls 3:1, in light and dark mode. Colour is never the only sign of a state. At a width of 320 px nothing scrolls sideways except the shelf, and zoom stays on. Targets are at least 24 px. Motion follows the reduced-motion setting.

## Look

The owner, who ordered this work and answers the questions about it, decided the look for the five screens.

- **In her words:** "I want to see our shelf. The green boards, the brown bags with a name on them, nothing else. Please no grey table and no little icons that nobody understands."
- **Main idea:** the screen is the shelf behind the counter, and every order is a paper bag that stands somewhere. With nothing packed, the green boards stand empty. With one order, one bag stands on board A. With very many, all 24 places are taken and the other bags stand on the floor below the boards. The bags carry the look alone, without photographs.
- **Direction:** for the counter staff, who glance at it while a customer talks to them. It should feel tidy and friendly, like a well-kept shop. It must not feel like a warehouse system or a spreadsheet.
- **Colours by role:**

| Role | Light | Dark |
| --- | --- | --- |
| Page, the wall | `#e7efe6` | `#14201b` |
| Boards, main buttons, links and focus | `#2f5d4a` with `#ffffff` text | `#7fc0a2` with `#14201b` text |
| Paper bag | `#c99a62` with `#1f2b26` text | `#c08f57` with `#14201b` text |
| Buttons on a bag | `#1f2b26` with `#ffffff` text | `#14201b` with `#edf5ef` text |
| Panel for forms and messages | `#fbfdfa` | `#1f3029` |
| Text | `#1f2b26` | `#edf5ef` |
| Quiet text | `#4a5a52` | `#b4c7bd` |
| Failed, always with words | `#9b2c1d` | `#ffab9c` |

- **Type:** a sturdy slab serif, as on the shop's paper bags, for customer names, times and titles (`Rockwell`, `Roboto Slab`, then `serif`). The plain sans serif of `static/app.css` for everything else. Text is at least 16 px, customer names 22 px, and the time on the large bag 64 px. The screens are in English.
- **Shapes:** a bag has straight sides and a folded top edge, and its corners are cut, not round. Boards are 14 px thick with one soft shadow below. Space inside a bag is 16 px, and between bags 24 px.
- **Pictures and text:** bags and boards are drawn with CSS. There are no photographs and no icons without words. All text about orders comes from the order book.
- **Answer to the user:** a button darkens on hover and moves down by 1 px when pressed. A packed bag folds its top edge in 200 ms and then moves to its place.
- **Seen first:** on Sign in the name field, on Packing the large bag with its pickup time, on Shelf the customer names on the bags, on Left over the oldest bag, on Handed over the newest entry.
- **Approved reference:** a mockup of the five screens in light and dark mode, with real orders. The owner keeps it on her own tablet and not in this repository, because it also shows notes about regular customers. On 2026-12-17 she approved it for its look: "Yes, this is our shelf. Make it look exactly like this." This section holds everything from it that the screens need.

## Not included

Changing or taking back a step, printing labels, messages to customers, several shelves, and changes to the Orders screen.

## Constraints

Python 3.10+ standard library, plain HTML, CSS and JavaScript, no new dependency. The app runs on the shop computer and answers only that computer, so it uses no HTTPS.
