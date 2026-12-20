from datetime import datetime

if __package__:
    from .validation import (
        validate_due_date,
        validate_task_description,
        validate_task_title,
    )
else:
    from validation import (
        validate_due_date,
        validate_task_description,
        validate_task_title,
    )

tasks = []


def add_task(title, description, due_date):
    """Validate inputs and add a new task dictionary to the tasks list."""
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(error)
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": (
            due_date.strftime("%Y-%m-%d")
            if isinstance(due_date, datetime)
            else due_date.strip()
        ),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True


def mark_task_as_complete(index, tasks=tasks):
    """Mark a task as completed by its 0-based index."""
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Invalid task index.")
        return False
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=tasks):
    """Display all tasks that have not been completed yet."""
    pending_tasks = [task for task in tasks if not task["completed"]]
    if len(pending_tasks) == 0:
        print("No pending tasks.")
        return pending_tasks
    print("\n---Pending tasks---")
    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(
                f"{index + 1}. {task['title']} | {task['description']} "
                f"(Due: {task['due_date']})"
            )
    return pending_tasks


def calculate_progress(tasks=tasks):
    """Calculate and return the percentage of completed tasks."""
    if len(tasks) == 0:
        return 0
    completed_count = sum(1 for task in tasks if task["completed"])
    return (completed_count / len(tasks)) * 100
