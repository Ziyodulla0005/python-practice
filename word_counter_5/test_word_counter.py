import unittest

from word_counter import (
    count_characters,
    count_words,
    longest_word,
    most_common_words,
    word_frequencies,
)


class WordCounterTests(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("one two three"), 3)

    def test_count_words_ignores_punctuation(self):
        self.assertEqual(count_words("Hello, world!"), 2)

    def test_count_characters(self):
        self.assertEqual(count_characters("a b c"), 5)
        self.assertEqual(count_characters("a b c", include_spaces=False), 3)

    def test_word_frequencies(self):
        self.assertEqual(word_frequencies("a b a")["a"], 2)

    def test_most_common_words(self):
        self.assertEqual(most_common_words("x y x z x y", 1), [("x", 3)])

    def test_longest_word(self):
        self.assertEqual(longest_word("a quick brown fox"), "quick")
        self.assertEqual(longest_word(""), "")


if __name__ == "__main__":
    unittest.main()
