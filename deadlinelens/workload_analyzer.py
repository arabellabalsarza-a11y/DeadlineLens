
from datetime import date, timedelta


class WorkloadAnalyzer:
    """Analyzes academic tasks, deadlines, and estimated workload."""

    def __init__(self, task_manager):
        self.__task_manager = task_manager

    def get_upcoming_tasks(self, days=7):
        """Return incomplete tasks due within the specified days."""
        if isinstance(days, bool) or not isinstance(days, int):
            raise TypeError("Days must be a whole number.")

        if days < 0:
            raise ValueError("Days cannot be negative.")

        today = date.today()
        end_date = today + timedelta(days=days)

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and today <= task.due_date <= end_date
        ]

    def get_overdue_tasks(self):
        """Return incomplete tasks whose deadlines have passed."""
        today = date.today()

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed and task.due_date < today
        ]

    def calculate_weekly_workload(self):
        """Calculate pending workload hours due within seven days."""
        today = date.today()
        end_date = today + timedelta(days=7)

        return sum(
            getattr(task, "estimated_hours", 0)
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and today <= task.due_date <= end_date
        )

    def calculate_total_workload(self):
        """Calculate workload hours for all tasks, including completed ones."""
        return sum(
            getattr(task, "estimated_hours", 0)
            for task in self.__task_manager.view_tasks()
        )

    def calculate_remaining_workload(self):
        """Calculate workload hours for incomplete tasks."""
        return sum(
            getattr(task, "estimated_hours", 0)
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
        )

    def calculate_task_priority(self, task):
        """Determine the priority of an academic task."""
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

    def get_tasks_by_priority(self):
        """Group academic tasks according to their priority."""
        priorities = {
            "High": [],
            "Medium": [],
            "Low": [],
            "Overdue": [],
            "Completed": []
        }

        for task in self.__task_manager.view_tasks():
            priority = self.calculate_task_priority(task)
            priorities[priority].append(task)

        return priorities

    def get_assessment_counts(self):
        """Count assignments and exams by their completion status."""
        counts = {
            "total_assignments": 0,
            "total_exams": 0,
            "completed_assignments": 0,
            "completed_exams": 0,
            "pending_assignments": 0,
            "pending_exams": 0
        }

        for task in self.__task_manager.view_tasks():
            kind = getattr(task, "assessment_kind", None)

            if kind == "assignment":
                counts["total_assignments"] += 1

                if task.is_completed:
                    counts["completed_assignments"] += 1
                else:
                    counts["pending_assignments"] += 1

            elif kind == "exam":
                counts["total_exams"] += 1

                if task.is_completed:
                    counts["completed_exams"] += 1
                else:
                    counts["pending_exams"] += 1

        return counts

    def generate_summary(self):
        """Generate an overview of the student's academic workload."""
        tasks = self.__task_manager.view_tasks()
        priorities = self.get_tasks_by_priority()
        assessment_counts = self.get_assessment_counts()

        completed = len(priorities["Completed"])

        return {
            "total_tasks": len(tasks),
            "completed_tasks": completed,
            "pending_tasks": len(tasks) - completed,
            "overdue_tasks": len(priorities["Overdue"]),
            "upcoming_tasks": len(self.get_upcoming_tasks()),
            "high_priority_tasks": len(priorities["High"]),
            "medium_priority_tasks": len(priorities["Medium"]),
            "low_priority_tasks": len(priorities["Low"]),
            "weekly_workload_hours": self.calculate_weekly_workload(),
            "total_estimated_workload_hours": self.calculate_total_workload(),
            "remaining_workload_hours": self.calculate_remaining_workload(),
            **assessment_counts
        }
