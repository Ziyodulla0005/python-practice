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

    def test_complete_and_pending(self):
        self.todo.add("One")
        self.todo.add("Two")
        self.todo.complete(0)
        self.assertEqual([task["title"] for task in self.todo.pending()], ["Two"])

    def test_remove(self):
        self.todo.add("One")
        self.todo.remove(0)
        self.assertEqual(len(self.todo), 0)

    def test_summary(self):
        self.todo.add("One")
        self.todo.add("Two")
        self.todo.complete(1)
        self.assertEqual(self.todo.summary(), {"done": 1, "pending": 1})


if __name__ == "__main__":
    unittest.main()
