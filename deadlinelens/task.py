

from datetime import date


class Task:
    """Represents an academic task with a title, subject, and deadline."""

    def __init__(self, title, subject, due_date):

        # Validate title
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must not be empty.")

        # Validate subject
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Subject must not be empty.")

        # Validate due date
        if not isinstance(due_date, date):
            raise TypeError("Due date must be a valid date.")

        self.__title = title.strip()
        self.__subject = subject.strip()
        self.__due_date = due_date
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
    def is_completed(self):
        return self.__is_completed

    def mark_complete(self):
        self.__is_completed = True

    def get_details(self):
        return (
            f"Task: {self.__title}\n"
            f"Subject: {self.__subject}\n"
            f"Due Date: {self.__due_date}\n"
            f"Completed: {self.__is_completed}"
        )

    def __repr__(self):
        return f"{type(self).__name__}({self.__title!r}, {self.__subject!r})"

    def __eq__(self, other):
        if not isinstance(other, Task):
            return NotImplemented

        return (
            self.__title == other.__title
            and self.__subject == other.__subject
            and self.__due_date == other.__due_date
        )

    def __hash__(self):
        return hash((self.__title, self.__subject, self.__due_date))
            
    def __lt__(self, other):
        if not isinstance(other, Task):
            return NotImplemented

        return self.__due_date < other.__due_date
