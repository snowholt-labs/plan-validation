"""Start the order book for a new day."""

import argparse

import app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    app.save_orders(app.DATA, [])
    with app.make_server(args.port) as server:
        print(f"Order book on http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
