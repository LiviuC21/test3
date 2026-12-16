import json
from models import Task, TaskPriority, TaskState
from queue_service import TaskQueue

def main() -> None:
    # R1: Instantiate TaskQueue and populate it with 5 Task objects across varied priorities (LOW, MEDIUM, HIGH, CRITICAL).
    queue = TaskQueue()
    tasks = [
        Task(id=1, title="Low Priority Task", priority=TaskPriority.LOW, state=TaskState.PENDING),
        Task(id=2, title="Medium Priority Task", priority=TaskPriority.MEDIUM, state=TaskState.PENDING),
        Task(id=3, title="High Priority Task", priority=TaskPriority.HIGH, state=TaskState.PENDING),
        Task(id=4, title="Critical Priority Task", priority=TaskPriority.CRITICAL, state=TaskState.PENDING),
        Task(id=5, title="Another Low Priority Task", priority=TaskPriority.LOW, state=TaskState.PENDING),
    ]
    for task in tasks:
        queue.add_task(task)

    # R2: Display all tasks ordered by priority and creation time using queue.get_sorted_tasks().
    sorted_tasks = queue.get_sorted_tasks()
    print("Sorted Tasks:")
    for task in sorted_tasks:
        print(f"ID: {task.id}, Title: {task.title}, Priority: {task.priority.name}, State: {task.state.name}")

    # R3: Process each task using queue.process_next_task() until no pending tasks remain, printing the state transitions.
    print("\nProcessing Tasks:")
    while True:
        processed_task = queue.process_next_task()
        if processed_task is None:
            break
        print(f"Processed Task ID: {processed_task.id}, New State: {processed_task.state.name}")

    # R4: Persist the queue to JSON using queue.save_to_json() and print summary statistics using queue.get_summary_statistics().
    queue.save_to_json()
    summary_stats = queue.get_summary_statistics()
    print("\nSummary Statistics:")
    print(json.dumps(summary_stats, indent=4))

if __name__ == '__main__':
    main()
