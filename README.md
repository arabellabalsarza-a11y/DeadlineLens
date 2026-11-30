# DeadlineLens

**Academic Workload Analyzer**

DeadlineLens is a Python library designed to help college students organize, manage, and monitor their academic workload. It allows users to manage assignments, examinations, and other academic tasks while analyzing deadlines, priorities, and estimated workloads.

## Features

- **Task Management** – Add, view, update, and remove academic tasks.
- **Deadline Monitoring** – Identify upcoming and overdue tasks.
- **Priority Analysis** – Classify tasks as High, Medium, Low, Overdue, or Completed.
- **Workload Analysis** – Calculate the total estimated study hours of incomplete assignments due from today through the next seven days.
- **Workload Summary** – Generate a summary of completed, pending, overdue, and upcoming tasks.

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
**Note:** The current version calculates workload hours using assignments with estimated study hours. Examinations are included in task monitoring and priority analysis but do not contribute to the estimated workload hours.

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
