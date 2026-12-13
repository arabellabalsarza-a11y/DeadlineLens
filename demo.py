
from datetime import date, timedelta

from deadlinelens import (
    Assessment,
    TaskManager,
    WorkloadAnalyzer
)

# Create academic assessments for four college subjects

task1 = Assessment(
    "Python Final Project",
    "Object-Oriented Programming",
    date.today() + timedelta(days=3),
    "assignment",
    assignment_type="Programming Project",
    estimated_hours=8,
    submission_format="Python File",
    work_mode="Group"
)

task2 = Assessment(
    "Statistical Analysis",
    "Linear and Non-Linear Model",
    date.today() + timedelta(days=5),
    "assignment",
    assignment_type="Laboratory Activity",
    estimated_hours=4,
    submission_format="Research Report",
    work_mode="Individual"
)

task3 = Assessment(
    "Wireframe Submission",
    "Human-Computer Interaction",
    date.today() + timedelta(days=2),
    "assignment",
    assignment_type="Design Project",
    estimated_hours=6,
    submission_format="Design File",
    work_mode="Group"
)

task4 = Assessment(
    "Optimization Examination",
    "Calculus",
    date.today() + timedelta(days=7),
    "exam",
    exam_type="Written Examination",
    coverage="Optimization Problems",
    duration_minutes=90,
    review_hours=5
)

# Create the task manager
manager = TaskManager()

# Add all academic assessments
manager.add_task(task1)
manager.add_task(task2)
manager.add_task(task3)
manager.add_task(task4)

# Create the workload analyzer
analyzer = WorkloadAnalyzer(manager)

# Display project heading
print("===================================")
print("          DEADLINELENS")
print("     ACADEMIC WORKLOAD ANALYZER")
print("===================================")

# Display all academic assessments
for task in manager.view_tasks():
    print("\n" + task.get_details())
    print("Priority:", analyzer.calculate_task_priority(task))
    print("-----------------------------------")

# Demonstrate completed assessment retention
task1.mark_complete()

print("\n========== COMPLETED ASSESSMENT ==========")
print(task1.get_details())
print("Assessment retained:", task1 in manager.view_tasks())
print("==========================================")

# Display workload summary
print("\n========== WORKLOAD SUMMARY ==========")

summary = analyzer.generate_summary()

for key, value in summary.items():
    print(f"{key.replace('_', ' ').title()}: {value}")

print("======================================")

# Display pending and completed assessments
print("\n========== ASSESSMENT STATUS ==========")

print("\nPending Assessments:")
for task in manager.view_pending_tasks():
    print("-", task.title)

print("\nCompleted Assessments:")
for task in manager.view_completed_tasks():
    print("-", task.title)

print("=======================================")
