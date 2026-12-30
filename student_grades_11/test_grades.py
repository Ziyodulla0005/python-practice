import unittest

from grades import average, best_student, build_report, letter_grade


class GradesTests(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)

    def test_average_of_empty_list(self):
        self.assertEqual(average([]), 0)

    def test_letter_grade(self):
        self.assertEqual(letter_grade(95), "A")
        self.assertEqual(letter_grade(61), "D")
        self.assertEqual(letter_grade(10), "F")

    def test_best_student(self):
        records = {"Ali": [90, 100], "Vali": [60, 70]}
        self.assertEqual(best_student(records), "Ali")

    def test_build_report(self):
        report = build_report({"Ali": [90, 100]})
        self.assertEqual(report, ["Ali: 95.0 (A)"])


if __name__ == "__main__":
    unittest.main()
