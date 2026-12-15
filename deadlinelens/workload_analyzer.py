from datetime import date, datetime, timedelta
from .task_manager import TaskManager
import csv
import math


class WorkloadAnalyzer:
    """Analyzes academic tasks, deadlines, and estimated workload."""

    def __init__(self, task_manager, as_of=None):
        if not isinstance(task_manager, TaskManager):
            raise TypeError("Expected a TaskManager."):
        if as_of is not None and not isinstance(as_of, date):
            raise TypeError("as_of must be a date.")
        self.__task_manager = task_manager
        self.__as_of = as_of.date() if isinstance(as_of, datetime) else as_of

    @property
    def as_of(self):
        """Reference date; defaults to the current local date."""
        return self.__as_of or date.today()    

    def get_upcoming_tasks(self, days=7):
        """Return incomplete tasks due within the specified days."""
        if isinstance(days, bool) or not isinstance(days, int):
            raise TypeError("Days must be a whole number.")

        if days < 0:
            raise ValueError("Days cannot be negative.")

        today = self.as_of
        end_date = today + timedelta(days=days)

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and today <= task.due_date <= end_date
        ]

    def get_overdue_tasks(self):
        """Return incomplete tasks whose deadlines have passed."""
        today = self.as_of

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed and task.due_date < today
        ]

    def calculate_weekly_workload(self):
        """Calculate pending workload hours due within seven days."""
        today = self.as_of
        end_date = today + timedelta(days=7)

        return sum(
            task.estimated_hours
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and today <= task.due_date <= end_date
        )

    def calculate_total_workload(self):
        """Calculate workload hours for all tasks, including completed ones."""
        return sum(
            task.estimated_hours
            for task in self.__task_manager.view_tasks()
        )

    def calculate_remaining_workload(self):
        """Calculate workload hours for incomplete tasks."""
        return sum(
            task.estimated_hours
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
        )

    def calculate_task_priority(self, task):
        """Determine the priority of an academic task."""
        if task.is_completed:
            return "Completed"

        days_left = (task.due_date - self.as_of).days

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

    def calculate_completion_rate(self):
        """Percentage of tasks marked complete; zero when there are no tasks."""
        total = self.__task_manager.get_task_count()
        return 100 * self.__task_manager.get_completed_count() / total if total else 0.0

    def calculate_average_workload(self):
        """Mean estimated hours per task, including completed tasks."""
        total = self.__task_manager.get_task_count()
        return self.calculate_total_workload() / total if total else 0.0

    def get_workload_by_subject(self, pending_only=False):
        """Total estimated hours grouped by subject."""
        tasks = (self.__task_manager.view_pending_tasks() if pending_only
                 else self.__task_manager.view_tasks())
        workload = {}
        for task in tasks:
            workload[task.subject] = workload.get(task.subject, 0) + task.estimated_hours
        return dict(sorted(workload.items(), key=lambda item: (-item[1], item[0])))

    def get_workload_by_date(self):
        """Pending estimated hours grouped by deadline (including overdue)."""
        workload = {}
        for task in self.__task_manager.view_pending_tasks():
            workload[task.due_date] = workload.get(task.due_date, 0) + task.estimated_hours
        return dict(sorted(workload.items()))

    def get_busiest_day(self):
        """Upcoming deadline with the most pending hours; earliest date wins ties."""
        upcoming = {day: hours for day, hours in self.get_workload_by_date().items()
                    if day >= self.as_of}
        if not upcoming:
            return None
        day = max(upcoming, key=upcoming.get)
        return day, upcoming[day]

    def calculate_overdue_workload(self):
        return sum(task.estimated_hours for task in self.get_overdue_tasks())

    def detect_workload_overload(self, weekly_capacity=20, include_overdue=True):
        """Compare near-term pending hours (plus overdue by default) with capacity."""
        if (isinstance(weekly_capacity, bool)
                or not isinstance(weekly_capacity, (int, float))
                or not math.isfinite(weekly_capacity) or weekly_capacity <= 0):
            raise ValueError("Weekly capacity must be a finite positive number.")
        hours = self.calculate_weekly_workload()
        if include_overdue:
            hours += self.calculate_overdue_workload()
        return {"workload_hours": hours, "capacity_hours": weekly_capacity,
                "overloaded": hours > weekly_capacity,
                "excess_hours": max(0, hours - weekly_capacity)}

    def recommend_tasks(self):
        """Rank overdue first, then by estimated hours per available day."""
        today = self.as_of
        def rank(task):
            days = (task.due_date - today).days
            return (days >= 0, -task.estimated_hours / max(1, days + 1),
                    task.due_date, task.title)
        return sorted(self.__task_manager.view_pending_tasks(), key=rank)

    def export_summary(self, filename):
        """Write the current summary as metric/value CSV rows."""
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["metric", "value"])
            writer.writerows(self.generate_summary().items())

    def generate_summary(self):
        """Generate an overview of the student's academic workload."""
        tasks = self.__task_manager.view_tasks()
        priorities = self.get_tasks_by_priority()
        assessment_counts = self.get_assessment_counts()

        completed = len(priorities["Completed"])

        return {
            "reference_date": self.as_of.isoformat(),
            "total_tasks": len(tasks),
            "general_tasks": len(tasks) - assessment_counts["total_assignments"] - assessment_counts["total_exams"],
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
            "completion_rate_percent": self.calculate_completion_rate(),
            "average_workload_hours": self.calculate_average_workload(),
            "overdue_workload_hours": self.calculate_overdue_workload(),
            **assessment_counts
        }

