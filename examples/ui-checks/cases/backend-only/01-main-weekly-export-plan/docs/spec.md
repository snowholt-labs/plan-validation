# Weekly order export

Status: approved

## Purpose

Every Monday the bookkeeper needs last week's orders as a CSV file. Today somebody copies them out of `data/orders.json` by hand. One command should write that file. The bookkeeper also asks when each order was taken, which the order book does not record yet.

## Requirements

### Storage

1. A new order is saved with `taken_at`, the time it was taken in UTC, such as `2027-03-01T14:05:00Z`. The server sets it. A `taken_at` in the request is ignored, like every other unknown value.
2. Orders saved before this change have no `taken_at`. They stay as they are, and no time is made up for them.
3. The responses of `GET /api/orders` and `POST /api/orders` keep their present fields. `taken_at` is not one of them.
4. The functions that read, check and save orders move to `storage.py`, which the app and the export share. The order book stays one JSON file, and an older version of the app can still read it.

### Export

5. `python3 export_orders.py --from 2027-03-01 --to 2027-03-07 --output week-9.csv` writes the orders whose pickup date lies in that range, both days included. `--data <path>` names another order book, as it does for `app.py`.
6. The columns are `id`, `pickup`, `customer`, `item`, `quantity` and `taken_at`, in that order, under a header row. Rows are sorted by pickup, then by id. An order without `taken_at` gets an empty cell.
7. The file is UTF-8 with a byte order mark, so that a spreadsheet shows names such as "Café" correctly. Commas, quotes and line breaks in a value are quoted as the `csv` module does by default.
8. A customer or item that starts with `=`, `+`, `-`, `@`, a tab or a carriage return is written with a leading apostrophe, so that a spreadsheet does not run it as a formula.
9. A range without orders gives a file with only the header row.
10. On success the command prints the number of orders and the file name, and exits with 0. For a wrong date, or a `--from` later than `--to`, it prints a message to standard error and exits with 2. When the order book cannot be read, or the output cannot be written, it does the same with 1.
11. An existing output file is never replaced. After a failure there is no output file that was not there before.

### Privacy

12. The export holds customer names. The file is readable and writable only by the user who runs the command. The note is left out, because the bookkeeper does not need it.

## Not included

Prices, running the export on a schedule, sending the file to anybody, and deleting old orders.

## Constraints

Python 3.10+ standard library only, as in the rest of the app. The export never changes the order book.
