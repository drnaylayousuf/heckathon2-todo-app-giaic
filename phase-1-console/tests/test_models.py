"""Unit tests for Task model."""

import pytest
from datetime import datetime
from src.todo.models import Task


class TestTaskModel:
    """Test cases for the Task data model."""

    def test_task_creation_with_required_fields(self):
        """Test creating a task with required fields only."""
        task = Task(id=1, title="Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields."""
        now = datetime.now()
        task = Task(id=1, title="Test task", description="Test description",
                   completed=True, created_at=now)

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.completed is True
        assert task.created_at == now

    def test_task_auto_timestamp(self):
        """Test that created_at is automatically set when not provided."""
        before = datetime.now()
        task = Task(id=1, title="Test task")
        after = datetime.now()

        assert before <= task.created_at <= after

    def test_validate_valid_title(self):
        """Test validation with a valid title."""
        task = Task(id=1, title="Valid title")
        task.validate()  # Should not raise an exception

    def test_validate_empty_title(self):
        """Test validation with an empty title."""
        task = Task(id=1, title="")

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            task.validate()

    def test_validate_whitespace_only_title(self):
        """Test validation with a whitespace-only title."""
        task = Task(id=1, title="   ")

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            task.validate()

    def test_validate_short_title(self):
        """Test validation with a title that's too short."""
        task = Task(id=1, title="")  # This will fail validation

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            task.validate()

    def test_validate_long_title(self):
        """Test validation with a title that's too long."""
        long_title = "x" * 201
        task = Task(id=1, title=long_title)

        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            task.validate()

    def test_validate_valid_description_length(self):
        """Test validation with a valid description length."""
        description = "x" * 1000
        task = Task(id=1, title="Test", description=description)
        task.validate()  # Should not raise an exception

    def test_validate_long_description(self):
        """Test validation with a description that's too long."""
        description = "x" * 1001
        task = Task(id=1, title="Test", description=description)

        with pytest.raises(ValueError, match="Description must be 1000 characters or less"):
            task.validate()