import pytest
from datetime import datetime
from src.models.task import Task


class TestTaskModel:
    """
    Unit tests for the Task model
    """

    def test_task_creation_with_required_fields(self):
        """Test that a Task can be created with required fields only"""
        # Arrange
        task_id = 1
        title = "Test task"

        # Act
        task = Task(task_id, title)

        # Assert
        assert task.id == task_id
        assert task.title == title
        assert task.description is None
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_optional_fields(self):
        """Test that a Task can be created with all fields"""
        # Arrange
        task_id = 1
        title = "Test task"
        description = "Test description"
        completed = True

        # Act
        task = Task(task_id, title, description, completed)

        # Assert
        assert task.id == task_id
        assert task.title == title
        assert task.description == description
        assert task.completed == completed
        assert isinstance(task.created_at, datetime)

    def test_validate_title_valid(self):
        """Test that validate_title returns True for valid titles"""
        # Arrange
        task = Task(1, "Valid title")

        # Act & Assert
        valid_titles = [
            "a",  # Minimum length
            "A" * 200,  # Maximum length
            "Normal title",
            "Title with numbers 123",
            "Title with symbols !@#$%",
            "Title with spaces and tabs\tand\nnewlines"
        ]

        for title in valid_titles:
            assert task.validate_title(title) is True

    def test_validate_title_invalid(self):
        """Test that validate_title returns False for invalid titles"""
        # Arrange
        task = Task(1, "Test title")

        # Act & Assert
        invalid_titles = [
            "",  # Empty
            " ",  # Only whitespace
            "\t",  # Only tab
            "\n",  # Only newline
            "x" * 201  # Too long (201 characters)
        ]

        for title in invalid_titles:
            assert task.validate_title(title) is False

    def test_to_dict(self):
        """Test that to_dict returns the correct dictionary representation"""
        # Arrange
        task_id = 1
        title = "Test task"
        description = "Test description"
        completed = True

        task = Task(task_id, title, description, completed)

        # Act
        task_dict = task.to_dict()

        # Assert
        assert isinstance(task_dict, dict)
        assert task_dict['id'] == task_id
        assert task_dict['title'] == title
        assert task_dict['description'] == description
        assert task_dict['completed'] == completed
        assert 'created_at' in task_dict
        assert isinstance(task_dict['created_at'], str)  # ISO format string

    def test_to_dict_with_none_description(self):
        """Test that to_dict handles None description correctly"""
        # Arrange
        task = Task(1, "Test task", None, False)

        # Act
        task_dict = task.to_dict()

        # Assert
        assert task_dict['id'] == 1
        assert task_dict['title'] == "Test task"
        assert task_dict['description'] is None
        assert task_dict['completed'] is False
        assert 'created_at' in task_dict