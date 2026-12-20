from datetime import datetime


def validate_task_title(title):
    """Ensure the task title is a non-empty string."""
    if not isinstance(title, str) or len(title.strip()) == 0:
        raise ValueError("Error: Task title cannot be empty.")
    return True


def validate_task_description(description):
    """Ensure the task description is a non-empty string."""
    if not isinstance(description, str) or len(description.strip()) == 0:
        raise ValueError("Error: Task description cannot be empty.")
    return True


def validate_due_date(due_date):
    """Ensure the due date is a datetime object or a valid YYYY-MM-DD string."""
    if isinstance(due_date, datetime):
        return True
    if not isinstance(due_date, str) or len(due_date.strip()) == 0:
        raise ValueError("Error: Due date must be a valid date in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError as error:
        raise ValueError(
            "Error: Due date must be a valid date in YYYY-MM-DD format."
        ) from error
    return True
