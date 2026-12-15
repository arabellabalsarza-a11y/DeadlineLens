import unittest
from datetime import date, datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from deadlinelens import Task, TaskManager, WorkloadAnalyzer


class TestImprovements(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()
        self.analyzer = WorkloadAnalyzer(self.manager)
        self.a = Task('A', 'Math', date.today() + timedelta(days=2), 6)
        self.b = Task('B', 'Math', date.today() + timedelta(days=5), 4)
        self.c = Task('C', 'OOP', date.today() + timedelta(days=3), 8)
        for task in (self.a, self.b, self.c):
            self.manager.add_task(task)
        self.c.mark_complete()

    def test_completion_and_average(self):
        self.assertAlmostEqual(self.analyzer.calculate_completion_rate(), 100/3)
        self.assertEqual(self.analyzer.calculate_average_workload(), 6)

    def test_grouped_workload(self):
        self.assertEqual(self.analyzer.get_workload_by_subject(), {'Math': 10, 'OOP': 8})
        self.assertEqual(self.analyzer.get_workload_by_subject(True), {'Math': 10})
        self.assertEqual(self.analyzer.get_busiest_day(), (self.a.due_date, 6))

    def test_capacity_and_recommendations(self):
        self.assertEqual(self.analyzer.detect_workload_overload(8)['excess_hours'], 2)
        self.assertEqual(self.analyzer.recommend_tasks(), [self.a, self.b])
        self.assertFalse(self.analyzer.detect_workload_overload(10)['overloaded'])

    def test_overdue_and_date_normalization(self):
        past = Task('Past', 'Math', datetime.now() - timedelta(days=1), 2)
        self.manager.add_task(past)
        self.assertEqual(self.analyzer.calculate_overdue_workload(), 2)
        self.assertEqual(self.analyzer.recommend_tasks()[0], past)

    def test_empty_and_validation(self):
        empty = WorkloadAnalyzer(TaskManager())
        self.assertEqual(empty.calculate_completion_rate(), 0)
        self.assertEqual(empty.calculate_average_workload(), 0)
        self.assertIsNone(empty.get_busiest_day())
        with self.assertRaises(ValueError):
            self.analyzer.detect_workload_overload(0)
        with self.assertRaises(ValueError):
            Task('A', 'Math', date.today(), -1)

    def test_csv_export(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'summary.csv'
            self.analyzer.export_summary(file)
            self.assertIn('completion_rate_percent', file.read_text())

    def test_charts(self):
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from deadlinelens.visualization import (plot_workload_by_subject,
            plot_completion_status, plot_deadline_workload)
        for analyzer in (self.analyzer, WorkloadAnalyzer(TaskManager())):
            for plot in (plot_workload_by_subject, plot_completion_status, plot_deadline_workload):
                fig = plot(analyzer)
                fig.canvas.draw()
                plt.close(fig)
