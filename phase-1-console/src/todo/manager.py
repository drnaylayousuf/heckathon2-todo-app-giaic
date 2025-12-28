"""TaskManager class provides core business logic for the Todo application."""

from typing import List, Optional
from .models import Task
from datetime import datetime


class TaskManager:
    """Manages the collection of tasks with CRUD operations and in-memory storage."""

    def __init__(self):
        """Initialize the TaskManager with an empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id = 1

    def get_next_id(self) -> int:
        """Get the next available ID for a new task."""
        return self._next_id

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks in the collection."""
        return self._tasks.copy()  # Return a copy to prevent external modification

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and add a new task to the collection.

        Args:
            title: Required string (1-200 characters)
            description: Optional string (max 1000 characters)

        Returns:
            Task object with auto-generated ID and timestamp

        Raises:
            ValueError: If title is invalid
        """
        # Validate inputs
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or whitespace-only")

        if len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        # Create new task with auto-generated ID
        task = Task(id=self._next_id, title=title, description=description, completed=False)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Task:
        """Retrieve a specific task by its ID.

        Args:
            task_id: Integer ID of the task

        Returns:
            Task object matching the ID

        Raises:
            KeyError: If task ID not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise KeyError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """Update properties of an existing task.

        Args:
            task_id: Integer ID of the task to update
            title: Optional new title (if provided, must be 1-200 characters)
            description: Optional new description (if provided, max 1000 characters)

        Returns:
            Updated Task object

        Raises:
            KeyError: If task ID not found
            ValueError: If provided title is invalid
        """
        task = self.get_task_by_id(task_id)

        # Update title if provided
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty or whitespace-only")

            if len(title) < 1 or len(title) > 200:
                raise ValueError("Title must be between 1 and 200 characters")
            task.title = title

        # Update description if provided
        if description is not None:
            if len(description) > 1000:
                raise ValueError("Description must be 1000 characters or less")
            task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the collection.

        Args:
            task_id: Integer ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_task_complete(self, task_id: int) -> Task:
        """Mark a task as completed.

        Args:
            task_id: Integer ID of the task to update

        Returns:
            Updated Task object with completed=True

        Raises:
            KeyError: If task ID not found
        """
        task = self.get_task_by_id(task_id)
        task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: Integer ID of the task to update

        Returns:
            Updated Task object with completed=False

        Raises:
            KeyError: If task ID not found
        """
        task = self.get_task_by_id(task_id)
        task.completed = False
        return task