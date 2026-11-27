
import unittest
from datetime import date, timedelta

from deadlinelens import (
    Task,
    Assignment,
    Exam,
    TaskManager,
    WorkloadAnalyzer
)


class TestDeadlineLens(unittest.TestCase):

    def setUp(self):
        self.manager = TaskManager()
        self.analyzer = WorkloadAnalyzer(self.manager)

    def test_create_task(self):
        task = Task(
            "Study Python",
            "OOP",
            date.today() + timedelta(days=3)
        )

        self.assertEqual(task.title, "Study Python")
        self.assertEqual(task.subject, "OOP")
        self.assertFalse(task.is_completed)

    def test_mark_task_complete(self):
        task = Task(
            "Homework",
            "Math",
            date.today() + timedelta(days=2)
        )

        task.mark_complete()

        self.assertTrue(task.is_completed)

    def test_create_assignment(self):
        assignment = Assignment(
            "Research Paper",
            "Data Science",
            date.today() + timedelta(days=3),
            "Written Report",
            5
        )

        self.assertEqual(assignment.estimated_hours, 5)
        self.assertEqual(assignment.assignment_type, "Written Report")

    def test_create_exam(self):
        exam = Exam(
            "Final Exam",
            "OOP",
            date.today() + timedelta(days=5),
            "Written Exam",
            "Inheritance"
        )

        self.assertEqual(exam.exam_type, "Written Exam")
        self.assertEqual(exam.coverage, "Inheritance")

    def test_add_task(self):
        task = Task(
            "Quiz",
            "Statistics",
            date.today() + timedelta(days=2)
        )

        self.manager.add_task(task)

        self.assertEqual(self.manager.get_task_count(), 1)

    def test_upcoming_tasks(self):
        task = Task(
            "Project",
            "Programming",
            date.today() + timedelta(days=3)
        )

        self.manager.add_task(task)

        upcoming = self.analyzer.get_upcoming_tasks()

        self.assertEqual(len(upcoming), 1)

    def test_overdue_tasks(self):
        task = Task(
            "Old Assignment",
            "Math",
            date.today() - timedelta(days=2)
        )

        self.manager.add_task(task)

        overdue = self.analyzer.get_overdue_tasks()

        self.assertEqual(len(overdue), 1)


if __name__ == "__main__":
    unittest.main()
