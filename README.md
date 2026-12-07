# DeadlineLens

**Academic Workload Analyzer**

DeadlineLens is a Python library designed to help college students organize, manage, and monitor their academic workload. It allows users to manage assignments, examinations, and other academic tasks while analyzing deadlines, priorities, and estimated workloads.

## Features

- **Task Management** – Add, view, update, and remove academic tasks.
- **Assignment and Exam Management** – Organize assignments and examinations with their respective details.
- **Input Validation** – Prevent invalid or empty task information.
- **Deadline Monitoring** – Identify upcoming and overdue tasks.
- **Priority Analysis** – Classify tasks as High, Medium, Low, Overdue, or Completed.
- **Workload Analysis** – Calculate estimated study hours for incomplete assignments due within seven days.
- **Workload Summary** – Generate summaries of total, completed, pending, overdue, and upcoming tasks.

## Project Objectives

The main objective of DeadlineLens is to develop a Python-based library that helps students manage their academic tasks and monitor their workloads.

Specifically, the project aims to:

1. Provide a simple way to organize academic assignments and examinations.
2. Allow users to add, view, update, and remove tasks.
3. Monitor upcoming and overdue deadlines.
4. Identify task priorities based on their due dates and completion status.
5. Calculate estimated weekly workload hours.
6. Generate summaries of academic tasks and workload information.
7. Apply Object-Oriented Programming concepts in developing a reusable Python library.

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
├── pyproject.toml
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

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv deadlinelens-test-env
```

Activate the environment:

**Windows PowerShell:**

```powershell
.\deadlinelens-test-env\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source deadlinelens-test-env/bin/activate
```

### 4. Install DeadlineLens

Install the package using pip:

```bash
python -m pip install .
```

After installation, the DeadlineLens library can be imported and used in Python programs.

### 5. Run the Demonstration Program

```bash
python demo.py
```

## Example Usage

```python
from datetime import date, timedelta

from deadlinelens import (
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

# Create an examination
exam = Exam(
    "Final Examination",
    "Calculus",
    date.today() + timedelta(days=7),
    "Written Examination",
    "Optimization"
)

# Manage tasks
manager = TaskManager()
manager.add_task(assignment)
manager.add_task(exam)

# Analyze workload
analyzer = WorkloadAnalyzer(manager)

print(assignment.get_details())
print("Priority:", analyzer.calculate_task_priority(assignment))
print("Summary:", analyzer.generate_summary())
```

## Running Tests

DeadlineLens includes unit tests to check its classes, methods, input validation, task management, and workload analysis.

To run the tests, execute the following command in the project terminal:

```bash
python -m unittest discover -s tests -v
```

### Testing Results

The project successfully passed all 24 unit tests during the development and testing phase.

Expected summary:

```text
Ran 24 tests in ...

OK
```

## Object-Oriented Programming Concepts

DeadlineLens demonstrates the following Object-Oriented Programming concepts:

- **Encapsulation** – Uses private attributes and properties to protect and control access to object data.
- **Inheritance** – Assignment and Exam inherit common attributes and methods from the Task class.
- **Polymorphism** – Assignment and Exam provide their own implementations of the `get_details()` method.
- **Object Relationships** – WorkloadAnalyzer uses a TaskManager object to access and analyze academic tasks.
- **Dunder Methods** – The Task class implements special methods such as `__repr__()`, `__eq__()`, and `__lt__()` for object representation, comparison, and sorting.

## UML Class Diagram

The following diagram illustrates the structure and relationships of the DeadlineLens classes.

```mermaid
classDiagram
    direction TB

    class Task {
        -str __title
        -str __subject
        -date __due_date
        -bool __is_completed
        +__init__(title, subject, due_date)
        +mark_complete() None
        +get_details() str
        +__repr__() str
        +__eq__(other) bool
        +__lt__(other) bool
    }

    class Assignment {
        -str __assignment_type
        -float __estimated_hours
        +__init__(title, subject, due_date, assignment_type, estimated_hours)
        +get_details() str
    }

    class Exam {
        -str __exam_type
        -str __coverage
        +__init__(title, subject, due_date, exam_type, coverage)
        +get_details() str
    }

    class TaskManager {
        -list __tasks
        +add_task(task) None
        +remove_task(task) bool
        +update_task(old_task, new_task) bool
        +view_tasks() list
        +get_task_count() int
    }

    class WorkloadAnalyzer {
        -TaskManager __task_manager
        +get_upcoming_tasks(days=7) list
        +get_overdue_tasks() list
        +calculate_weekly_workload() float
        +calculate_task_priority(task) str
        +get_tasks_by_priority() dict
        +generate_summary() dict
    }

    Task <|-- Assignment
    Task <|-- Exam
    TaskManager <-- WorkloadAnalyzer : uses
```

## Contributors

Developed by:

- **Arabella Balsarza** – Project Leader
- Jocelle Balansag
- Faith Braica Del Puerto
- Cyril Nanual

## Project Status

DeadlineLens has completed its core development, implementation, documentation, and unit testing requirements as an Object-Oriented Programming final project.

The package was successfully built and installed locally using pip, and all 24 unit tests passed during verification.

### Future Improvements

Future improvements may include:

- Additional workload analysis tools.
- Improved task validation.
- Package distribution through TestPyPI.
- Official publication on PyPI.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
