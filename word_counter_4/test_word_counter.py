import unittest

from word_counter import count_characters, count_words


class WordCounterTests(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("one two three"), 3)

    def test_count_words_ignores_punctuation(self):
        self.assertEqual(count_words("Hello, world!"), 2)

    def test_count_characters(self):
        self.assertEqual(count_characters("a b c"), 5)
        self.assertEqual(count_characters("a b c", include_spaces=False), 3)


if __name__ == "__main__":
    unittest.main()
