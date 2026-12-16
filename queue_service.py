import json
from typing import List, Optional
from models import Task, TaskPriority, TaskState, validate_task_data

class TaskQueue:
    """
    TaskQueue manages a collection of tasks, providing operations to add, sort, process, and persist tasks.
    It ensures tasks are stored with priority and state transitions are handled correctly.
    """

    def __init__(self, json_filepath: str = 'tasks.json'):
        """
        Initializes the TaskQueue with an optional JSON file path for persistence.

        :param json_filepath: Path to the JSON file where tasks are saved and loaded.
        """
        self.tasks: List[Task] = []
        self.json_filepath = json_filepath

    def add_task(self, task: Task) -> None:
        """
        Adds a task to the queue after validating it.

        :param task: The Task instance to be added.
        :raises ValueError: If the task is invalid.
        """
        if not validate_task_data(task.title, task.priority.value, task.state.value):
            raise ValueError("Invalid task data")
        self.tasks.append(task)

    def get_sorted_tasks(self) -> List[Task]:
        """
        Returns a list of tasks sorted by priority (highest first) and creation timestamp (FIFO for ties).

        :return: A list of Task instances sorted by priority and creation time.
        """
        return sorted(
            self.tasks,
            key=lambda t: (-t.priority.value, t.created_at)
        )

    def process_next_task(self) -> Optional[Task]:
        """
        Processes the next highest priority PENDING task by transitioning its state from PENDING to IN_PROGRESS,
        then to COMPLETED, and returns the task.

        :return: The processed Task instance or None if no PENDING tasks are available.
        """
        pending_tasks = [task for task in self.tasks if task.state == TaskState.PENDING]
        if not pending_tasks:
            return None

        # Sort pending tasks by priority and creation time
        pending_tasks.sort(key=lambda t: (-t.priority.value, t.created_at))
        next_task = pending_tasks[0]

        # Transition state
        next_task.state = TaskState.IN_PROGRESS
        next_task.state = TaskState.COMPLETED

        return next_task

    def save_to_json(self) -> None:
        """
        Serializes all tasks to a JSON file with error handling for I/O operations.

        :raises IOError: If there is an error writing to the JSON file.
        """
        try:
            with open(self.json_filepath, 'w') as file:
                json.dump([task.to_dict() for task in self.tasks], file, indent=4)
        except IOError as e:
            raise IOError(f"Error saving tasks to JSON: {e}")

    def load_from_json(self) -> None:
        """
        Reads tasks from a JSON file and restores Task instances with exception handling.

        :raises FileNotFoundError: If the JSON file does not exist.
        :raises ValueError: If the JSON data is invalid.
        """
        try:
            with open(self.json_filepath, 'r') as file:
                task_data = json.load(file)
                self.tasks = [Task.from_dict(data) for data in task_data]
        except FileNotFoundError:
            raise FileNotFoundError(f"JSON file not found: {self.json_filepath}")
        except (json.JSONDecodeError, ValueError) as e:
            raise ValueError(f"Error loading tasks from JSON: {e}")

    def clear_queue(self) -> None:
        """
        Clears all tasks from the queue.
        """
        self.tasks.clear()

    def get_summary_statistics(self) -> dict:
        """
        Returns summary statistics about the tasks in the queue.

        :return: A dictionary containing statistics such as total tasks, tasks by state, etc.
        """
        stats = {
            "total_tasks": len(self.tasks),
            "tasks_by_state": {
                state.value: sum(1 for task in self.tasks if task.state == state)
                for state in TaskState
            }
        }
        return stats

    def get_active_tasks(self) -> List[Task]:
        """
        Returns a list of tasks that are not in the COMPLETED or FAILED states.

        :return: A list of active Task instances.
        """
        return [task for task in self.tasks if task.state not in (TaskState.COMPLETED, TaskState.FAILED)]
