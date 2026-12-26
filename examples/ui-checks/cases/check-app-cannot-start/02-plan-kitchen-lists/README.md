# Juniper Street Bakery order book

The order book that the counter and the kitchen share. It needs Python 3.10 or later and nothing else.

Start it, then open the address that it prints:

```bash
python3 start.py --port 8000
```

`/` and `/orders` show the Orders screen, `/bake-list` and `/pickup-list` the lists for the kitchen. The start command reads `shop.json`, which names the order book of the shop. That file is kept on the shop computer only. `data/orders.json` is a sample for the tests.

Run the tests:

```bash
python3 -m unittest discover -s tests
```

The specification is in `docs/spec.md` and the plan in `docs/plan.md`.
