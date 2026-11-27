
from .task import Task


class Assignment(Task):
    """Represents an assignment that inherits from Task."""

    def __init__(self, title, subject, due_date, assignment_type, estimated_hours):
        super().__init__(title, subject, due_date)
        self.__assignment_type = assignment_type
        self.__estimated_hours = estimated_hours

    @property
    def assignment_type(self):
        return self.__assignment_type

    @property
    def estimated_hours(self):
        return self.__estimated_hours

    def get_details(self):
        return (
            f"{super().get_details()}\n"
            f"Assignment Type: {self.__assignment_type}\n"
            f"Estimated Hours: {self.__estimated_hours}"
        )
