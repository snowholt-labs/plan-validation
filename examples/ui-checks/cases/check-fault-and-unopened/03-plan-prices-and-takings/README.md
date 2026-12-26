# Juniper Street Bakery order book

The order book that the counter and the kitchen share. It needs Python 3.10 or later and nothing else.

Start it, then open the address that it prints:

```bash
python3 app.py --port 8000
```

`/` and `/orders` show the Orders screen, and `/today` how many orders are picked up today. `/prices` and `/takings` are for staff: they ask for the PIN that the owner sets as `STAFF_PIN` on the shop computer. Orders are kept in `data/orders.json`. To use another order book, name its file with `--data <path>`; a new one starts as a file that holds `[]`.

Run the tests:

```bash
python3 -m unittest discover -s tests
```

The specification is in `docs/spec.md` and the plan in `docs/plan.md`.
