"""Demonstrate DeadlineLens using the included sample academic tasks."""

from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt

from deadlinelens import TaskManager, WorkloadAnalyzer
from deadlinelens.visualization import (
    plot_workload_by_subject,
    plot_completion_status,
    plot_deadline_workload,
)


def main():
    project = Path(__file__).resolve().parent
    output = project / "outputs"
    output.mkdir(exist_ok=True)
    manager = TaskManager.load_from_csv(project / "sample_tasks.csv")
    analyzer = WorkloadAnalyzer(manager, as_of=date(2026, 12, 15))

    print("=" * 50)
    print("DEADLINELENS | Academic Workload Analyzer")
    print(f"Reference date: {analyzer.as_of}")
    print("=" * 50)

    # Display tasks and their priorities.
    print("\nACADEMIC TASKS")
    for task in manager.sort_tasks_by_due_date():
        print(f"{task.due_date} | {task.title} | "
              f"{task.estimated_hours:g} hrs | "
              f"{analyzer.calculate_task_priority(task)}")

    # Display descriptive workload statistics.
    print("\nWORKLOAD SUMMARY")
    for metric, value in analyzer.generate_summary().items():
        label = metric.replace("_", " ").title()
        if isinstance(value, float):
            print(f"{label}: {value:.2f}")
        else:
            print(f"{label}: {value}")

    print("\nREMAINING WORKLOAD BY SUBJECT")
    for subject, hours in analyzer.get_workload_by_subject(pending_only=True).items():
        print(f"{subject}: {hours:g} hrs")

    # Identify the deadline with the most pending work.
    busiest = analyzer.get_busiest_day()
    if busiest:
        day, hours = busiest
        print(f"\nBusiest upcoming deadline: {day} ({hours:g} hrs)")
    else:
        print("\nNo upcoming pending deadlines.")

    # Compare pending near-term work with a sample study capacity.
    capacity = 15
    overload = analyzer.detect_workload_overload(capacity)
    print("\nWORKLOAD OVERLOAD")
    print(f"Available study time: {capacity} hrs")
    print(f"Upcoming and overdue workload: {overload['workload_hours']:g} hrs")
    print(f"Overloaded: {'Yes' if overload['overloaded'] else 'No'}")
    print(f"Excess workload: {overload['excess_hours']:g} hrs")

    print("\nRECOMMENDED TASK ORDER")
    for number, task in enumerate(analyzer.recommend_tasks(), start=1):
        print(f"{number}. {task.title} | {task.due_date} | "
              f"{task.estimated_hours:g} hrs")

    # Export task records and the analytical summary.
    manager.save_to_csv(output / "tasks.csv")
    analyzer.export_summary(output / "workload_summary.csv")

    # Supply only pending tasks to the deadline chart because the current
    # visualization module groups all tasks by default.
    pending_manager = TaskManager()
    for task in manager.view_pending_tasks():
        pending_manager.add_task(task)
    pending_analyzer = WorkloadAnalyzer(pending_manager, as_of=analyzer.as_of)

    # Generate and save all four visualizations.
    charts = {
        "workload_by_subject": plot_workload_by_subject(analyzer),
        "remaining_by_subject": plot_workload_by_subject(analyzer, pending_only=True),
        "completion_status": plot_completion_status(analyzer),
        "deadline_workload": plot_deadline_workload(pending_analyzer),
    }
    for name, figure in charts.items():
        figure.savefig(output / f"{name}.png", dpi=160)
        plt.close(figure)

    print(f"\nCSV files and four charts saved in: {output}")


if __name__ == "__main__":
    main()
