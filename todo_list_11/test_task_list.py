import unittest

from task_list import TaskList


class TaskListTests(unittest.TestCase):
    def setUp(self):
        self.todo = TaskList()

    def test_add(self):
        self.todo.add("Read a book")
        self.assertEqual(len(self.todo), 1)

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            self.todo.add("   ")


if __name__ == "__main__":
    unittest.main()
