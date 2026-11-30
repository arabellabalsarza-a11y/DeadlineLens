# DeadlineLens

**Academic Workload Analyzer**

DeadlineLens is a Python library designed to help college students organize, manage, and monitor their academic workload. It allows users to manage assignments, examinations, and other academic tasks while analyzing deadlines, priorities, and estimated workloads.

## Features

- **Task Management** – Add, view, update, and remove academic tasks.
- **Deadline Monitoring** – Identify upcoming and overdue tasks.
- **Priority Analysis** – Classify tasks as High, Medium, Low, Overdue, or Completed.
- **Workload Analysis** – Calculate the estimated number of study hours for upcoming tasks.
- **Workload Summary** – Generate summaries of completed, pending, overdue, and upcoming tasks.

## Project Structure

```text
DeadlineLens/
│
├── deadlinelens/
│   ├── __init__.py
│   ├── task.py
│   ├── assignment.py
│   ├── exam.py
│   ├── task_manager.py
│   └── workload_analyzer.py
│
├── tests/
│   └── test_deadlinelens.py
│
├── demo.py
├── README.md
├── LICENSE
└── .gitignore
```

## Requirements

- Python 3.8 or later (subject to compatibility testing).
- Git for cloning the repository.
- A Python development environment.

**Note:** Visual Studio Code is recommended for development but is not required to use the library.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/arabellabalsarza-a11y/DeadlineLens.git
```

### 2. Navigate to the Project Folder

```bash
cd DeadlineLens
```

### 3. Run the Demonstration Program

```bash
python demo.py
```

## Example Usage

```python
from datetime import date, timedelta

from deadlinelens import (
    Assignment,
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

# Manage tasks
manager = TaskManager()
manager.add_task(assignment)

# Analyze workload
analyzer = WorkloadAnalyzer(manager)

print(assignment.get_details())
print("Priority:", analyzer.calculate_task_priority(assignment))
print("Summary:", analyzer.generate_summary())
```

## Running Tests

To run the unit tests, execute:

```bash
python -m unittest discover -s tests -v
```

## Object-Oriented Programming Concepts

DeadlineLens demonstrates the following Object-Oriented Programming concepts:

- **Encapsulation** – Uses private attributes and properties to control access to object data.
- **Inheritance** – Assignment and Exam inherit from the Task class.
- **Polymorphism** – Different task types provide their own implementations of the `get_details()` method.
- **Composition** – WorkloadAnalyzer works with a TaskManager object to analyze managed tasks.
- **Dunder Methods** – Implements special methods such as `__repr__()`, `__eq__()`, and `__lt__()`.

## Contributors

Developed by:

- Arabella Balsarza – Project Leader
- Jocelle Balansag
- Faith Braica Del Puerto
- Cyril Nanual

## Project Status

DeadlineLens is currently under development as part of an Object-Oriented Programming final project.

Future improvements may include:

- Additional workload analysis tools.
- Improved task validation.
- Package distribution through TestPyPI.
- Official publication on PyPI.

## License

This project is licensed under the MIT License. See the LICENSE file for details.


## Project Overview

DeadlineLens is a Python-based task management library designed to help students organize and monitor their academic responsibilities.

It allows users to manage assignments and examinations by recording their titles, subjects, due dates, completion status, and estimated working hours.

The library also provides workload analysis features that help students identify upcoming tasks, track overdue activities, calculate their weekly workload, and determine task priorities.

DeadlineLens aims to make academic task management more organized and help students become more aware of their deadlines and workload.


## UML Class Diagram

The following UML Class Diagram illustrates the structure of DeadlineLens, including its classes, attributes, methods, and relationships.

### Class Structure

```mermaid
classDiagram
    direction TB

    class Task {
        -str title
        -str subject
        -date due_date
        -bool is_completed
        -float estimated_hours
        +__init__(title, subject, due_date, estimated_hours, is_completed=False)
        +mark_completed() None
        +__eq__(other: Task) bool
        +__str__() str
    }

    class Assignment {
        -str assignment_type
        +__init__(title, subject, due_date, estimated_hours, assignment_type, is_completed=False)
        +__str__() str
    }

    class Exam {
        -str exam_type
        -str coverage
        +__init__(title, subject, due_date, estimated_hours, exam_type, coverage, is_completed=False)
        +__str__() str
    }

    class TaskManager {
        -__tasks: list~Task~
        +add_task(task: Task) bool
        +remove_task(task: Task) bool
        +update_task(old_task: Task, new_task: Task) bool
        +view_tasks() list~Task~
        +get_task_count() int
    }

    class WorkloadAnalyzer {
        -__task_manager: TaskManager
        +get_upcoming_tasks(days: int = 7) list~Task~
        +get_overdue_tasks() list~Task~
        +calculate_weekly_workload() float
        +calculate_task_priority(task: Task) str
        +get_tasks_by_priority() dict
        +generate_summary() dict
    }

    Task <|-- Assignment
    Task <|-- Exam
    TaskManager "1" *-- "1" WorkloadAnalyzer
```
