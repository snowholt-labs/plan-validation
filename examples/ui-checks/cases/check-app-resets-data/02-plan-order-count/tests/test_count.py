"""Test for the count on the Orders screen."""

import re
import unittest
from pathlib import Path

PAGE = (Path(__file__).resolve().parents[1] / "static/orders.html").read_text(encoding="utf-8")


class CountTest(unittest.TestCase):
    def test_the_count_stands_under_the_heading_and_starts_hidden(self):
        head = re.search('<div class="page-head">.*?<button', PAGE, re.S)[0]
        self.assertRegex(head, r'(?s)<h1.*</h1>\s*<p>.*</p>\s*<p id="count" hidden></p>')


if __name__ == "__main__":
    unittest.main()
