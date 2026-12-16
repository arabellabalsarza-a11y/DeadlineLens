import csv  
from datetime import date
from pathlib import Path

from .task import Task
from .assessment import Assessment


CSV_FIELDS = (
    "kind",
    "title",
    "subject",
    "due_date",
    "estimated_hours",
    "is_completed",
    "assignment_type",
    "submission_format",
    "work_mode",
    "exam_type",
    "coverage",
    "duration_minutes",
    "review_hours",
)


class TaskManager:
    """Manages academic tasks and assessments in DeadlineLens.""" 

    def __init__(self):
        self.__tasks = []

    def add_task(self, task):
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

    def mark_complete(self, task):
        """Mark the stored task complete."""
        if task not in self.__tasks:
            return False

        self.__tasks[self.__tasks.index(task)].mark_complete()
        return True

    def reopen_task(self, task):
        """Reopen a stored task."""
        if task not in self.__tasks:
            return False

        self.__tasks[self.__tasks.index(task)].reopen()
        return True

    def view_tasks(self):
        return self.__tasks.copy()

    def view_pending_tasks(self):
        return [
            task for task in self.__tasks
            if not task.is_completed
        ]

    def view_completed_tasks(self):
        return [
            task for task in self.__tasks
            if task.is_completed
        ]

    def search_task(self, keyword):
        if not isinstance(keyword, str):
            raise TypeError("Search keyword must be a string.")

        keyword = keyword.strip().lower()

        return [
            task for task in self.__tasks
            if keyword in task.title.lower()
            or keyword in task.subject.lower()
        ]

    def sort_tasks_by_due_date(self):
        return sorted(
            self.__tasks,
            key=lambda task: task.due_date
        )

    def get_task_count(self):
        return len(self.__tasks)

    def get_pending_count(self):
        return len(self.view_pending_tasks())

    def get_completed_count(self):
        return len(self.view_completed_tasks())

    def save_to_csv(self, file_path):
        """Save tasks and assessments to a CSV file."""
        file_path = Path(file_path)

        with file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writeheader()

            for task in self.__tasks:
                row = {
                    field: ""
                    for field in CSV_FIELDS
                }

                row["kind"] = getattr(task, "assessment_kind", "task")
                row["title"] = task.title
                row["subject"] = task.subject
                row["due_date"] = task.due_date.isoformat()
                row["estimated_hours"] = task.estimated_hours
                row["is_completed"] = str(task.is_completed).lower()

                if row["kind"] == "assignment":
                    row["assignment_type"] = task.assignment_type
                    row["submission_format"] = task.submission_format or ""
                    row["work_mode"] = task.work_mode or ""

                elif row["kind"] == "exam":
                    row["estimated_hours"] = ""
                    row["exam_type"] = task.exam_type
                    row["coverage"] = task.coverage
                    row["duration_minutes"] = (
                        task.duration_minutes
                        if task.duration_minutes is not None
                        else ""
                    )
                    row["review_hours"] = (
                        task.review_hours
                        if task.review_hours is not None
                        else ""
                    )

                writer.writerow(row)

        return True

    @classmethod
    def load_from_csv(cls, file_path):
        """Load tasks and assessments from a CSV file."""
        file_path = Path(file_path)
        manager = cls()

        with file_path.open(
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != list(CSV_FIELDS):
                raise ValueError("Invalid CSV header; use the sample_tasks.csv format.")

            for row in reader:
                try:
                    if (
                        None in row
                        or any(value is None for value in row.values())
                    ):
                        raise ValueError("Incorrect number of columns.")

                    kind = row["kind"]
                    title = row["title"]
                    subject = row["subject"]
                    due_date = date.fromisoformat(row["due_date"])

                    assignment_fields = (
                        "assignment_type",
                        "submission_format",
                        "work_mode",
                    )
                    exam_fields = (
                        "exam_type",
                        "coverage",
                        "duration_minutes",
                        "review_hours",
                    )

                    if kind == "task":
                        if any(row[key] for key in assignment_fields + exam_fields):
                            raise ValueError(
                                "General tasks cannot contain assessment fields."
                            )

                        task = Task(
                            title,
                            subject,
                            due_date,
                            float(row["estimated_hours"])
                        )

                    elif kind == "assignment":
                        if any(row[key] for key in exam_fields):
                            raise ValueError("Assignment contains exam fields.")

                        task = Assessment.assignment(
                            title,
                            subject,
                            due_date,
                            row["assignment_type"],
                            float(row["estimated_hours"]),
                            row["submission_format"] or None,
                            row["work_mode"] or None
                        )

                    elif kind == "exam":
                        if (
                            any(row[key] for key in assignment_fields)
                            or row["estimated_hours"]
                        ):
                            raise ValueError("Exam contains assignment fields.")

                        task = Assessment.exam(
                            title,
                            subject,
                            due_date,
                            row["exam_type"],
                            row["coverage"],
                            int(row["duration_minutes"])
                            if row["duration_minutes"] else None,
                            float(row["review_hours"])
                            if row["review_hours"] else None
                        )

                    else:
                        raise ValueError("Unknown task kind.")

                    if row["is_completed"] == "true":
                        task.mark_complete()
                    elif row["is_completed"] != "false":
                        raise ValueError(
                            "Completion status must be true or false."
                        )

                    manager.add_task(task)

                except (ValueError, TypeError, KeyError) as error:
                    raise ValueError(
                        f"CSV row {reader.line_num}: {error}"
                    ) from error

        return manager  
