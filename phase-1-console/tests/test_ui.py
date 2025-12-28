"""Unit tests for UI functions."""

import pytest
from io import StringIO
from unittest.mock import patch
from src.todo.ui import (
    display_tasks,
    get_task_input,
    get_task_id,
    get_task_update_info,
    confirm_action,
    display_menu,
    get_menu_choice,
)
from src.todo.models import Task
from datetime import datetime


class TestUIFunctions:
    """Test cases for UI functions."""

    def test_display_tasks_empty_list(self):
        """Test displaying an empty task list."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            display_tasks([])
            output = fake_out.getvalue()
            assert "No tasks found." in output

    def test_display_tasks_with_tasks(self):
        """Test displaying tasks with a list of tasks."""
        # Create test tasks
        now = datetime.now()
        task1 = Task(id=1, title="Task 1", completed=False, created_at=now)
        task2 = Task(id=2, title="Task 2", completed=True, created_at=now)
        tasks = [task1, task2]

        with patch('sys.stdout', new=StringIO()) as fake_out:
            display_tasks(tasks)
            output = fake_out.getvalue()
            assert "Task 1" in output
            assert "Task 2" in output
            assert "○ Pending" in output  # for task1
            assert "✓ Done" in output    # for task2

    def test_get_task_id_valid_input(self):
        """Test getting a valid task ID."""
        with patch('builtins.input', return_value='5'):
            result = get_task_id()
            assert result == 5

    def test_get_task_id_invalid_input_retry(self):
        """Test that invalid input prompts for retry."""
        with patch('builtins.input', side_effect=['invalid', '5']):
            result = get_task_id()
            assert result == 5

    def test_get_task_id_negative_retry(self):
        """Test that negative input prompts for retry."""
        with patch('builtins.input', side_effect=['-1', '5']):
            result = get_task_id()
            assert result == 5

    def test_confirm_action_positive(self):
        """Test confirmation with positive response."""
        with patch('builtins.input', return_value='y'):
            result = confirm_action()
            assert result is True

        with patch('builtins.input', return_value='yes'):
            result = confirm_action()
            assert result is True

    def test_confirm_action_negative(self):
        """Test confirmation with negative response."""
        with patch('builtins.input', return_value='n'):
            result = confirm_action()
            assert result is False

        with patch('builtins.input', return_value='no'):
            result = confirm_action()
            assert result is False

    def test_display_menu_outputs_correctly(self):
        """Test that the menu displays the correct options."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            display_menu()
            output = fake_out.getvalue()
            assert "View all tasks" in output
            assert "Add a new task" in output
            assert "Exit" in output
            assert "7." in output

    def test_get_menu_choice_valid_input(self):
        """Test getting a valid menu choice."""
        with patch('builtins.input', return_value='3'):
            result = get_menu_choice()
            assert result == 3

    def test_get_menu_choice_invalid_input_retry(self):
        """Test that invalid input prompts for retry."""
        with patch('builtins.input', side_effect=['invalid', '3']):
            result = get_menu_choice()
            assert result == 3

    def test_get_menu_choice_out_of_range_retry(self):
        """Test that out of range input prompts for retry."""
        with patch('builtins.input', side_effect=['0', '8', '3']):
            result = get_menu_choice()
            assert result == 3

    def test_get_task_update_info_partial_update(self):
        """Test getting task update info with partial input."""
        with patch('builtins.input', side_effect=['New Title', '']):
            title, description = get_task_update_info()
            assert title == "New Title"
            assert description is None  # Should be None when empty

        with patch('builtins.input', side_effect=['', 'New Description']):
            title, description = get_task_update_info()
            assert title is None  # Should be None when empty
            assert description == "New Description"

    def test_get_task_update_info_both_empty(self):
        """Test getting task update info with both inputs empty."""
        with patch('builtins.input', side_effect=['', '']):
            title, description = get_task_update_info()
            assert title is None
            assert description is None

    def test_get_task_update_info_both_filled(self):
        """Test getting task update info with both inputs filled."""
        with patch('builtins.input', side_effect=['New Title', 'New Description']):
            title, description = get_task_update_info()
            assert title == "New Title"
            assert description == "New Description"


# Integration tests for the complete application workflow
class TestIntegration:
    """Integration tests for UI components working together."""

    def test_complete_add_task_flow(self):
        """Test the complete flow for adding a task via UI functions."""
        # Mock user inputs for adding a task
        with patch('builtins.input', side_effect=['New Task Title', 'Task Description']):
            title, description = get_task_input()
            assert title == 'New Task Title'
            assert description == 'Task Description'

    def test_complete_update_task_flow(self):
        """Test the complete flow for updating a task via UI functions."""
        # Mock user inputs for updating a task
        with patch('builtins.input', side_effect=['Updated Title', 'Updated Description']):
            title, description = get_task_update_info()
            assert title == 'Updated Title'
            assert description == 'Updated Description'

    def test_complete_delete_confirmation_flow(self):
        """Test the complete flow for confirming a deletion."""
        with patch('builtins.input', return_value='y'):
            confirmed = confirm_action()
            assert confirmed is True

        with patch('builtins.input', return_value='n'):
            confirmed = confirm_action()
            assert confirmed is False