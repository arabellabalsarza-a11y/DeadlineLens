import math
from .task import Task


class Assessment(Task):
    """Represents an academic assignment or examination."""

    def __init__(
        self,
        title,
        subject,
        due_date,
        assessment_kind,
        assignment_type=None,
        estimated_hours=None,
        submission_format=None,
        work_mode=None,
        exam_type=None,
        coverage=None,
        duration_minutes=None,
        review_hours=None
    ):
        if assessment_kind not in ("assignment", "exam"):
            raise ValueError(
                "Assessment kind must be 'assignment' or 'exam'."
            )

        # Prevent assignment and exam fields from being mixed.
        if assessment_kind == "assignment":
            if any(value is not None for value in (
                exam_type,
                coverage,
                duration_minutes,
                review_hours
            )):
                raise ValueError(
                    "Exam fields cannot be used for an assignment."
                )

        else:
            if any(value is not None for value in (
                assignment_type,
                estimated_hours,
                submission_format,
                work_mode
            )):
                raise ValueError(
                    "Assignment fields cannot be used for an exam."
                )

        super().__init__(title, subject, due_date)

        self.__assessment_kind = assessment_kind

        self.__assignment_type = None
        self.__estimated_hours = None
        self.__submission_format = None
        self.__work_mode = None

        self.__exam_type = None
        self.__coverage = None
        self.__duration_minutes = None
        self.__review_hours = None

        if assessment_kind == "assignment":
            if (
                not isinstance(assignment_type, str)
                or not assignment_type.strip()
            ):
                raise ValueError("Assignment type is required.")

            if (
                isinstance(estimated_hours, bool)
                or not isinstance(estimated_hours, (int, float))
                or (
                    isinstance(estimated_hours, float)
                    and not math.isfinite(estimated_hours)
                )
                or estimated_hours <= 0
            ):
                raise ValueError(
                    "Estimated hours must be a finite positive number."
                )

            if (
                submission_format is not None
                and not isinstance(submission_format, str)
            ):
                raise TypeError(
                    "Submission format must be a string."
                )

            if (
                work_mode is not None
                and not isinstance(work_mode, str)
            ):
                raise TypeError("Work mode must be a string.")

            self.__assignment_type = assignment_type.strip()
            self.__estimated_hours = float(estimated_hours)

            self.__submission_format = (
                submission_format.strip()
                if submission_format is not None
                else None
            )

            self.__work_mode = (
                work_mode.strip()
                if work_mode is not None
                else None
            )

        else:
            if (
                not isinstance(exam_type, str)
                or not exam_type.strip()
            ):
                raise ValueError("Exam type is required.")

            if (
                not isinstance(coverage, str)
                or not coverage.strip()
            ):
                raise ValueError("Exam coverage is required.")

            if duration_minutes is not None:
                if (
                    isinstance(duration_minutes, bool)
                    or not isinstance(duration_minutes, int)
                    or duration_minutes <= 0
                ):
                    raise ValueError(
                        "Duration must be a positive integer."
                    )

            if review_hours is not None:
                if (
                    isinstance(review_hours, bool)
                    or not isinstance(review_hours, (int, float))
                    or (
                        isinstance(review_hours, float)
                        and not math.isfinite(review_hours)
                    )
                    or review_hours < 0
                ):
                    raise ValueError(
                        "Review hours must be finite and non-negative."
                    )

            self.__exam_type = exam_type.strip()
            self.__coverage = coverage.strip()
            self.__duration_minutes = duration_minutes

            self.__review_hours = (
                float(review_hours)
                if review_hours is not None
                else None
            )

    @classmethod
    def assignment(
        cls,
        title,
        subject,
        due_date,
        assignment_type,
        estimated_hours,
        submission_format=None,
        work_mode=None
    ):
        return cls(
            title,
            subject,
            due_date,
            "assignment",
            assignment_type=assignment_type,
            estimated_hours=estimated_hours,
            submission_format=submission_format,
            work_mode=work_mode
        )

    @classmethod
    def exam(
        cls,
        title,
        subject,
        due_date,
        exam_type,
        coverage,
        duration_minutes=None,
        review_hours=None
    ):
        return cls(
            title,
            subject,
            due_date,
            "exam",
            exam_type=exam_type,
            coverage=coverage,
            duration_minutes=duration_minutes,
            review_hours=review_hours
        )

    @property
    def assessment_kind(self):
        return self.__assessment_kind

    @property
    def assignment_type(self):
        return self.__assignment_type

    @property
    def estimated_hours(self):
        if self.__assessment_kind == "assignment":
            return self.__estimated_hours

        return (
            self.__review_hours
            if self.__review_hours is not None
            else 0.0
        )

    @property
    def submission_format(self):
        return self.__submission_format

    @property
    def work_mode(self):
        return self.__work_mode

    @property
    def exam_type(self):
        return self.__exam_type

    @property
    def coverage(self):
        return self.__coverage

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    @property
    def review_hours(self):
        return self.__review_hours

    def get_details(self):
        details = (
            f"Task: {self.title}\n"
            f"Subject: {self.subject}\n"
            f"Due Date: {self.due_date}\n"
            f"Estimated Hours: {self.estimated_hours}\n"
            f"Status: {'Completed' if self.is_completed else 'Pending'}"
        )

        if self.__assessment_kind == "assignment":
            details += (
                "\nAssessment Kind: Assignment"
                f"\nAssignment Type: {self.__assignment_type}"
                f"\nSubmission Format: {self.__submission_format}"
                f"\nWork Mode: {self.__work_mode}"
            )

        else:
            details += (
                "\nAssessment Kind: Exam"
                f"\nExam Type: {self.__exam_type}"
                f"\nCoverage: {self.__coverage}"
                f"\nDuration: {self.__duration_minutes}"
                f"\nReview Hours: {self.__review_hours}"
            )

        return details

    def __eq__(self, other):
        if not isinstance(other, Task):
            return NotImplemented

        return (
            super().__eq__(other)
            and self.assessment_kind == getattr(other, "assessment_kind", None)
        )

    def __hash__(self):
        return hash((super().__hash__(), self.assessment_kind))




