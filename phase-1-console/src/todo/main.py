"""Main entry point for the todo application."""

import sys
from .manager import TaskManager
from .ui import (
    display_tasks,
    get_task_input,
    get_task_id,
    get_task_update_info,
    confirm_action,
    display_menu,
    get_menu_choice,
)


def main():
    """Main application loop."""
    task_manager = TaskManager()
    print("Welcome to the Todo Application!")

    try:
        while True:
            display_menu()
            choice = get_menu_choice()

            if choice == 1:
                # View all tasks
                tasks = task_manager.get_all_tasks()
                display_tasks(tasks)

            elif choice == 2:
                # Add a new task
                try:
                    title, description = get_task_input()
                    task = task_manager.add_task(title, description)
                    print(f"Task '{task.title}' added successfully with ID {task.id}!")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == 3:
                # Update an existing task
                try:
                    task_id = get_task_id("Enter task ID to update: ")
                    task = task_manager.get_task_by_id(task_id)
                    print(f"Current task: {task.title}")
                    title, description = get_task_update_info()

                    updated_task = task_manager.update_task(task_id, title, description)
                    print(f"Task ID {updated_task.id} updated successfully!")
                except KeyError as e:
                    print(f"Error: {e}")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == 4:
                # Delete a task
                task_id = get_task_id("Enter task ID to delete: ")
                try:
                    task_manager.get_task_by_id(task_id)  # Check if task exists
                    if confirm_action("Are you sure you want to delete this task? (y/N): "):
                        if task_manager.delete_task(task_id):
                            print(f"Task ID {task_id} deleted successfully!")
                        else:
                            print(f"Task ID {task_id} not found.")
                    else:
                        print("Task deletion cancelled.")
                except KeyError:
                    print(f"Task ID {task_id} not found.")

            elif choice == 5:
                # Mark task as complete
                try:
                    task_id = get_task_id("Enter task ID to mark as complete: ")
                    task = task_manager.mark_task_complete(task_id)
                    print(f"Task ID {task.id} marked as complete!")
                except KeyError as e:
                    print(f"Error: {e}")

            elif choice == 6:
                # Mark task as incomplete
                try:
                    task_id = get_task_id("Enter task ID to mark as incomplete: ")
                    task = task_manager.mark_task_incomplete(task_id)
                    print(f"Task ID {task.id} marked as incomplete!")
                except KeyError as e:
                    print(f"Error: {e}")

            elif choice == 7:
                # Exit
                print("Warning: All data is stored in memory and will be lost when the application exits.")
                if confirm_action("Are you sure you want to exit? (y/N): "):
                    print("Thank you for using the Todo Application!")
                    break
                else:
                    print("Exit cancelled.")

            input("\nPress Enter to continue...")

    except KeyboardInterrupt:
        print("\n\nWarning: All data is stored in memory and will be lost when the application exits.")
        print("Application interrupted by user. Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()