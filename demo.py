

from datetime import date, timedelta

from deadlinelens import (
    Assignment,
    Exam,
    TaskManager,
    WorkloadAnalyzer
)

# Create academic tasks for four college subjects

task1 = Assignment(
    "Python Final Project",
    "Object-Oriented Programming",
    date.today() + timedelta(days=3),
    "Programming Project",
    8
)

task2 = Assignment(
    "Statistical Analysis",
    "Linear and Non-Linear Model",
    date.today() + timedelta(days=5),
    "Laboratory Activity",
    4
)

task3 = Assignment(
    "Wireframe Submission",
    "Human-Computer Interaction",
    date.today() + timedelta(days=2),
    "Design Project",
    6
)

task4 = Exam(
    "Optimization Examination",
    "Calculus",
    date.today() + timedelta(days=7),
    "Written Examination",
    "Optimization Problems"
)

# Create the task manager
manager = TaskManager()

# Add all academic tasks
manager.add_task(task1)
manager.add_task(task2)
manager.add_task(task3)
manager.add_task(task4)

# Create the workload analyzer
analyzer = WorkloadAnalyzer(manager)

# Display all academic tasks
print("===================================")
print("          DEADLINELENS")
print("     ACADEMIC WORKLOAD ANALYZER")
print("===================================")

for task in manager.view_tasks():
    print("\n" + task.get_details())
    print("Priority:", analyzer.calculate_task_priority(task))
    print("-----------------------------------")

# Display workload summary
print("\n========== WORKLOAD SUMMARY ==========")

summary = analyzer.generate_summary()

for key, value in summary.items():
    print(f"{key.replace('_', ' ').title()}: {value}")

print("======================================")
