import unittest
from textstats import count_words, count_lines, top_words


class TextStatsTest(unittest.TestCase):
    def test_words(self):
        self.assertEqual(count_words("a b  c"), 3)

    def test_lines(self):
        self.assertEqual(count_lines("a\nb\n"), 2)

    def test_top(self):
        self.assertEqual(top_words("a a b", 1), [("a", 2)])


if __name__ == "__main__":
    unittest.main()
