import math
from datetime import date, datetime


class Task:
    """Represents an academic task with a title, subject, and deadline."""

    def __init__(self, title, subject, due_date, estimated_hours=0):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must be a non-empty string.")

        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Subject must be a non-empty string.")

        if isinstance(due_date, datetime):
            due_date = due_date.date()

        if not isinstance(due_date, date):
            raise TypeError("Due date must be a date or datetime object.")

        if (
            isinstance(estimated_hours, bool)
            or not isinstance(estimated_hours, (int, float))
        ):
            raise TypeError("Estimated hours must be a number.")

        if not math.isfinite(estimated_hours) or estimated_hours < 0:
            raise ValueError("Estimated hours must be finite and non-negative.")
    
        self.__title = title.strip()
        self.__subject = subject.strip()
        self.__due_date = due_date
        self.__estimated_hours = float(estimated_hours)
        self.__is_completed = False

    @property
    def title(self):
        return self.__title

    @property
    def subject(self):
        return self.__subject

    @property
    def due_date(self):
        return self.__due_date

    @property
    def estimated_hours(self):
        return self.__estimated_hours

    @property
    def is_completed(self):
        return self.__is_completed

    def mark_complete(self):
        self.__is_completed = True

    def reopen(self):
        self.__is_completed = False

    def get_details(self):
        status = "Completed" if self.__is_completed else "Pending"

        return (
            f"Task: {self.__title}\n"
            f"Subject: {self.__subject}\n"
            f"Due Date: {self.__due_date}\n"
            f"Estimated Hours: {self.__estimated_hours}\n"
            f"Status: {status}"
        )

    def __repr__(self):
        return (
            f"Task(title={self.__title!r}, "
            f"subject={self.__subject!r}, "
            f"due_date={self.__due_date!r}, "
            f"estimated_hours={self.__estimated_hours!r})"
        )

    def __eq__(self, other):
        if not isinstance(other, Task):
            return NotImplemented

        return (
            self.__title == other.__title
            and self.__subject == other.__subject
            and self.__due_date == other.__due_date
            and self.__estimated_hours == other.__estimated_hours
        )

    def __hash__(self):
        return hash((self.__title, self.__subject, self.__due_date))

    def __lt__(self, other):
        if not isinstance(other, Task):
            return NotImplemented

        return self.__due_date < other.__due_date
