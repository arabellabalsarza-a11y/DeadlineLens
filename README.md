# DeadlineLens: Academic Workload Analyzer


## Project Overview

Managing assignments, projects, and examinations can be challenging for college students, especially when deadlines start to pile up. **DeadlineLens** was developed to make academic task management easier and more organized.

It is a Python-based library that helps students keep track of their academic responsibilities, monitor deadlines, check task priorities, and understand their workload. Through its four main classes, `Task`, `Assessment`, `TaskManager`, and `WorkloadAnalyzer`, DeadlineLens provides a simple way to manage tasks and plan study time more effectively.

## Features

- Create and manage academic tasks and assessments.
- Support both assignments and examinations through the `Assessment` class.
- Track completed and pending tasks.
- Search and sort tasks by due date.
- Monitor upcoming and overdue deadlines.
- Identify task priorities: High, Medium, Low, Overdue, and Completed.
- Calculate weekly, total, and remaining workload.
- Generate an academic workload summary.
- Keep completed assessments in the task records.

## Project Structure

```text
DeadlineLens/
│
├── deadlinelens/
│   ├── __init__.py
│   ├── task.py
│   ├── assessment.py
│   ├── task_manager.py
│   └── workload_analyzer.py
│
├── tests/
│   └── test_deadlinelens.py
│
├── demo.py
├── UML Diagram.md
├── README.md
├── LICENSE
└── pyproject.toml
```

## Main Classes

### 1. Task

The base class that represents a general academic task. It stores the task title, subject, due date, and completion status.

### 2. Assessment

Inherits from `Task` and represents both assignments and examinations. It stores assessment-specific information depending on its type.

### 3. TaskManager

Manages the academic tasks and assessments. It supports adding, removing, updating, viewing, searching, and sorting tasks.

### 4. WorkloadAnalyzer

Analyzes academic workloads by checking deadlines, calculating estimated hours, identifying priorities, and generating summaries.

## OOP Concepts Used

- **Encapsulation:** Uses private attributes to protect object data.
- **Inheritance:** The `Assessment` class inherits from the `Task` class.
- **Polymorphism:** The `Assessment` class overrides the `get_details()` method of `Task`.
- **Abstraction:** Classes organize related data and operations into clear responsibilities.

## Requirements

- Python 3.8 or higher

## Installation

Clone the repository:

```bash
git clone https://github.com/arabellabalsarza-a11y/DeadlineLens.git
cd DeadlineLens
```

Install the library:

```bash
python -m pip install .
```

## Example Usage

```python
from datetime import date, timedelta
from deadlinelens import Task, Assessment, TaskManager, WorkloadAnalyzer

manager = TaskManager()

assignment = Assessment(
    title="Python Final Project",
    subject="Object-Oriented Programming",
    due_date=date.today() + timedelta(days=3),
    assessment_kind="assignment",
    assignment_type="Programming Project",
    estimated_hours=8
)

exam = Assessment(
    title="Calculus Final Examination",
    subject="Calculus",
    due_date=date.today() + timedelta(days=5),
    assessment_kind="exam",
    exam_type="Written Examination",
    coverage="Applications of Derivatives",
    duration_minutes=90,
    review_hours=5
)

manager.add_task(assignment)
manager.add_task(exam)

analyzer = WorkloadAnalyzer(manager)

print(assignment.get_details())
print(analyzer.generate_summary())
```

## Running the Demo

Run the demonstration program:

```bash
python demo.py
```

## Running the Tests

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

The project has **35 unit tests** covering its main classes and functionalities.

## UML Class Diagram

See [UML Diagram.md](UML%20Diagram.md) for the updated UML class diagram showing the four main classes and their relationships.

## Contributors

- Balansag, Jocelle L.
- Balsarza, Arabella C.
- Del Puerto, Faith Braica G.
- Nanual, Cyril Jay J.

## License

This project is licensed under the MIT License.