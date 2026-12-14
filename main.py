# Import functions from task_manager.task_utils package
from task_utils import (
    tasks,
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
)

# Define the main function
def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        try:
            choice = input("Enter your choice (1-5): ").strip()
        except EOFError:
            print("Exiting the program...")
            break

        if choice == "1":
            try:
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                due_date = input("Enter due date (YYYY-MM-DD): ")
            except EOFError:
                print("Exiting the program...")
                break
            add_task(title, description, due_date)
            
        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks available to mark as complete.")
                continue
            print("\n---Pending tasks---")
            for i, task in enumerate(tasks):
                status = "Done" if task["completed"] else "Pending"
                print(f"{i + 1}. [{status}] {task['title']} | {task['description']} (Due: {task['due_date']})")
            try:
                user_input = input("Enter the task number to mark as complete: ").strip()
            except EOFError:
                print("Exiting the program...")
                break
            if user_input.isdigit():
                mark_task_as_complete(int(user_input) - 1)
            else:
                print("Invalid input. Please enter a valid task number.")
                continue
             
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress:.2f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()
