
# DeadlineLens User Guide

## 1. Introduction

DeadlineLens is a Python library designed to help college students organize, manage, and monitor their academic workload. It helps users keep track of assignments, examinations, deadlines, task priorities, and estimated study hours.

This guide provides step-by-step instructions on how to use the library and its available features.

## 2. System Requirements

- Python 3.8 or later (subject to compatibility testing).
- Git for cloning the repository.
- A text editor or Python development environment.

Visual Studio Code is recommended but is not required.

## 3. Getting Started

### Step 1: Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/arabellabalsarza-a11y/DeadlineLens.git
```

### Step 2: Navigate to the Project Folder

```bash
cd DeadlineLens
```

### Step 3: Run the Demonstration Program

```bash
python demo.py
```

The demonstration program displays academic tasks, their priority classifications, and a workload summary.

## 4. Understanding the Classes

| Class | Description |
|---|---|
| Task | Represents a general academic task. |
| Assignment | Represents an assignment with an assignment type and estimated study hours. |
| Exam | Represents an examination with an exam type and coverage. |
| TaskManager | Manages academic tasks. |
| WorkloadAnalyzer | Analyzes deadlines, priorities, and estimated workloads. |

## 5. Using DeadlineLens

Create a Python file in the main DeadlineLens project folder. The following examples can be executed in sequence within the same file.

### 5.1 Importing the Library

```python
from datetime import date, timedelta

from deadlinelens import (
    Task,
    Assignment,
    Exam,
    TaskManager,
    WorkloadAnalyzer
)
```

### 5.2 Creating a General Task

```python
task = Task(
    "Group Meeting",
    "Research",
    date.today() + timedelta(days=2)
)
```

The Task class requires a title, subject, and due date.

### 5.3 Creating an Assignment

```python
assignment = Assignment(
    "Research Paper",
    "Data Science",
    date.today() + timedelta(days=3),
    "Written Report",
    5
)
```

The Assignment class requires:

- Title
- Subject
- Due date
- Assignment type
- Estimated study hours

### 5.4 Creating an Examination

```python
exam = Exam(
    "Final Examination",
    "OOP",
    date.today() + timedelta(days=5),
    "Written Exam",
    "Classes and Inheritance"
)
```

The Exam class requires:

- Title
- Subject
- Due date
- Examination type
- Examination coverage

### 5.5 Adding Tasks

Create a TaskManager object and add academic tasks.

```python
manager = TaskManager()

manager.add_task(task)
manager.add_task(assignment)
manager.add_task(exam)
```

### 5.6 Viewing Tasks

Display all academic tasks and their details.

```python
for item in manager.view_tasks():
    print(item.get_details())
    print("--------------------")
```

### 5.7 Counting Tasks

```python
print(manager.get_task_count())
```

Expected output:

```text
3
```

### 5.8 Updating a Task

Create a replacement task and update the existing task.

```python
updated_assignment = Assignment(
    "Research Paper",
    "Data Science",
    date.today() + timedelta(days=4),
    "Written Report",
    6
)

manager.update_task(
    assignment,
    updated_assignment
)

assignment = updated_assignment
```

The method returns True if the task is successfully updated and False if the original task is not found.

### 5.9 Removing a Task

```python
manager.remove_task(task)
```

The method returns True if the task is successfully removed and False if the task is not found.

### 5.10 Marking a Task as Completed

```python
assignment.mark_complete()

print(assignment.is_completed)
```

Expected output:

```text
True
```

Completed tasks are excluded from upcoming tasks, overdue tasks, and weekly workload calculations.

## 6. Workload Analysis

Create a WorkloadAnalyzer object using the existing TaskManager.

```python
analyzer = WorkloadAnalyzer(manager)
```

### 6.1 Checking Upcoming Tasks

```python
for item in analyzer.get_upcoming_tasks():
    print(item.get_details())
```

By default, this method displays incomplete tasks due from today through the next seven days.

Users can also specify a different number of days.

```python
upcoming = analyzer.get_upcoming_tasks(days=14)
```

### 6.2 Checking Overdue Tasks

```python
for item in analyzer.get_overdue_tasks():
    print(item.get_details())
```

An overdue task is an incomplete task whose deadline has already passed.

### 6.3 Checking Task Priority

```python
print(analyzer.calculate_task_priority(exam))
```

Expected output:

```text
Medium
```

DeadlineLens classifies tasks according to the following conditions:

| Priority | Condition |
|---|---|
| Completed | The task is marked as completed. |
| Overdue | The deadline has already passed. |
| High | Due today or within two days. |
| Medium | Due within three to seven days. |
| Low | Due in more than seven days. |

### 6.4 Calculating Weekly Workload

```python
print(analyzer.calculate_weekly_workload())
```

This method calculates the total estimated study hours of incomplete assignments due from today through the next seven days.

Expected output:

```text
0
```

The workload is zero because the assignment was marked as completed in Section 5.10.

**Note:** Examinations and general tasks do not have an `estimated_hours` attribute. Therefore, they do not contribute to the weekly workload hours.

### 6.5 Generating a Workload Summary

```python
print(analyzer.generate_summary())
```

Expected output:

```python
{
    "total_tasks": 2,
    "completed_tasks": 1,
    "pending_tasks": 1,
    "overdue_tasks": 0,
    "upcoming_tasks": 1,
    "weekly_workload_hours": 0
}
```

The summary reflects the previous operations in this guide, where the general task was removed and the updated assignment was marked as completed.

The workload summary contains the following information:

| Field | Description |
|---|---|
| total_tasks | Total number of academic tasks. |
| completed_tasks | Number of completed tasks. |
| pending_tasks | Number of incomplete tasks. |
| overdue_tasks | Number of incomplete tasks with past deadlines. |
| upcoming_tasks | Number of incomplete tasks due from today through the next seven days. |
| weekly_workload_hours | Total estimated study hours for upcoming incomplete assignments. |

**Note:** Pending tasks include all incomplete tasks, including upcoming tasks, overdue tasks, and tasks due beyond the seven-day period.

## 7. Demonstration Output

Running the demo.py file creates one assignment and one examination.

An example workload summary is shown below:

```python
{
    "total_tasks": 2,
    "completed_tasks": 0,
    "pending_tasks": 2,
    "overdue_tasks": 0,
    "upcoming_tasks": 2,
    "weekly_workload_hours": 5
}
```

Both tasks are classified as Medium priority because their deadlines are three and five days from the execution date.

The displayed deadlines may vary depending on the date the program is executed.

## 8. Troubleshooting

### Python Command Not Recognized

Ensure that Python is installed and added to your system PATH.

Check the installed Python version:

```bash
python --version
```

### ModuleNotFoundError

Ensure that the Python script is located in the main DeadlineLens project folder and that the deadlinelens package folder is present.

### File Not Found

Ensure that the terminal is currently located in the DeadlineLens project folder before running demo.py.

### Invalid Task Information

Use valid datetime.date objects for deadlines and non-negative numeric values for estimated study hours.

The current version does not provide comprehensive input validation.

## 9. Current Limitations

- Examinations do not contribute to estimated workload hours.
- Academic tasks are stored in memory and are not automatically saved after the program closes.
- Input validation is limited.
- The library does not currently provide a graphical user interface.
- Package publication on PyPI is planned as a future improvement.

## 10. Conclusion

DeadlineLens provides a simple, object-oriented approach to managing academic tasks and monitoring student workloads. By using its task management and workload analysis features, students can better organize their academic responsibilities and identify upcoming deadlines.

For additional project information, refer to the README.md file.
