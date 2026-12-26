"""Start the order book on the shop computer."""

import argparse
import json
import sys
from pathlib import Path

import app

SETTINGS = Path(__file__).resolve().parent / "shop.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if not SETTINGS.is_file():
        sys.exit("shop.json is missing. It is kept on the shop computer only.")
    settings = json.loads(SETTINGS.read_text(encoding="utf-8"))
    with app.make_server(args.port, settings["order_book"]) as server:
        print(f"Order book on http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
