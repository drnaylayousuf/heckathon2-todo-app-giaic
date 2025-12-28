"""Unit tests for TaskManager class."""

import pytest
from datetime import datetime
from src.todo.manager import TaskManager
from src.todo.models import Task


class TestTaskManager:
    """Test cases for the TaskManager class."""

    def test_get_next_id_initial_value(self):
        """Test that get_next_id returns 1 for a new TaskManager."""
        manager = TaskManager()
        assert manager.get_next_id() == 1

    def test_get_all_tasks_empty_initially(self):
        """Test that get_all_tasks returns an empty list initially."""
        manager = TaskManager()
        tasks = manager.get_all_tasks()
        assert tasks == []
        assert len(tasks) == 0

    def test_add_task_valid_input(self):
        """Test adding a task with valid input."""
        manager = TaskManager()
        task = manager.add_task("Test task", "Test description")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

        # Verify task is in the manager
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == 1

    def test_add_task_without_description(self):
        """Test adding a task without description (uses default)."""
        manager = TaskManager()
        task = manager.add_task("Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.completed is False

    def test_add_task_with_long_title_raises_error(self):
        """Test that adding a task with a title longer than 200 chars raises ValueError."""
        manager = TaskManager()
        long_title = "x" * 201

        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            manager.add_task(long_title)

    def test_add_task_with_empty_title_raises_error(self):
        """Test that adding a task with an empty title raises ValueError."""
        manager = TaskManager()

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            manager.add_task("")

    def test_add_task_with_whitespace_only_title_raises_error(self):
        """Test that adding a task with a whitespace-only title raises ValueError."""
        manager = TaskManager()

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            manager.add_task("   ")

    def test_add_task_with_long_description_raises_error(self):
        """Test that adding a task with a description longer than 1000 chars raises ValueError."""
        manager = TaskManager()
        long_description = "x" * 1001

        with pytest.raises(ValueError, match="Description must be 1000 characters or less"):
            manager.add_task("Test task", long_description)

    def test_add_task_generates_sequential_ids(self):
        """Test that add_task generates sequential IDs."""
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert manager.get_next_id() == 4

    def test_get_task_by_id_found(self):
        """Test getting a task by its ID when it exists."""
        manager = TaskManager()
        added_task = manager.add_task("Test task")

        retrieved_task = manager.get_task_by_id(added_task.id)

        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.description == added_task.description

    def test_get_task_by_id_not_found_raises_error(self):
        """Test that getting a task by non-existent ID raises KeyError."""
        manager = TaskManager()

        with pytest.raises(KeyError, match="Task with ID 1 not found"):
            manager.get_task_by_id(1)

    def test_update_task_valid_changes(self):
        """Test updating a task with valid changes."""
        manager = TaskManager()
        task = manager.add_task("Original title", "Original description")

        updated_task = manager.update_task(task.id, "New title", "New description")

        assert updated_task.id == task.id
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"
        assert updated_task.completed == task.completed  # Should remain unchanged

        # Verify the changes are reflected when retrieving again
        retrieved_task = manager.get_task_by_id(task.id)
        assert retrieved_task.title == "New title"
        assert retrieved_task.description == "New description"

    def test_update_task_partial_changes(self):
        """Test updating only title or description."""
        manager = TaskManager()
        task = manager.add_task("Original title", "Original description")

        # Update only title
        updated_task = manager.update_task(task.id, title="New title")
        assert updated_task.title == "New title"
        assert updated_task.description == "Original description"

        # Update only description
        updated_task2 = manager.update_task(task.id, description="New description")
        assert updated_task2.title == "New title"  # Should remain the updated title
        assert updated_task2.description == "New description"

    def test_update_task_invalid_title_raises_error(self):
        """Test that updating a task with invalid title raises ValueError."""
        manager = TaskManager()
        task = manager.add_task("Original title")

        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            manager.update_task(task.id, title="x" * 201)

    def test_update_task_non_existent_id_raises_error(self):
        """Test that updating a non-existent task raises KeyError."""
        manager = TaskManager()

        with pytest.raises(KeyError, match="Task with ID 1 not found"):
            manager.update_task(1, "New title")

    def test_delete_task_exists(self):
        """Test deleting a task that exists."""
        manager = TaskManager()
        task = manager.add_task("Test task")

        result = manager.delete_task(task.id)

        assert result is True
        assert len(manager.get_all_tasks()) == 0

        # Verify the task is no longer retrievable
        with pytest.raises(KeyError):
            manager.get_task_by_id(task.id)

    def test_delete_task_not_exists(self):
        """Test deleting a task that doesn't exist."""
        manager = TaskManager()

        result = manager.delete_task(1)

        assert result is False
        assert len(manager.get_all_tasks()) == 0

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        manager = TaskManager()
        task = manager.add_task("Test task")

        assert task.completed is False

        completed_task = manager.mark_task_complete(task.id)

        assert completed_task.completed is True
        assert completed_task.id == task.id

        # Verify the change is reflected when retrieving again
        retrieved_task = manager.get_task_by_id(task.id)
        assert retrieved_task.completed is True

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        manager = TaskManager()
        task = manager.add_task("Test task")
        # First mark as complete
        manager.mark_task_complete(task.id)

        assert manager.get_task_by_id(task.id).completed is True

        incomplete_task = manager.mark_task_incomplete(task.id)

        assert incomplete_task.completed is False
        assert incomplete_task.id == task.id

        # Verify the change is reflected when retrieving again
        retrieved_task = manager.get_task_by_id(task.id)
        assert retrieved_task.completed is False

    def test_mark_task_complete_non_existent_raises_error(self):
        """Test that marking a non-existent task complete raises KeyError."""
        manager = TaskManager()

        with pytest.raises(KeyError, match="Task with ID 1 not found"):
            manager.mark_task_complete(1)

    def test_mark_task_incomplete_non_existent_raises_error(self):
        """Test that marking a non-existent task incomplete raises KeyError."""
        manager = TaskManager()

        with pytest.raises(KeyError, match="Task with ID 1 not found"):
            manager.mark_task_incomplete(1)

    def test_multiple_tasks_operations(self):
        """Test operations with multiple tasks."""
        manager = TaskManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2", "Description 2")
        task3 = manager.add_task("Task 3")

        # Verify all tasks exist
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 3

        # Update one task
        updated_task = manager.update_task(task2.id, "Updated Task 2")
        assert updated_task.title == "Updated Task 2"

        # Mark one complete
        manager.mark_task_complete(task1.id)
        assert manager.get_task_by_id(task1.id).completed is True

        # Delete one
        manager.delete_task(task3.id)
        assert len(manager.get_all_tasks()) == 2

        # Verify remaining tasks are as expected
        remaining_tasks = manager.get_all_tasks()
        task_ids = [task.id for task in remaining_tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id not in task_ids