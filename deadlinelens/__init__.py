
"""DeadlineLens: A Python library for academic workload analysis."""

from .task import Task
from .assignment import Assignment
from .exam import Exam
from .task_manager import TaskManager
from .workload_analyzer import WorkloadAnalyzer

__version__ = "1.0.0"

__all__ = [
    "Task",
    "Assignment",
    "Exam",
    "TaskManager",
    "WorkloadAnalyzer",
]
