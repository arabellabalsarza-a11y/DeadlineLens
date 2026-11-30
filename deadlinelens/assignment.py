

from .task import Task


class Assignment(Task):
    """Represents an assignment that inherits from Task."""

    def __init__(self, title, subject, due_date, assignment_type, estimated_hours):
        """Initializes an assignment with its type and estimated hours."""
        super().__init__(title, subject, due_date)

        if not isinstance(assignment_type, str) or not assignment_type.strip():
            raise ValueError("Assignment type must not be empty.")

        if isinstance(estimated_hours, bool) or not isinstance(estimated_hours, (int, float)):
            raise TypeError("Estimated hours must be a number.")

        if estimated_hours <= 0:
            raise ValueError("Estimated hours must be greater than zero.")

        self.__assignment_type = assignment_type.strip()
        self.__estimated_hours = estimated_hours

    @property
    def assignment_type(self):
        """Returns the type of assignment."""
        return self.__assignment_type

    @property
    def estimated_hours(self):
        """Returns the estimated hours needed to complete the assignment."""
        return self.__estimated_hours

    def get_details(self):
        """Returns task details with assignment-specific information."""
        return (
            f"{super().get_details()}\n"
            f"Assignment Type: {self.__assignment_type}\n"
            f"Estimated Hours: {self.__estimated_hours}"
        )
