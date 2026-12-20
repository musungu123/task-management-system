# Task Management System

A simple command-line task manager written in Python. Add tasks with descriptions and due dates, mark tasks as complete, view pending tasks, and check overall completion progress.

## Requirements

- Python 3
- No third-party packages

## Run

From the project directory, start the program with:

```bash
python3 main.py
```

Choose an option from the menu:

1. **Add Task** — enter a title, description, and due date in `YYYY-MM-DD` format.
2. **Mark Task as Complete** — select a task by its displayed number.
3. **View Pending Tasks** — display tasks that are not complete.
4. **View Progress** — display the percentage of tasks marked complete.
5. **Exit** — close the program.

Task titles and descriptions must not be empty, and due dates must be valid calendar dates. Tasks are kept in memory while the program is running and are not saved after it exits.

## Project structure

```text
main.py                  # Command-line menu
task_manager/
  __init__.py
  task_utils.py          # Task operations and progress calculation
  validation.py          # Task input validation
task_utils.py            # Root-level compatibility imports
validation.py            # Root-level compatibility imports
```
