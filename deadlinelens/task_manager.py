

from .task import Task


class TaskManager:
    """Manages academic tasks in DeadlineLens."""

    def __init__(self):
        """Initializes an empty list of academic tasks."""
        self.__tasks = []

    def add_task(self, task):
        """Add a valid academic task."""
        if not isinstance(task, Task):
            raise TypeError("Only Task, Assignment, or Exam objects can be added.")

        if task in self.__tasks:
            raise ValueError("This task already exists.")

        self.__tasks.append(task)

    def remove_task(self, task):
        """Remove an existing task."""
        if task in self.__tasks:
            self.__tasks.remove(task)
            return True
        return False

    def update_task(self, old_task, new_task):
        """Replace an existing task with a new valid task."""
        if not isinstance(new_task, Task):
            raise TypeError("New task must be a valid Task object.")

        if old_task not in self.__tasks:
            return False

        if new_task != old_task and new_task in self.__tasks:
            raise ValueError("This task already exists.")

        index = self.__tasks.index(old_task)
        self.__tasks[index] = new_task
        return True

    def view_tasks(self):
        """Return a copy of all managed tasks."""
        return self.__tasks.copy()

    def get_task_count(self):
        """Return the total number of managed tasks."""
        return len(self.__tasks)
