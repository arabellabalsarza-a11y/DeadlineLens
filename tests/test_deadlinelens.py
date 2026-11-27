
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

    
    def test_empty_title_validation(self):
        with self.assertRaises(ValueError):
            Task("", "Calculus", date.today())

    def test_empty_subject_validation(self):
        with self.assertRaises(ValueError):
            Task("Homework", "   ", date.today())

    def test_invalid_due_date_validation(self):
        with self.assertRaises(TypeError):
            Task("Homework", "Calculus", "November 30, 2026")

    def test_remove_extra_spaces(self):
        task = Task(
            "  Calculus Homework  ",
            "  Calculus  ",
            date.today()
        )

        self.assertEqual(task.title, "Calculus Homework")
        self.assertEqual(task.subject, "Calculus")


    def test_empty_assignment_type_validation(self):
        with self.assertRaises(ValueError):
            Assignment(
                "Research Paper",
                "Data Science",
                date.today(),
                "   ",
                5
            )

    def test_invalid_estimated_hours_validation(self):
        with self.assertRaises(ValueError):
            Assignment(
                "Research Paper",
                "Data Science",
                date.today(),
                "Written Report",
                -2
            )

    def test_empty_exam_type_validation(self):
        with self.assertRaises(ValueError):
            Exam(
                "Final Exam",
                "Calculus",
                date.today(),
                "",
                "Optimization"
            )

    def test_empty_exam_coverage_validation(self):
        with self.assertRaises(ValueError):
            Exam(
                "Final Exam",
                "Calculus",
                date.today(),
                "Written Exam",
                "   "
            )

    def test_reject_invalid_task(self):
        with self.assertRaises(TypeError):
            self.manager.add_task("Not a task")

    def test_prevent_duplicate_task(self):
        task = Task(
            "Calculus Homework",
            "Calculus",
            date.today()
        )

        self.manager.add_task(task)

        with self.assertRaises(ValueError):
            self.manager.add_task(task)

    def test_remove_task(self):
        task = Task(
            "OOP Project",
            "Object-Oriented Programming",
            date.today()
        )

        self.manager.add_task(task)

        result = self.manager.remove_task(task)

        self.assertTrue(result)
        self.assertEqual(self.manager.get_task_count(), 0)

    def test_update_task(self):
        old_task = Task(
            "Old Homework",
            "Calculus",
            date.today()
        )

        new_task = Task(
            "New Homework",
            "Calculus",
            date.today() + timedelta(days=2)
        )

        self.manager.add_task(old_task)

        result = self.manager.update_task(old_task, new_task)

        self.assertTrue(result)
        self.assertEqual(self.manager.view_tasks()[0].title, "New Homework")


    def test_invalid_days_type(self):
        with self.assertRaises(TypeError):
            self.analyzer.get_upcoming_tasks("seven")

    def test_negative_days_validation(self):
        with self.assertRaises(ValueError):
            self.analyzer.get_upcoming_tasks(-1)

    def test_tasks_by_priority(self):
        high_task = Task(
            "HCI Wireframe",
            "Human-Computer Interaction",
            date.today() + timedelta(days=1)
        )

        medium_task = Task(
            "OOP Assignment",
            "Object-Oriented Programming",
            date.today() + timedelta(days=5)
        )

        low_task = Task(
            "Calculus Review",
            "Calculus",
            date.today() + timedelta(days=10)
        )

        overdue_task = Task(
            "Old Activity",
            "Calculus",
            date.today() - timedelta(days=2)
        )

        completed_task = Task(
            "Finished Project",
            "Object-Oriented Programming",
            date.today() + timedelta(days=2)
        )
        completed_task.mark_complete()

        for task in [
            high_task,
            medium_task,
            low_task,
            overdue_task,
            completed_task
        ]:
            self.manager.add_task(task)

        priorities = self.analyzer.get_tasks_by_priority()

        self.assertEqual(len(priorities["High"]), 1)
        self.assertEqual(len(priorities["Medium"]), 1)
        self.assertEqual(len(priorities["Low"]), 1)
        self.assertEqual(len(priorities["Overdue"]), 1)
        self.assertEqual(len(priorities["Completed"]), 1)

    def test_summary_priority_counts(self):
        task = Task(
            "Calculus Homework",
            "Calculus",
            date.today() + timedelta(days=1)
        )

        self.manager.add_task(task)

        summary = self.analyzer.generate_summary()

        self.assertEqual(summary["high_priority_tasks"], 1)
        self.assertEqual(summary["medium_priority_tasks"], 0)
        self.assertEqual(summary["low_priority_tasks"], 0)

    def test_completed_tasks_excluded_from_upcoming(self):
        task = Task(
            "Completed OOP Project",
            "Object-Oriented Programming",
            date.today() + timedelta(days=2)
        )

        task.mark_complete()
        self.manager.add_task(task)

        upcoming = self.analyzer.get_upcoming_tasks()

        self.assertEqual(len(upcoming), 0)


if __name__ == "__main__":
    unittest.main()
