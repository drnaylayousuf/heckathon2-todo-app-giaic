"""User interface functions for the todo application."""

from typing import List, Optional
from .models import Task
from .manager import TaskManager


def display_tasks(tasks: List[Task]) -> None:
    """Display all tasks with their ID, title, status, and creation timestamp."""
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\nYour Tasks:")
    print("-" * 80)
    print(f"{'ID':<4} {'Status':<10} {'Title':<30} {'Created':<20}")
    print("-" * 80)

    for task in tasks:
        status = "✓ Done" if task.completed else "○ Pending"
        created_str = task.created_at.strftime("%Y-%m-%d %H:%M")
        title = task.title[:27] + "..." if len(task.title) > 30 else task.title
        print(f"{task.id:<4} {status:<10} {title:<30} {created_str:<20}")

    print("-" * 80)


def get_task_input() -> tuple[str, str]:
    """Get task title and description from user input."""
    title = input("Enter task title (1-200 characters): ").strip()

    description = input("Enter task description (optional, max 1000 characters, press Enter to skip): ").strip()
    if not description:
        description = ""

    return title, description


def get_task_id(prompt: str = "Enter task ID: ") -> int:
    """Get task ID from user input with validation."""
    while True:
        try:
            task_id = int(input(prompt))
            if task_id <= 0:
                print("Task ID must be a positive integer. Please try again.")
                continue
            return task_id
        except ValueError:
            print("Invalid input. Please enter a valid task ID (number).")


def get_task_update_info() -> tuple[Optional[str], Optional[str]]:
    """Get new title and description for task update from user."""
    print("Leave blank to keep current value.")

    title_input = input("Enter new title (1-200 characters, or press Enter to keep current): ").strip()
    title = title_input if title_input else None

    description_input = input("Enter new description (max 1000 characters, or press Enter to keep current): ").strip()
    description = description_input if description_input else None

    return title, description


def confirm_action(prompt: str = "Are you sure? (y/N): ") -> bool:
    """Get confirmation from user for destructive actions."""
    response = input(prompt).strip().lower()
    return response in ['y', 'yes', 'ye', 'yep']


def display_menu() -> None:
    """Display the main menu options."""
    print("\nTodo Application")
    print("=" * 16)
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Update an existing task")
    print("4. Delete a task")
    print("5. Mark task as complete")
    print("6. Mark task as incomplete")
    print("7. Exit")
    print()


def get_menu_choice() -> int:
    """Get and validate menu choice from user."""
    while True:
        try:
            choice = int(input("Choose an option (1-7): "))
            if 1 <= choice <= 7:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 7.")