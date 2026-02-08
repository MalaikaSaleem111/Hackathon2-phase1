import pytest
from src.services.task_service import TaskService


class TestTaskContract:
    """
    Contract tests for the Task API as defined in the contract specification
    """

    def setup_method(self):
        """Set up a fresh task service for each test"""
        self.service = TaskService()

    def test_add_task_success(self):
        """Test that add_task creates a new task with the given title and optional description"""
        # Arrange
        title = "Test task"
        description = "Test description"

        # Act
        task_id = self.service.add_task(title, description)

        # Assert
        assert isinstance(task_id, int)
        assert task_id > 0

        # Verify the task was actually created
        created_task = self.service.get_task_by_id(task_id)
        assert created_task is not None
        assert created_task['title'] == title
        assert created_task['description'] == description
        assert created_task['completed'] is False  # Default value

    def test_add_task_without_description(self):
        """Test that add_task works when description is not provided"""
        # Arrange
        title = "Test task without description"

        # Act
        task_id = self.service.add_task(title)

        # Assert
        assert isinstance(task_id, int)
        assert task_id > 0

        # Verify the task was actually created
        created_task = self.service.get_task_by_id(task_id)
        assert created_task is not None
        assert created_task['title'] == title
        assert created_task['description'] is None
        assert created_task['completed'] is False  # Default value

    def test_add_task_empty_title_fails(self):
        """Test that add_task raises ValueError when title is empty"""
        # Arrange
        empty_titles = ["", " ", "\t", "\n"]

        # Act & Assert
        for title in empty_titles:
            with pytest.raises(ValueError, match="Title cannot be empty"):
                self.service.add_task(title)

    def test_add_task_long_title_fails(self):
        """Test that add_task raises ValueError when title exceeds 200 characters"""
        # Arrange
        long_title = "x" * 201  # 201 characters, exceeding the limit

        # Act & Assert
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            self.service.add_task(long_title)

    def test_get_all_tasks_initially_empty(self):
        """Test that get_all_tasks returns an empty list initially"""
        # Act
        tasks = self.service.get_all_tasks()

        # Assert
        assert tasks == []

    def test_get_all_tasks_after_adding_tasks(self):
        """Test that get_all_tasks returns all added tasks"""
        # Arrange
        self.service.add_task("First task", "Description 1")
        self.service.add_task("Second task", "Description 2")

        # Act
        tasks = self.service.get_all_tasks()

        # Assert
        assert len(tasks) == 2
        assert tasks[0]['title'] == "First task"
        assert tasks[1]['title'] == "Second task"
        assert tasks[0]['id'] < tasks[1]['id']  # IDs should be in ascending order

    def test_update_task_success(self):
        """Test that update_task modifies an existing task's title or description"""
        # Arrange
        task_id = self.service.add_task("Original title", "Original description")

        # Act
        result = self.service.update_task(task_id, "Updated title", "Updated description")

        # Assert
        assert result is True

        # Verify the task was actually updated
        updated_task = self.service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task['title'] == "Updated title"
        assert updated_task['description'] == "Updated description"

    def test_update_task_not_found(self):
        """Test that update_task returns False when task doesn't exist"""
        # Act
        result = self.service.update_task(999, "New title", "New description")

        # Assert
        assert result is False

    def test_delete_task_success(self):
        """Test that delete_task removes a task from storage"""
        # Arrange
        task_id = self.service.add_task("Task to delete")

        # Verify task exists before deletion
        assert self.service.get_task_by_id(task_id) is not None

        # Act
        result = self.service.delete_task(task_id)

        # Assert
        assert result is True
        assert self.service.get_task_by_id(task_id) is None

    def test_delete_task_not_found(self):
        """Test that delete_task returns False when task doesn't exist"""
        # Act
        result = self.service.delete_task(999)

        # Assert
        assert result is False

    def test_toggle_task_status_success(self):
        """Test that toggle_task_status toggles the completion status of a task"""
        # Arrange
        task_id = self.service.add_task("Task to toggle")

        # Verify initial state
        initial_task = self.service.get_task_by_id(task_id)
        assert initial_task['completed'] is False

        # Act - first toggle
        result1 = self.service.toggle_task_status(task_id)

        # Assert - first toggle
        assert result1 is True
        task_after_first_toggle = self.service.get_task_by_id(task_id)
        assert task_after_first_toggle['completed'] is True

        # Act - second toggle
        result2 = self.service.toggle_task_status(task_id)

        # Assert - second toggle
        assert result2 is True
        task_after_second_toggle = self.service.get_task_by_id(task_id)
        assert task_after_second_toggle['completed'] is False

    def test_toggle_task_status_not_found(self):
        """Test that toggle_task_status returns False when task doesn't exist"""
        # Act
        result = self.service.toggle_task_status(999)

        # Assert
        assert result is False

    def test_get_task_by_id_success(self):
        """Test that get_task_by_id retrieves a specific task by its ID"""
        # Arrange
        task_id = self.service.add_task("Test task", "Test description")

        # Act
        task = self.service.get_task_by_id(task_id)

        # Assert
        assert task is not None
        assert task['id'] == task_id
        assert task['title'] == "Test task"
        assert task['description'] == "Test description"
        assert task['completed'] is False

    def test_get_task_by_id_not_found(self):
        """Test that get_task_by_id returns None when task doesn't exist"""
        # Act
        task = self.service.get_task_by_id(999)

        # Assert
        assert task is None