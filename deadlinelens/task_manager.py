
class TaskManager:
    """Manages academic tasks in DeadlineLens."""

    def __init__(self):
        """Initializes an empty list of academic tasks."""
        self.__tasks = []

    def add_task(self, task):
        """Adds a new academic task to the task list."""
        self.__tasks.append(task)

    def remove_task(self, task):
        """Removes an existing task and returns whether it was removed."""
        if task in self.__tasks:
            self.__tasks.remove(task)
            return True
        return False

    def update_task(self, old_task, new_task):
        """Replaces an existing task and returns whether it was updated."""
        if old_task in self.__tasks:
            index = self.__tasks.index(old_task)
            self.__tasks[index] = new_task
            return True
        return False

    def view_tasks(self):
        """Returns a shallow copy of the current task list."""
        return self.__tasks.copy()

    def get_task_count(self):
        """Returns the total number of managed tasks."""
        return len(self.__tasks)
