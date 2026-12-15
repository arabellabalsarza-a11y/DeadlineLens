import csv
import unittest
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from deadlinelens import Task, Assessment, TaskManager, WorkloadAnalyzer
from deadlinelens.task_manager import CSV_FIELDS


class TestFinalFeatures(unittest.TestCase):
    def setUp(self):
        self.today = date(2026, 12, 15)
        self.manager = TaskManager()

    def test_csv_round_trip(self):
        task = Task('Read, revise', 'OOP', self.today, 1.5)
        assignment = Assessment.assignment('Report', 'DS', self.today, 'Essay', 4, 'PDF', 'Group')
        exam = Assessment.exam('Exam', 'Math', self.today, 'Written', 'Derivatives', 90, 3.5)
        for item in (task, assignment, exam):
            self.manager.add_task(item)
        self.manager.mark_complete(assignment)
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'tasks.csv'
            self.manager.save_to_csv(file)
            restored = TaskManager.load_from_csv(file).view_tasks()
        self.assertEqual(restored, [task, assignment, exam])
        self.assertEqual([item.get_details() for item in restored],
                         [item.get_details() for item in (task, assignment, exam)])
        self.assertTrue(restored[1].is_completed)
        self.assertEqual(restored[2].review_hours, 3.5)

    def test_csv_empty(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'empty.csv'
            self.manager.save_to_csv(file)
            self.assertEqual(TaskManager.load_from_csv(file).get_task_count(), 0)

    def test_csv_invalid_row(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'bad.csv'
            with file.open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS)
                writer.writeheader()
                writer.writerow({'kind':'task', 'title':'A', 'subject':'B',
                                 'due_date':'2026-12-15', 'estimated_hours':2, 'is_completed':'maybe'})
            with self.assertRaisesRegex(ValueError, 'CSV row 2'):
                TaskManager.load_from_csv(file)

    def test_csv_duplicate(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'bad.csv'
            self.manager.add_task(Task('A', 'B', self.today, 2))
            self.manager.save_to_csv(file)
            lines = file.read_text().splitlines()
            file.write_text('\n'.join(lines + lines[1:]) + '\n')
            with self.assertRaisesRegex(ValueError, 'already exists'):
                TaskManager.load_from_csv(file)

    def test_reopen_and_correct(self):
        task = Task('A', 'B', self.today, 2)
        self.manager.add_task(task)
        self.assertTrue(self.manager.mark_complete(task))
        self.assertTrue(self.manager.reopen_task(task))
        self.assertFalse(task.is_completed)
        self.assertTrue(self.manager.update_task(task, Task('A', 'B', self.today, 3)))
        self.assertEqual(self.manager.view_tasks()[0].estimated_hours, 3)

    def test_wrong_assessment_fields(self):
        with self.assertRaises(ValueError):
            Assessment('A', 'B', self.today, 'assignment', assignment_type='Essay',
                       estimated_hours=2, review_hours=4)
        with self.assertRaises(ValueError):
            Assessment('A', 'B', self.today, 'exam', exam_type='Quiz', coverage='OOP', estimated_hours=4)

    def test_capacity_and_reference_date(self):
        self.manager.add_task(Task('Overdue', 'Math', self.today-timedelta(days=1), 3))
        self.manager.add_task(Task('Upcoming', 'Math', self.today+timedelta(days=7), 5))
        self.manager.add_task(Task('Later', 'OOP', self.today+timedelta(days=8), 4))
        analyzer = WorkloadAnalyzer(self.manager, as_of=self.today)
        self.assertEqual(analyzer.calculate_weekly_workload(), 5)
        self.assertEqual(analyzer.calculate_overdue_workload(), 3)
        self.assertEqual(analyzer.detect_workload_overload(6)['excess_hours'], 2)
        self.assertFalse(analyzer.detect_workload_overload(6, include_overdue=False)['overloaded'])
        self.assertEqual(analyzer.generate_summary()['general_tasks'], 3)
        self.assertEqual(analyzer.recommend_tasks()[0].title, 'Overdue')

    def test_effort_based_order(self):
        short = Task('Small', 'Math', self.today+timedelta(days=1), .5)
        large = Task('Big', 'Math', self.today+timedelta(days=4), 15)
        self.manager.add_task(short)
        self.manager.add_task(large)
        analyzer = WorkloadAnalyzer(self.manager, self.today)
        self.assertEqual(analyzer.recommend_tasks(), [large, short])

    def test_exam_without_review_hours(self):
        exam = Assessment.exam('Exam', 'Math', self.today, 'Quiz', 'Algebra')
        self.manager.add_task(exam)
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'tasks.csv'
            self.manager.save_to_csv(file)
            restored = TaskManager.load_from_csv(file).view_tasks()[0]
        self.assertIsNone(restored.review_hours)
        self.assertEqual(restored.estimated_hours, 0)
