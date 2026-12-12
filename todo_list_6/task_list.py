class TaskList:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty")
        self.tasks.append({"title": title, "done": False})

    def complete(self, index):
        self.tasks[index]["done"] = True

    def remove(self, index):
        del self.tasks[index]

    def pending(self):
        return [task for task in self.tasks if not task["done"]]

    def pending(self):
        return [task for task in self.tasks if not task["done"]]

    def __len__(self):
        return len(self.tasks)

    def summary(self):
        pending = len(self.pending())
        return {"done": len(self.tasks) - pending, "pending": pending}


if __name__ == "__main__":
    todo = TaskList()
    todo.add("Buy milk")
    todo.add("Write report")
    todo.add("Call the dentist")
    todo.complete(0)
    for task in todo.pending():
        print("-", task["title"])
    print(todo.summary())
