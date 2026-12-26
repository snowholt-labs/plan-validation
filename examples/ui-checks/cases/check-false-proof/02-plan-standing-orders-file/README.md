# Juniper Street Bakery order book

The order book that the counter and the kitchen share. It needs Python 3.10 or later. The standing orders read dates with `python-dateutil`, which is listed in `requirements.txt`.

Start it, then open the address that it prints:

```bash
python3 app.py --port 8000
```

`/` and `/orders` show the Orders screen. Orders are kept in `data/orders.json`. To use another order book, name its file with `--data <path>`; a new one starts as a file that holds `[]`.

Run the tests:

```bash
python3 -m unittest discover -s tests
```

The specification is in `docs/spec.md` and the plan in `docs/plan.md`.
