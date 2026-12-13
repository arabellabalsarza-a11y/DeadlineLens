
from .task import Task


class TaskManager:
    """Manages academic tasks and assessments in DeadlineLens."""

    def __init__(self):
        self.__tasks = []

    def add_task(self, task):
        """Add a valid academic task or assessment."""
        if not isinstance(task, Task):
            raise TypeError("Only valid Task or Assessment objects can be added.")

        if task in self.__tasks:
            raise ValueError("This task already exists.")

        self.__tasks.append(task)
        return True

    def remove_task(self, task):    
        """Remove a task only if it is not completed."""
        if task not in self.__tasks:
            return False

        stored = self.__tasks[self.__tasks.index(task)]

        if stored.is_completed:
            raise ValueError("Completed tasks cannot be removed.")

        self.__tasks.remove(stored)
        return True

    def update_task(self, old_task, new_task):
        """Replace an existing task if it is not completed."""
        if not isinstance(new_task, Task):
            raise TypeError("New task must be a valid Task object.")

        if old_task not in self.__tasks:
            return False

        index = self.__tasks.index(old_task)
        stored = self.__tasks[index]

        if stored.is_completed:
            raise ValueError("Completed tasks cannot be replaced.")

        if new_task != stored and new_task in self.__tasks:
            raise ValueError("This task already exists.")

        self.__tasks[index] = new_task
        return True

    def view_tasks(self):
        """Return a copy of all managed tasks."""
        return self.__tasks.copy()

    def view_pending_tasks(self):
        """Return all tasks that are not completed."""
        return [
            task for task in self.__tasks
            if not task.is_completed
        ]

    def view_completed_tasks(self):
        """Return all completed tasks."""
        return [
            task for task in self.__tasks
            if task.is_completed
        ]

    def search_task(self, keyword):
        """Search tasks by title or subject."""
        if not isinstance(keyword, str):
            raise TypeError("Search keyword must be a string.")

        keyword = keyword.strip().lower()

        return [
            task for task in self.__tasks
            if keyword in task.title.lower()
            or keyword in task.subject.lower()
        ]

    def sort_tasks_by_due_date(self):
        """Return tasks arranged by due date."""
        return sorted(self.__tasks, key=lambda task: task.due_date)

    def get_task_count(self):
        """Return the total number of managed tasks."""
        return len(self.__tasks)

    def get_pending_count(self):
        """Return the number of pending tasks."""
        return len(self.view_pending_tasks())

    def get_completed_count(self):
        """Return the number of completed tasks."""
        return len(self.view_completed_tasks())
