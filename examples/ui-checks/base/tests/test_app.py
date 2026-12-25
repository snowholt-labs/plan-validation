"""Tests for the order book. They add orders only to a temporary copy of the data file."""

import json
import shutil
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import app  # noqa: E402

# Without proxies: the requests stay on this computer.
OPENER = build_opener(ProxyHandler({}))

ORDER = {"customer": "Petra Novak", "item": "Rye loaf", "quantity": 2, "pickup": "2027-03-06T09:15", "note": "Sliced"}


class QuietHandler(app.Handler):
    def log_message(self, *args):
        pass


class AppTest(unittest.TestCase):
    def setUp(self):
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder)
        self.data = folder / "orders.json"
        shutil.copyfile(ROOT / "data/orders.json", self.data)
        self.server = app.make_server(0, self.data, QuietHandler)
        thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def request(self, path, body=None, content_type="application/json"):
        """Return the status, the content type and the body of one request."""
        url = f"http://127.0.0.1:{self.server.server_port}{path}"
        headers = {"Content-Type": content_type} if body is not None else {}
        try:
            with OPENER.open(Request(url, data=body, headers=headers), timeout=5) as response:
                return response.status, response.headers["Content-Type"], response.read()
        except HTTPError as error:
            with error:
                return error.code, error.headers["Content-Type"], error.read()

    def post(self, order):
        status, _, body = self.request("/api/orders", json.dumps(order).encode())
        return status, json.loads(body)

    def test_pages_styles_and_scripts_are_served(self):
        page = (ROOT / "static/orders.html").read_bytes()
        self.assertEqual(self.request("/"), (200, "text/html; charset=utf-8", page))
        self.assertEqual(self.request("/orders"), (200, "text/html; charset=utf-8", page))
        status, content_type, _ = self.request("/app.css")
        self.assertEqual((status, content_type), (200, "text/css; charset=utf-8"))
        script = self.data.with_name("script.js")
        script.write_text("// A script\n")
        with mock.patch.object(app, "STATIC", script.parent):
            self.assertEqual(self.request("/script.js"), (200, "text/javascript; charset=utf-8", script.read_bytes()))

    def test_only_files_in_static_are_served(self):
        for path in ("/missing", "/app.py", "/../app.py", "/%2e%2e/app", "/data/orders.json", "/api/other"):
            with self.subTest(path=path):
                self.assertEqual(self.request(path)[0], 404)

    def test_orders_are_listed(self):
        status, content_type, body = self.request("/api/orders")
        self.assertEqual((status, content_type), (200, "application/json; charset=utf-8"))
        self.assertEqual(json.loads(body), {"orders": json.loads(self.data.read_text())})

    def test_new_order_is_saved_with_the_next_id(self):
        existing = json.loads(self.data.read_text())
        status, saved = self.post(ORDER)
        self.assertEqual(status, 201)
        self.assertEqual(saved, {"id": max(order["id"] for order in existing) + 1, **ORDER})
        self.assertEqual(json.loads(self.data.read_text()), [*existing, saved])

    def test_first_order_and_missing_note(self):
        self.data.write_text("[]")
        order = {key: value for key, value in ORDER.items() if key != "note"}
        self.assertEqual(self.post(order), (201, {"id": 1, **ORDER, "note": ""}))

    def test_orders_with_wrong_values_are_refused(self):
        before = self.data.read_bytes()
        wrong = [{"customer": "  "}, {"customer": "x" * 81}, {"item": None}, {"quantity": 0}, {"quantity": True},
                 {"quantity": "2"}, {"quantity": 501}, {"pickup": "2027-02-30T09:00"}, {"pickup": "tomorrow"},
                 {"pickup": "2027-3-6T9:15"}, {"note": "x" * 201}, {"note": 5},
                 {"customer": "\ud800"}, {"item": "\ud800"}, {"note": "\ud800"}]
        for change in wrong:
            with self.subTest(change=change):
                status, body = self.post({**ORDER, **change})
                self.assertEqual(status, 400)
                self.assertIn(next(iter(change)), body["error"])
        for body in (b"", b"not json", b"[]", b"\xff"):
            with self.subTest(body=body):
                self.assertEqual(self.request("/api/orders", body)[0], 400)
        self.assertEqual(self.request("/api/orders", json.dumps(ORDER).encode(), "text/plain")[0], 415)
        self.assertEqual(self.request("/api/orders", b" " * (app.MAX_BODY + 1))[0], 413)
        self.assertEqual(self.data.read_bytes(), before)

    def test_failed_save_leaves_the_order_book_and_no_draft(self):
        before = self.data.read_bytes()
        with mock.patch("os.replace", side_effect=OSError("disk full")):
            self.assertEqual(self.post(ORDER)[0], 500)
        self.assertEqual(self.data.read_bytes(), before)
        self.assertEqual(list(self.data.parent.iterdir()), [self.data])

    def test_unreadable_order_book_is_an_error_and_stays_as_it_is(self):
        for content in ("[{", "{}", "[{}]"):
            with self.subTest(content=content):
                self.data.write_text(content)
                status, _, body = self.request("/api/orders")
                self.assertEqual(status, 500)
                self.assertNotIn("orders", json.loads(body))
                self.assertEqual(self.post(ORDER)[0], 500)
                self.assertEqual(self.data.read_text(), content)


if __name__ == "__main__":
    unittest.main()
