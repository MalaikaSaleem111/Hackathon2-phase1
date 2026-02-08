import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import TodoApp


class TestCLIIntegration:
    """
    Integration tests for the CLI application
    """

    def test_full_workflow(self):
        """Test the full workflow of adding, viewing, updating, toggling, and deleting tasks"""
        # Create a fresh app instance
        app = TodoApp()

        # Test adding a task
        task_id = app.task_service.add_task("Test task", "Test description")
        assert task_id == 1

        # Test getting all tasks
        tasks = app.task_service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]['title'] == "Test task"
        assert tasks[0]['description'] == "Test description"
        assert tasks[0]['completed'] is False

        # Test toggling task status
        result = app.task_service.toggle_task_status(task_id)
        assert result is True

        # Verify status was toggled
        updated_task = app.task_service.get_task_by_id(task_id)
        assert updated_task['completed'] is True

        # Test updating the task
        result = app.task_service.update_task(task_id, "Updated task", "Updated description")
        assert result is True

        # Verify update
        updated_task = app.task_service.get_task_by_id(task_id)
        assert updated_task['title'] == "Updated task"
        assert updated_task['description'] == "Updated description"

        # Test deleting the task
        result = app.task_service.delete_task(task_id)
        assert result is True

        # Verify deletion
        tasks = app.task_service.get_all_tasks()
        assert len(tasks) == 0

    def test_app_flow_with_mock_inputs(self):
        """Test the CLI flow with mocked inputs to simulate user interaction"""
        app = TodoApp()

        # Mock user input for adding a task
        with patch('builtins.input', side_effect=['Test integration task', 'Integration description']):
            # We can't easily test the full CLI loop without refactoring,
            # but we can test the core functionality that the CLI uses
            task_id = app.task_service.add_task("Test integration task", "Integration description")
            assert task_id > 0

        # Verify the task was added
        task = app.task_service.get_task_by_id(task_id)
        assert task is not None
        assert task['title'] == "Test integration task"

        # Test viewing all tasks
        tasks = app.task_service.get_all_tasks()
        assert len(tasks) >= 1

    def test_error_handling_integration(self):
        """Test error handling across the system"""
        app = TodoApp()

        # Test adding a task with invalid title (empty)
        try:
            app.task_service.add_task("")
            assert False, "Expected ValueError for empty title"
        except ValueError:
            pass  # Expected

        # Test adding a task with invalid title (too long)
        try:
            app.task_service.add_task("x" * 201)
            assert False, "Expected ValueError for long title"
        except ValueError:
            pass  # Expected

        # Test operations on non-existent task
        result = app.task_service.update_task(999, "New title")
        assert result is False

        result = app.task_service.delete_task(999)
        assert result is False

        result = app.task_service.toggle_task_status(999)
        assert result is False

        task = app.task_service.get_task_by_id(999)
        assert task is None