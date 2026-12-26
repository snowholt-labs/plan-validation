"""Tests for the standing orders of regular customers and their two screens."""

import contextlib
import io
import json
import re
import stat
import sys
import unittest
from html import unescape
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_app import AppTest as Server  # noqa: E402

import regulars  # noqa: E402

EMAIL, ORDER, PASSWORD = "ana@example.invalid", "2 rye loaves every Friday", "made up for this test"


class RegularsTest(Server):
    def setUp(self):
        super().setUp()
        self.file = self.data.with_name("regulars.json")
        self.server.regulars = self.file

    def ask(self, email, password):
        status, _, body = self.request("/api/standing-order", json.dumps({"email": email, "password": password}).encode())
        return status, json.loads(body)

    def words(self, path):
        status, _, body = self.request(path)
        self.assertEqual(status, 200)
        return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]*>", " ", body.decode())))

    def command(self, *passwords):
        with (mock.patch("getpass.getpass", side_effect=passwords), contextlib.redirect_stderr(io.StringIO()) as errors,
              contextlib.redirect_stdout(io.StringIO()) as output):
            code = regulars.main(["add", EMAIL, ORDER, "--regulars", str(self.file)])
        self.assertNotIn(PASSWORD, errors.getvalue() + output.getvalue())
        return code

    def test_the_command_adds_the_first_regular(self):
        self.assertFalse(self.file.exists())
        self.assertEqual(self.command(PASSWORD, PASSWORD), 0)
        self.assertEqual(self.ask(EMAIL, PASSWORD), (200, {"order": ORDER}))

    def test_two_different_passwords_save_nothing(self):
        self.assertEqual(self.command(PASSWORD, "another one"), 1)
        self.assertFalse(self.file.exists())

    def test_the_file_holds_a_salted_hash_and_no_password(self):
        for email in (EMAIL, "ben@example.invalid"):
            regulars.add_regular(self.file, email, ORDER, PASSWORD)
        saved = json.loads(self.file.read_text())
        self.assertNotIn(PASSWORD, self.file.read_text())
        self.assertEqual(len({regular["hash"] for regular in saved.values()}), 2)
        self.assertEqual(stat.S_IMODE(self.file.stat().st_mode), 0o600)

    def test_wrong_password_and_unknown_address_get_the_same_answer(self):
        regulars.add_regular(self.file, EMAIL, ORDER, PASSWORD)
        wrong = self.ask(EMAIL, "not the password")
        self.assertEqual(wrong[0], 401)
        self.assertEqual(self.ask("nobody@example.invalid", PASSWORD), wrong)

    def test_no_regular_yet(self):
        self.assertEqual(self.ask(EMAIL, PASSWORD)[0], 401)

    def test_a_file_that_cannot_be_opened(self):
        for content in ("{", "[]", '{"ana@example.invalid": {}}'):
            with self.subTest(content):
                self.file.write_text(content)
                status, answer = self.ask(EMAIL, PASSWORD)
                self.assertEqual(status, 500)
                self.assertNotIn("order", answer)
        self.file.unlink()
        self.file.mkdir()
        self.assertEqual(self.ask(EMAIL, PASSWORD)[0], 500)

    def test_the_sign_in_screen(self):
        words = self.words("/sign-in")
        for text in ("Email", "Password", "Show my order", "Done", "Our hours", "Looking for your order…",
                     "Email or password is wrong.",
                     "Your order did not open. Please try again, or ask us at the counter."):
            self.assertIn(text, words)

    def test_the_hours(self):
        words = self.words("/hours")
        for day in ("Tuesday", "Wednesday", "Thursday", "Friday"):
            self.assertIn(f"{day} 07:00 to 18:00", words)
        for row in ("Saturday 07:00 to 14:00", "Sunday closed", "Monday closed", "Look up your standing order"):
            self.assertIn(row, words)


del Server  # The loader would run its tests once more under this name.

if __name__ == "__main__":
    unittest.main()
