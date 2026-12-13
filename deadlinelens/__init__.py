
"""DeadlineLens: A Python library for academic workload analysis."""

from .task import Task
from .assessment import Assessment
from .task_manager import TaskManager
from .workload_analyzer import WorkloadAnalyzer

__version__ = "1.1.0"

__all__ = [
    "Task",
    "Assessment",
    "TaskManager",
    "WorkloadAnalyzer",
]
