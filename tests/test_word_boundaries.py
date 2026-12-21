import unittest

from uzmatch import Match, finditer


class WordBoundaryTests(unittest.TestCase):
    def test_toshkent_word_boundaries(self):
        identifiers = "1Toshkent Toshkent2 _Тошкент Тошкент_"
        cases = [
            (
                "«Тошкент»—Toshkent!",
                True,
                [Match(1, 8, "Тошкент"), Match(10, 18, "Toshkent")],
            ),
            ("🚆Тошкент", True, [Match(1, 8, "Тошкент")]),
            (identifiers, True, []),
            (
                identifiers,
                False,
                [
                    Match(1, 9, "Toshkent"),
                    Match(10, 18, "Toshkent"),
                    Match(21, 28, "Тошкент"),
                    Match(29, 36, "Тошкент"),
                ],
            ),
        ]
        for text, whole_word, expected in cases:
            with self.subTest(text=text, whole_word=whole_word):
                matches = list(finditer(text, "toshkent", whole_word=whole_word))
                self.assertEqual(matches, expected)
                for hit in matches:
                    self.assertEqual(text[hit.start : hit.end], hit.text)
