
import csv
import math
from datetime import date, datetime, timedelta
from pathlib import Path

from .assessment import Assessment
from .task_manager import TaskManager


class WorkloadAnalyzer:
    """Analyzes academic tasks, deadlines, and estimated workload."""

    def __init__(self, task_manager, as_of=None):
        if not isinstance(task_manager, TaskManager):
            raise TypeError("Expected a TaskManager.")

        if as_of is None:
            as_of = date.today()

        if isinstance(as_of, datetime):
            as_of = as_of.date()

        if not isinstance(as_of, date):
            raise TypeError("The reference date must be a date object.")

        self.__task_manager = task_manager
        self.__as_of = as_of

    @property
    def as_of(self):
        """Return the reference date used for workload calculations."""
        return self.__as_of

    def get_upcoming_tasks(self, days=7):
        if isinstance(days, bool) or not isinstance(days, int):
            raise TypeError("Days must be a whole number.")

        if days < 0:
            raise ValueError("Days cannot be negative.")

        end_date = self.as_of + timedelta(days=days)

        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and self.as_of <= task.due_date <= end_date
        ]

    def get_overdue_tasks(self):
        """Return incomplete tasks whose deadlines have passed."""
        return [
            task for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and task.due_date < self.as_of
        ]

    def calculate_weekly_workload(self):
        """Calculate pending workload hours due within seven days."""
        end_date = self.as_of + timedelta(days=7)

        return sum(
            task.estimated_hours
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
            and self.as_of <= task.due_date <= end_date
        )

    def calculate_total_workload(self):
        return sum(
            task.estimated_hours
            for task in self.__task_manager.view_tasks()
        )

    def calculate_remaining_workload(self):
        return sum(
            task.estimated_hours
            for task in self.__task_manager.view_tasks()
            if not task.is_completed
        )

    def calculate_overdue_workload(self):
        return sum(
            task.estimated_hours
            for task in self.get_overdue_tasks()
        )

    def calculate_completion_rate(self):
        """Return the percentage of tasks marked complete."""
        total = self.__task_manager.get_task_count()

        if total == 0:
            return 0.0

        return (
            self.__task_manager.get_completed_count() / total
        ) * 100

    def calculate_average_workload(self):
        """Return mean estimated hours per task."""
        total = self.__task_manager.get_task_count()

        if total == 0:
            return 0.0

        return self.calculate_total_workload() / total

    def get_workload_by_subject(self, pending_only=False):
        """Group estimated workload hours by subject."""
        if not isinstance(pending_only, bool):
            raise TypeError("pending_only must be a boolean.")

        tasks = (
            self.__task_manager.view_pending_tasks()
            if pending_only
            else self.__task_manager.view_tasks()
        )

        workload = {}

        for task in tasks:
            workload[task.subject] = (
                workload.get(task.subject, 0)
                + task.estimated_hours
            )

        return dict(
            sorted(
                workload.items(),
                key=lambda item: (-item[1], item[0])
            )
        )

    def get_workload_by_date(self, pending_only=False):
        """Group estimated workload hours by deadline."""
        if not isinstance(pending_only, bool):
            raise TypeError("pending_only must be a boolean.")

        tasks = (
            self.__task_manager.view_pending_tasks()
            if pending_only
            else self.__task_manager.view_tasks()
        )

        workload = {}

        for task in tasks:
            workload[task.due_date] = (
                workload.get(task.due_date, 0)
                + task.estimated_hours
            )

        return dict(sorted(workload.items()))

    def get_busiest_day(self):
        """Return the upcoming date with the most pending workload."""
        workload = self.get_workload_by_date(pending_only=True)

        upcoming = {
            day: hours
            for day, hours in workload.items()
            if day >= self.as_of
        }

        if not upcoming:
            return None

        busiest_date = max(
            upcoming,
            key=lambda day: (upcoming[day], -day.toordinal())
        )

        return busiest_date, upcoming[busiest_date]

    def detect_workload_overload(
        self,
        capacity=20,
        include_overdue=True
    ):
        """Compare weekly workload, optionally including overdue work."""
        if (
            isinstance(capacity, bool)
            or not isinstance(capacity, (int, float))
            or not math.isfinite(capacity)
            or capacity <= 0
        ):
            raise ValueError(
                "Capacity must be a finite positive number."
            )

        if not isinstance(include_overdue, bool):
            raise TypeError("include_overdue must be a boolean.")

        workload = self.calculate_weekly_workload()

        if include_overdue:
            workload += self.calculate_overdue_workload()

        excess = max(0, workload - capacity)

        return {
            "overloaded": excess > 0,
            "capacity": capacity,
            "remaining_hours": workload,
            "excess_hours": excess,
            "workload_hours": workload,
            "capacity_hours": capacity
        }

    def recommend_tasks(self):
        """Prioritize overdue tasks, then rank by effort and deadline proximity."""
        pending_tasks = self.__task_manager.view_pending_tasks()
        
        return sorted(
            pending_tasks,
            key=lambda task: (
                task.due_date >= self.as_of,
                -task.estimated_hours / max(
                1, (task.due_date - self.as_of).days + 1
                ),
                task.due_date,
                task.title
            )
        )
        
    def calculate_task_priority(self, task):
        if task.is_completed:
            return "Completed"

        days_left = (task.due_date - self.as_of).days

        if days_left < 0:
            return "Overdue"

        if days_left <= 2:
            return "High"

        if days_left <= 7:
            return "Medium"

        return "Low"

    def get_tasks_by_priority(self):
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
        counts = {
            "total_assignments": 0,
            "total_exams": 0,
            "completed_assignments": 0,
            "completed_exams": 0,
            "pending_assignments": 0,
            "pending_exams": 0
        }

        for task in self.__task_manager.view_tasks():
            if not isinstance(task, Assessment):
                continue

            if task.assessment_kind == "assignment":
                counts["total_assignments"] += 1

                if task.is_completed:
                    counts["completed_assignments"] += 1
                else:
                    counts["pending_assignments"] += 1

            elif task.assessment_kind == "exam":
                counts["total_exams"] += 1

                if task.is_completed:
                    counts["completed_exams"] += 1
                else:
                    counts["pending_exams"] += 1

        return counts

    def generate_summary(self):
        """Generate a summary of tasks and workload."""
        tasks = self.__task_manager.view_tasks()
        priorities = self.get_tasks_by_priority()

        completed = len(priorities["Completed"])

        assessment_counts = self.get_assessment_counts()

        general_tasks = sum(
            1 for task in tasks
            if not isinstance(task, Assessment)
        )

        return {
            "reference_date": self.as_of.isoformat(),
            "total_tasks": len(tasks),
            "general_tasks": general_tasks,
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
            "overdue_workload_hours": self.calculate_overdue_workload(),
            "completion_rate_percent": self.calculate_completion_rate(),
            "average_workload_hours": self.calculate_average_workload(),
            **assessment_counts
        }

    def export_summary(self, file_path):
        """Export the workload summary to a CSV file."""
        file_path = Path(file_path)
        summary = self.generate_summary()

        with file_path.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.writer(file)
            writer.writerow(["metric", "value"])

            for metric, value in summary.items():
                writer.writerow([metric, value])

        return True
