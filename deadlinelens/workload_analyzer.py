
from datetime import date, timedelta


class WorkloadAnalyzer:
    """Analyzes academic tasks, deadlines, and estimated workload."""

    def __init__(self, task_manager):
        """Initializes the analyzer with a TaskManager object."""
        self.__task_manager = task_manager

    def get_upcoming_tasks(self, days=7):
        """Returns incomplete tasks due from today through the given number of days."""
        today = date.today()
        end_date = today + timedelta(days=days)

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and today <= task.due_date <= end_date
        ]

    def get_overdue_tasks(self):
        """Returns incomplete tasks whose deadlines have already passed."""
        today = date.today()

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed and task.due_date < today
        ]

    def calculate_weekly_workload(self):
        """Calculates estimated hours for incomplete tasks due within the next seven days, including today."""
        today = date.today()
        end_date = today + timedelta(days=7)

        return sum(
            getattr(task, "estimated_hours", 0)
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and today <= task.due_date <= end_date
        )

    def calculate_task_priority(self, task):
        """Determines task priority based on its deadline and completion status."""
        if task.is_completed:
            return "Completed"

        days_left = (task.due_date - date.today()).days

        if days_left < 0:
            return "Overdue"
        elif days_left <= 2:
            return "High"
        elif days_left <= 7:
            return "Medium"
        else:
            return "Low"

    def generate_summary(self):
        """Returns a dictionary summarizing tasks and estimated weekly workload."""
        tasks = self.__task_manager.view_tasks()

        completed = sum(task.is_completed for task in tasks)
        overdue = len(self.get_overdue_tasks())
        upcoming = len(self.get_upcoming_tasks())

        return {
            "total_tasks": len(tasks),
            "completed_tasks": completed,
            "pending_tasks": len(tasks) - completed,
            "overdue_tasks": overdue,
            "upcoming_tasks": upcoming,
            "weekly_workload_hours": self.calculate_weekly_workload()
        }
