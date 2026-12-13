# DeadlineLens UML Class Diagram

```mermaid
classDiagram
    direction TB

    class Task {
        -str __title
        -str __subject
        +mark_complete()
        +get_details()
    }

    class Assessment {
        -str __assessment_kind
        +get_details()
    }

    class TaskManager {
        -list __tasks
        +add_task(task)
        +remove_task(task)
    }

    class WorkloadAnalyzer {
        +generate_summary()
        +calculate_weekly_workload()
    }

    Task <|-- Assessment
    TaskManager "1" o-- "0..*" Task
    WorkloadAnalyzer ..> TaskManager
```