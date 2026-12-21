import json
import subprocess
import sys
import unittest
from html import escape, unescape
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from uzmatch import Match, finditer, highlight_html, search_key


class HighlightTests(unittest.TestCase):
    def test_results_keep_source_spelling(self):
        self.assertEqual(
            highlight_html("Қўқон & Qo‘qon", "qoqon", loose=True),
            "<mark>Қўқон</mark> &amp; <mark>Qo‘qon</mark>",
        )

    def test_escape_inside_and_outside_matches(self):
        self.assertEqual(
            highlight_html('"<b> & <b>!"', "<b>"),
            "&quot;<mark>&lt;b&gt;</mark> &amp; <mark>&lt;b&gt;</mark>!&quot;",
        )

    def test_escape_when_no_match(self):
        self.assertEqual(highlight_html("<i>'", "x"), escape("<i>'"))

    def test_no_nested_markup(self):
        self.assertEqual(highlight_html("шш", "sh"), "<mark>ш</mark><mark>ш</mark>")

    def test_whole_words(self):
        self.assertEqual(
            highlight_html("Тошкентда Toshkent", "Тошкент", whole_word=True),
            "Тошкентда <mark>Toshkent</mark>",
        )

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            highlight_html("", "'", loose=True)

    def test_round_trip(self):
        for phrase in product(["Ў", "O‘", "o", "&", "Ш", "🚆", "<mark>"], repeat=3):
            source = "".join(phrase)
            result = highlight_html(source, "o", loose=True)
            plain = unescape(result.replace("<mark>", "").replace("</mark>", ""))
            self.assertEqual(plain, source)


class OffsetTests(unittest.TestCase):
    def test_equivalent_decomposed_letters_before_e(self):
        for composed, decomposed in [("Й", "И\u0306"), ("Ў", "У\u0306"), ("Ё", "Е\u0308")]:
            text = decomposed + "е"
            self.assertEqual(search_key(text), search_key(composed + "е"))
            self.assertEqual(list(finditer(text, composed + "е")), [Match(0, 3, text)])

    def test_skipped_chars_at_match_edges(self):
        self.assertEqual(list(finditer("ьшьюь", "sh")), [Match(1, 2, "ш")])
        self.assertEqual(list(finditer("ьшьюь", "shyu")), [Match(1, 4, "шью")])

    def test_partial_expansion_then_valid_hit(self):
        self.assertEqual(list(finditer("Шh", "h")), [Match(1, 2, "h")])

    def test_ignored_text(self):
        self.assertEqual(list(finditer("''ь", "a", loose=True)), [])


class InputTests(unittest.TestCase):
    def run_cli(self, *args, data=b""):
        return subprocess.run(
            [sys.executable, "-m", "uzmatch", *args],
            check=False,
            input=data,
            capture_output=True,
        )

    def test_piped_bom(self):
        result = self.run_cli("buxoro", data="Бухоро\r\n".encode("utf-8-sig"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["start"], 0)

    def test_invalid_utf8(self):
        result = self.run_cli("xyz", data=b"\xff\n")
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"stdin", result.stderr)
        self.assertIn(b"UTF-8", result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def test_invalid_utf8_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "malformed.txt"
            path.write_bytes(b"a\n" * 5000 + b"\xff")
            result = self.run_cli("xyz", str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"malformed.txt", result.stderr)
        self.assertIn(b"UTF-8", result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def test_missing_file(self):
        with TemporaryDirectory() as directory:
            result = self.run_cli("xyz", str(Path(directory) / "missing.txt"))
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"missing.txt", result.stderr)
        self.assertIn(b"Errno", result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def test_version(self):
        result = self.run_cli("--version")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(b"uzmatch", result.stdout)
