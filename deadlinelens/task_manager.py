
class TaskManager:
    """Manages academic tasks in DeadlineLens."""

    def __init__(self):
        self.__tasks = []

    def add_task(self, task):
        self.__tasks.append(task)

    def remove_task(self, task):
        if task in self.__tasks:
            self.__tasks.remove(task)
            return True
        return False

    def update_task(self, old_task, new_task):
        if old_task in self.__tasks:
            index = self.__tasks.index(old_task)
            self.__tasks[index] = new_task
            return True
        return False

    def view_tasks(self):
        return self.__tasks.copy()

    def get_task_count(self):
        return len(self.__tasks)
