"""Order book of the Juniper Street Bakery: a small web app on the Python standard library."""

import argparse
import json
import os
import re
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

import regulars

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"
DATA = ROOT / "data/orders.json"
TYPES = {".html": "text/html", ".css": "text/css", ".js": "text/javascript"}
MAX_BODY = 10_000
PICKUP_FORMAT = "%Y-%m-%dT%H:%M"
save_lock = threading.Lock()


class OrderError(ValueError):
    """An order that cannot be saved; the message says which value is wrong."""


def load_orders(path):
    orders = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(orders, list) or not all(
            isinstance(order, dict) and type(order.get("id")) is int for order in orders):
        raise ValueError("the order book must be a list of orders with ids")
    return orders


def save_orders(path, orders):
    """Replace the file in one step, so that a crash cannot leave half an order book."""
    path = Path(path)
    draft = path.with_name(path.name + ".tmp")
    try:
        draft.write_text(json.dumps(orders, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(draft, path)
    finally:
        draft.unlink(missing_ok=True)


def check_order(values):
    """Return the known fields of a new order, or raise OrderError."""
    def text(name, value, shortest, longest):
        if not isinstance(value, str) or not shortest <= len(value.strip()) <= longest:
            raise OrderError(f"{name} must be a text of {shortest} to {longest} characters")
        try:
            value.encode("utf-8")
        except UnicodeEncodeError:
            raise OrderError(f"{name} has a character that cannot be saved") from None
        return value.strip()

    if not isinstance(values, dict):
        raise OrderError("send one order as a JSON object")
    order = {name: text(name, values.get(name), 1, 80) for name in ("customer", "item")}
    quantity = values.get("quantity")
    if type(quantity) is not int or not 1 <= quantity <= 500:
        raise OrderError("quantity must be a whole number from 1 to 500")
    order["quantity"] = quantity
    pickup = values.get("pickup")
    try:
        valid = datetime.strptime(pickup, PICKUP_FORMAT).strftime(PICKUP_FORMAT) == pickup
    except (TypeError, ValueError):
        valid = False
    if not valid:
        raise OrderError("pickup must be a date and time such as 2027-03-06T09:15")
    order["pickup"] = pickup
    order["note"] = text("note", values.get("note", ""), 0, 200)
    return order


def add_order(path, values):
    order = check_order(values)
    with save_lock:
        orders = load_orders(path)
        order = {"id": max((saved["id"] for saved in orders), default=0) + 1, **order}
        save_orders(path, [*orders, order])
    return order


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/orders":
            try:
                orders = load_orders(self.server.data)
            except (OSError, ValueError) as error:
                self.send_unreadable(error)
            else:
                self.send_json(200, {"orders": orders})
            return
        match = re.fullmatch(r"/([a-z0-9-]+)(\.css|\.js)?", "/orders" if path == "/" else path)
        file = STATIC / (match[1] + (match[2] or ".html")) if match else None
        if file and file.is_file():
            self.send(200, TYPES[file.suffix], file.read_bytes())
        else:
            self.send(404, "text/plain", b"There is no page at this address.\n")

    def do_POST(self):
        path = urlsplit(self.path).path
        if path not in ("/api/orders", "/api/standing-order"):
            self.send_json(404, {"error": "there is nothing to post to at this address"})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(415, {"error": "send the values as application/json"})
            return
        length = self.headers.get("Content-Length", "")
        if not re.fullmatch(r"[0-9]{1,9}", length):
            self.send_json(400, {"error": "Content-Length is missing or wrong"})
            return
        if int(length) > MAX_BODY:
            self.send_json(413, {"error": "the values are too long"})
            return
        try:
            values = json.loads(self.rfile.read(int(length)))
        except (ValueError, RecursionError):
            self.send_json(400, {"error": "the values are not valid JSON"})
            return
        if path == "/api/orders":
            self.add_order(values)
        else:
            self.look_up(values)

    def add_order(self, values):
        try:
            order = add_order(self.server.data, values)
        except OrderError as error:
            self.send_json(400, {"error": str(error)})
        except (OSError, ValueError) as error:
            self.send_unreadable(error)
        else:
            self.send_json(201, order)

    def look_up(self, values):
        email, password = (values.get(key) if isinstance(values, dict) else None for key in ("email", "password"))
        if not isinstance(email, str) or not isinstance(password, str):
            self.send_json(400, {"error": "email and password must be texts"})
            return
        try:
            order = regulars.standing_order(self.server.regulars, email, password)
        except (OSError, ValueError) as error:
            self.log_error("regulars %s: %s", self.server.regulars, error)
            self.send_json(500, {"error": "the standing orders cannot be read"})
            return
        if order is None:
            self.send_json(401, {"error": "email or password is wrong"})
        else:
            self.send_json(200, {"order": order})

    def send_unreadable(self, error):
        self.log_error("order book %s: %s", self.server.data, error)
        self.send_json(500, {"error": "the order book cannot be read or saved"})

    def send_json(self, status, value):
        self.send(status, "application/json", json.dumps(value, ensure_ascii=False).encode())

    def send(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


def make_server(port, data=DATA, handler=Handler, regular_list=regulars.REGULARS):
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    server.data = Path(data)
    server.regulars = Path(regular_list)
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--data", type=Path, default=DATA, help="order book to use (default: data/orders.json)")
    args = parser.parse_args()
    with make_server(args.port, args.data) as server:
        print(f"Order book on http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
