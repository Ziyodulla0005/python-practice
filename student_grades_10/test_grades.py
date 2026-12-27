import unittest

from grades import average, letter_grade


class GradesTests(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)

    def test_average_of_empty_list(self):
        self.assertEqual(average([]), 0)

    def test_letter_grade(self):
        self.assertEqual(letter_grade(95), "A")
        self.assertEqual(letter_grade(61), "D")
        self.assertEqual(letter_grade(10), "F")


if __name__ == "__main__":
    unittest.main()
