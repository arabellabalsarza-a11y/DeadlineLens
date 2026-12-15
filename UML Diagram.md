# DeadlineLens UML Class Diagram

```mermaid
classDiagram
    direction TB

    class Task {
        -str __title
        -str __subject
        -date __due_date
        -float __estimated_hours
        -bool __is_completed
        +mark_complete()
        +reopen()
        +get_details()
    }

    class Assessment {
        -str __assessment_kind
        -str __assignment_type
        -float __estimated_hours
        -str __exam_type
        -float __review_hours
        +assignment()
        +exam()
        +get_details()
    }

    class TaskManager {
        -list __tasks
        +add_task(task)
        +remove_task(task)
        +update_task(old_task, new_task)
        +search_task(keyword)
        +view_pending_tasks()
        +save_to_csv(file_path)
        +load_from_csv(file_path)
    }

    class WorkloadAnalyzer {
        -TaskManager __task_manager
        -date __as_of
        +generate_summary()
        +calculate_weekly_workload()
        +calculate_remaining_workload()
        +detect_workload_overload()
        +recommend_tasks()
        +calculate_completion_rate()
        +calculate_average_workload()
    }

    Task <|-- Assessment
    TaskManager "1" o-- "0..*" Task
    WorkloadAnalyzer --> TaskManager
```
