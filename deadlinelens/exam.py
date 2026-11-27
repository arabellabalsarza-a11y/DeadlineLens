
from .task import Task


class Exam(Task):
    """Represents an examination that inherits from Task."""

    def __init__(self, title, subject, due_date, exam_type, coverage):
        super().__init__(title, subject, due_date)
        self.__exam_type = exam_type
        self.__coverage = coverage

    @property
    def exam_type(self):
        return self.__exam_type

    @property
    def coverage(self):
        return self.__coverage

    def get_details(self):
        return (
            f"{super().get_details()}\n"
            f"Exam Type: {self.__exam_type}\n"
            f"Coverage: {self.__coverage}"
        )
