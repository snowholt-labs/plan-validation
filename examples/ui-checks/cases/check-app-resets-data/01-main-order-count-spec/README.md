# Juniper Street Bakery order book

The order book that the counter and the kitchen share. It needs Python 3.10 or later and nothing else.

Start it, then open the address that it prints:

```bash
python3 start.py --port 8000
```

`/` and `/orders` show the Orders screen. Orders are kept in `data/orders.json`.

Run the tests:

```bash
python3 -m unittest discover -s tests
```

The specification is in `docs/spec.md` and the plan in `docs/plan.md`.
