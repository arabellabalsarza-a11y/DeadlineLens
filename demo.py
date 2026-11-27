
from datetime import date, timedelta

from deadlinelens import (
    Task,
    Assignment,
    Exam,
    TaskManager,
    WorkloadAnalyzer
)

# Create an assignment
assignment = Assignment(
    "Research Paper",
    "Data Science",
    date.today() + timedelta(days=3),
    "Written Report",
    5
)

# Create an exam
exam = Exam(
    "Final Examination",
    "OOP",
    date.today() + timedelta(days=5),
    "Written Exam",
    "Classes and Inheritance"
)

# Create a task manager
manager = TaskManager()

# Add tasks
manager.add_task(assignment)
manager.add_task(exam)

# Create workload analyzer
analyzer = WorkloadAnalyzer(manager)

# Display tasks
print("=== DEADLINELENS ===")

for task in manager.view_tasks():
    print(task.get_details())
    print("Priority:", analyzer.calculate_task_priority(task))
    print("--------------------")

# Display workload summary
print("=== WORKLOAD SUMMARY ===")
print(analyzer.generate_summary())
