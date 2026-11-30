# DeadlineLens UML Class Diagram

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

    TaskManager "1" --> "1" WorkloadAnalyzer : uses
```