# DeadlineLens: Academic Workload Analyzer

## Project Overview

**DeadlineLens** is a Python-based Academic Workload Analyzer designed to help college students organize and manage their academic responsibilities. It provides a simple way to track assignments, projects, and examinations, including their due dates, estimated hours, and completion status.

The system analyzes students' workloads by calculating remaining hours, identifying upcoming and overdue tasks, organizing priorities, and recommending which tasks should be completed first. It also includes CSV import and export for managing records and data visualizations using Matplotlib to make workload information easier to understand.

Developed using Object-Oriented Programming (OOP) concepts, DeadlineLens aims to help students stay organized, monitor their academic progress, and manage their time more effectively.

## Features

- **Task Management** - Create, update, search, remove, and organize academic tasks.
- **Assessment Management** - Manage assignments and examinations with additional details.
- **Deadline Monitoring** - Track upcoming and overdue tasks.
- **Workload Analysis** - Calculate total, remaining, and weekly workload hours.
- **Task Prioritization** - Identify priorities and receive task recommendations.
- **Workload Overload Detection** - Check whether the estimated workload exceeds the available capacity.
- **CSV Import and Export** - Save and load academic task records.
- **Data Visualization** - Generate charts to display workload distribution, deadlines, and task completion.
- **Workload Summary** - Generate summaries of academic responsibilities and progress.

## Main Classes

### 1. Task
Represents a general academic task. It stores information such as the title, subject, due date, estimated hours, and completion status.

### 2. Assessment
Inherits from the `Task` class and represents assignments and examinations. It stores additional information depending on the assessment type.

### 3. TaskManager
Handles the management of tasks and assessments. It supports adding, updating, removing, searching, sorting, and managing CSV records.

### 4. WorkloadAnalyzer
Analyzes academic workload by calculating hours, monitoring deadlines, identifying priorities, detecting workload overload, and generating summaries.

### 5. Visualization
Creates charts using Matplotlib to present workload information and task progress in a more understandable way.

## Data Visualization

DeadlineLens uses Matplotlib to generate visual representations of academic workload, including:

- Workload by subject
- Remaining workload by subject
- Task completion status
- Workload by deadline

Generated charts are saved in the `outputs/` folder.

## Project Structure

```text
DeadlineLens/
│
├── deadlinelens/
│   ├── __init__.py
│   ├── task.py
│   ├── assessment.py
│   ├── task_manager.py
│   ├── workload_analyzer.py
│   └── visualization.py
│
├── tests/
│   ├── test_deadlinelens.py
│   ├── test_final_features.py
│   └── test_improvements.py
│
├── outputs/
│   ├── completion_status.png
│   ├── deadline_workload.png
│   ├── remaining_by_subject.png
│   ├── workload_by_subject.png
│   ├── tasks.csv
│   └── workload_summary.csv
│
├── demo.py
├── sample_tasks.csv
├── requirements.txt
├── pyproject.toml
├── UML Diagram.md
├── README.md
└── LICENSE
```

## Object-Oriented Programming Concepts

DeadlineLens applies the following OOP concepts:

- **Encapsulation** - Organizes data and related methods within classes.
- **Inheritance** - The `Assessment` class inherits attributes and methods from the `Task` class.
- **Polymorphism** - The `Assessment` class provides its own implementation of the `get_details()` method.
- **Abstraction** - Separates the project's responsibilities into organized classes and methods.

## Requirements

- Python 3.8 or higher
- Matplotlib 3.6 or higher

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/arabellabalsarza-a11y/DeadlineLens.git
```

**2. Open the project folder**

```bash
cd DeadlineLens
```

**3. Install the required dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Install DeadlineLens**

```bash
python -m pip install .
```

## Running the Demo

To run the demonstration program:

```bash
python demo.py
```

## Running the Tests

To run all unit tests:

```bash
python -m unittest discover -s tests -v
```

The project currently has **51 passing unit tests** covering task management, assessments, workload analysis, CSV operations, and visualization features.

## UML Class Diagram

See [UML Diagram.md](UML%20Diagram.md) for the UML class diagram showing the project's classes and their relationships.

## Contributors

- Balansag, Jocelle L.
- Balsarza, Arabella C.
- Del Puerto, Faith Braica G.
- Nanual, Cyril Jay J.

## Project Information

- **Project Name:** DeadlineLens
- **Project Type:** Python Library
- **Purpose:** Academic Workload Analysis
- **Version:** 1.1.0
- **License:** MIT License

## License

This project is licensed under the MIT License. See the `LICENSE` file for more information.