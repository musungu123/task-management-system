from datetime import datetime

# Import validation functions
from validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    """Validate inputs and add a new task dictionary to the tasks list."""
    if not validate_task_title(title):
        return False
    if not validate_task_description(description):
        return False
    if not validate_due_date(due_date):
        return False
    
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strftime("%Y-%m-%d") if isinstance(due_date, datetime) else due_date.strip(),
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")
    return True

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    """Mark a task as completed by its 0-based index."""
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Invalid task index.")
        return False
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    """Display all tasks that have not been completed yet."""
    pending_tasks = [task for task in tasks if not task["completed"]]
    if len(pending_tasks) == 0:
        print("No pending tasks.")
        return pending_tasks
    print("\n---Pending tasks---")
    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{index + 1}. {task['title']} | {task['description']} (Due: {task['due_date']})")
    return pending_tasks

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """Calculate and return the percentage of completed tasks."""
    if len(tasks) == 0:
        return 0
    completed_count = 0
    for task in tasks:
        if task["completed"]:
            completed_count += 1
    progress = (completed_count / len(tasks)) * 100
    return progress