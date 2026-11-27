

from .task import Task


class Exam(Task):
    """Represents an examination that inherits from Task."""

    def __init__(self, title, subject, due_date, exam_type, coverage):
        super().__init__(title, subject, due_date)

        if not isinstance(exam_type, str) or not exam_type.strip():
            raise ValueError("Exam type must not be empty.")

        if not isinstance(coverage, str) or not coverage.strip():
            raise ValueError("Exam coverage must not be empty.")

        self.__exam_type = exam_type.strip()
        self.__coverage = coverage.strip()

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
