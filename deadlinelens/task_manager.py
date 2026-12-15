import csv
from datetime import date
from .task import Task
from .assessment import Assessment


CSV_FIELDS = ("kind", "title", "subject", "due_date", "estimated_hours",
              "is_completed", "assignment_type", "submission_format", "work_mode",
              "exam_type", "coverage", "duration_minutes", "review_hours")


class TaskManager:
    """Manages academic tasks and assessments in DeadlineLens."""

    def __init__(self):
        self.__tasks = []

    def add_task(self, task):
        """Add a valid academic task or assessment."""
        if not isinstance(task, Task):
            raise TypeError("Only valid Task or Assessment objects can be added.")

        if task in self.__tasks:
            raise ValueError("This task already exists.")

        self.__tasks.append(task)
        return True

    def remove_task(self, task):    
        """Remove a task only if it is not completed."""
        if task not in self.__tasks:
            return False

        stored = self.__tasks[self.__tasks.index(task)]

        if stored.is_completed:
            raise ValueError("Completed tasks cannot be removed.")

        self.__tasks.remove(stored)
        return True

    def update_task(self, old_task, new_task):
        """Replace an existing task if it is not completed."""
        if not isinstance(new_task, Task):
            raise TypeError("New task must be a valid Task object.")

        if old_task not in self.__tasks:
            return False

        index = self.__tasks.index(old_task)
        stored = self.__tasks[index]

        if stored.is_completed:
            raise ValueError("Completed tasks cannot be replaced.")

        if new_task != stored and new_task in self.__tasks:
            raise ValueError("This task already exists.")

        self.__tasks[index] = new_task
        return True

    def view_tasks(self):
        """Return a copy of all managed tasks."""
        return self.__tasks.copy()

    def view_pending_tasks(self):
        """Return all tasks that are not completed."""
        return [
            task for task in self.__tasks
            if not task.is_completed
        ]

    def view_completed_tasks(self):
        """Return all completed tasks."""
        return [
            task for task in self.__tasks
            if task.is_completed
        ]

    def search_task(self, keyword):
        """Search tasks by title or subject."""
        if not isinstance(keyword, str):
            raise TypeError("Search keyword must be a string.")

        keyword = keyword.strip().lower()

        return [
            task for task in self.__tasks
            if keyword in task.title.lower()
            or keyword in task.subject.lower()
        ]

    def sort_tasks_by_due_date(self):
        """Return tasks arranged by due date."""
        return sorted(self.__tasks, key=lambda task: task.due_date)

    def get_task_count(self):
        """Return the total number of managed tasks."""
        return len(self.__tasks)

    def get_pending_count(self):
        """Return the number of pending tasks."""
        return len(self.view_pending_tasks())

    def get_completed_count(self):
        """Return the number of completed tasks."""
        return len(self.view_completed_tasks())


    def mark_complete(self, task):
        """Mark the stored task complete; return False if not found."""
        if task not in self.__tasks:
            return False
        self.__tasks[self.__tasks.index(task)].mark_complete()
        return True

    def reopen_task(self, task):
        """Reopen a stored task so it can be corrected or removed."""
        if task not in self.__tasks:
            return False
        self.__tasks[self.__tasks.index(task)].mark_pending()
        return True

    def save_to_csv(self, filename):
        """Save all tasks, including completed records and assessment metadata."""
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            for task in self.__tasks:
                row = {field: getattr(task, field, None) for field in CSV_FIELDS}
                row['kind'] = getattr(task, 'assessment_kind', 'task')
                row['due_date'] = task.due_date.isoformat()
                row['is_completed'] = str(task.is_completed).lower()
                if row['kind'] == 'exam':
                    row['estimated_hours'] = None  # derived from review_hours
                writer.writerow(row)

    @classmethod
    def load_from_csv(cls, filename):
        """Return a new manager loaded from a CSV written by save_to_csv()."""
        manager = cls()
        with open(filename, newline='', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != list(CSV_FIELDS):
                raise ValueError('Invalid CSV header; use the sample_tasks.csv format.')
            for row in reader:
                try:
                    if None in row or any(value is None for value in row.values()):
                        raise ValueError('Incorrect number of columns.')
                    kind = row['kind']
                    common = (row['title'], row['subject'], date.fromisoformat(row['due_date']))
                    assignment_fields = ('assignment_type', 'submission_format', 'work_mode')
                    exam_fields = ('exam_type', 'coverage', 'duration_minutes', 'review_hours')
                    if kind == 'task':
                        if any(row[key] for key in assignment_fields + exam_fields):
                            raise ValueError('General tasks cannot contain assessment fields.')
                        task = Task(*common, estimated_hours=float(row['estimated_hours']))
                    elif kind == 'assignment':
                        if any(row[key] for key in exam_fields):
                            raise ValueError('Assignment contains exam fields.')
                        task = Assessment.assignment(*common, row['assignment_type'],
                            float(row['estimated_hours']), row['submission_format'] or None,
                            row['work_mode'] or None)
                    elif kind == 'exam':
                        if any(row[key] for key in assignment_fields + ('estimated_hours',)):
                            raise ValueError('Exam contains assignment fields.')
                        task = Assessment.exam(*common, row['exam_type'], row['coverage'],
                            int(row['duration_minutes']) if row['duration_minutes'] else None,
                            float(row['review_hours']) if row['review_hours'] else None)
                    else:
                        raise ValueError('Unknown task kind.')
                    if row['is_completed'] == 'true':
                        task.mark_complete()
                    elif row['is_completed'] != 'false':
                        raise ValueError('Completion status must be true or false.')
                    manager.add_task(task)
                except (ValueError, TypeError) as error:
                    raise ValueError(f'CSV row {reader.line_num}: {error}') from error
        return manager
