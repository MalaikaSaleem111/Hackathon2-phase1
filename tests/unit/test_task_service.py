import pytest
from src.services.task_service import TaskService


class TestTaskService:
    """
    Unit tests for the TaskService class
    """

    def setup_method(self):
        """Set up a fresh task service for each test"""
        self.service = TaskService()

    def test_add_task_success(self):
        """Test that add_task creates a new task and returns its ID"""
        # Act
        task_id = self.service.add_task("Test task", "Test description")

        # Assert
        assert isinstance(task_id, int)
        assert task_id == 1  # First task should get ID 1

        # Verify the task was actually created
        created_task = self.service.get_task_by_id(1)
        assert created_task is not None
        assert created_task['title'] == "Test task"
        assert created_task['description'] == "Test description"
        assert created_task['completed'] is False

    def test_add_task_without_description(self):
        """Test that add_task works without a description"""
        # Act
        task_id = self.service.add_task("Test task")

        # Assert
        assert isinstance(task_id, int)
        assert task_id == 1

        # Verify the task was created with None description
        created_task = self.service.get_task_by_id(1)
        assert created_task is not None
        assert created_task['title'] == "Test task"
        assert created_task['description'] is None

    def test_add_task_empty_title_raises_error(self):
        """Test that add_task raises ValueError for empty title"""
        # Act & Assert
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.add_task("")

        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.add_task(" ")

    def test_add_task_long_title_raises_error(self):
        """Test that add_task raises ValueError for titles longer than 200 chars"""
        # Act & Assert
        long_title = "x" * 201
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            self.service.add_task(long_title)

    def test_get_all_tasks_initially_empty(self):
        """Test that get_all_tasks returns an empty list initially"""
        # Act
        tasks = self.service.get_all_tasks()

        # Assert
        assert tasks == []

    def test_get_all_tasks_returns_all_tasks(self):
        """Test that get_all_tasks returns all tasks in ascending ID order"""
        # Arrange
        task_id_1 = self.service.add_task("First task")
        task_id_2 = self.service.add_task("Second task")
        task_id_3 = self.service.add_task("Third task")

        # Act
        tasks = self.service.get_all_tasks()

        # Assert
        assert len(tasks) == 3
        assert tasks[0]['id'] == task_id_1
        assert tasks[0]['title'] == "First task"
        assert tasks[1]['id'] == task_id_2
        assert tasks[1]['title'] == "Second task"
        assert tasks[2]['id'] == task_id_3
        assert tasks[2]['title'] == "Third task"

    def test_get_task_by_id_exists(self):
        """Test that get_task_by_id returns the task when it exists"""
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

    def test_get_task_by_id_not_exists(self):
        """Test that get_task_by_id returns None when task doesn't exist"""
        # Act
        task = self.service.get_task_by_id(999)

        # Assert
        assert task is None

    def test_update_task_success(self):
        """Test that update_task successfully updates task fields"""
        # Arrange
        task_id = self.service.add_task("Original title", "Original description")

        # Act
        result = self.service.update_task(task_id, "New title", "New description")

        # Assert
        assert result is True

        # Verify the task was updated
        updated_task = self.service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task['title'] == "New title"
        assert updated_task['description'] == "New description"

    def test_update_task_partial_success(self):
        """Test that update_task can update individual fields"""
        # Arrange
        task_id = self.service.add_task("Original title", "Original description")

        # Act - only update title
        result = self.service.update_task(task_id, "New title")

        # Assert
        assert result is True

        # Verify only title was updated
        updated_task = self.service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task['title'] == "New title"
        assert updated_task['description'] == "Original description"

        # Act - only update description
        result = self.service.update_task(task_id, description="New description")

        # Assert
        assert result is True

        # Verify only description was updated (title stays as new title)
        updated_task = self.service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task['title'] == "New title"
        assert updated_task['description'] == "New description"

    def test_update_task_not_found(self):
        """Test that update_task returns False when task doesn't exist"""
        # Act
        result = self.service.update_task(999, "New title")

        # Assert
        assert result is False

    def test_update_task_invalid_title_raises_error(self):
        """Test that update_task raises ValueError for invalid titles"""
        # Arrange
        task_id = self.service.add_task("Original title")

        # Act & Assert
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.update_task(task_id, "")

        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            self.service.update_task(task_id, "x" * 201)

    def test_delete_task_success(self):
        """Test that delete_task successfully removes a task"""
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
        """Test that toggle_task_status successfully toggles completion status"""
        # Arrange
        task_id = self.service.add_task("Test task")

        # Verify initial state
        initial_task = self.service.get_task_by_id(task_id)
        assert initial_task['completed'] is False

        # Act - toggle to completed
        result = self.service.toggle_task_status(task_id)

        # Assert - first toggle
        assert result is True
        task_after_toggle = self.service.get_task_by_id(task_id)
        assert task_after_toggle['completed'] is True

        # Act - toggle back to incomplete
        result = self.service.toggle_task_status(task_id)

        # Assert - second toggle
        assert result is True
        task_after_second_toggle = self.service.get_task_by_id(task_id)
        assert task_after_second_toggle['completed'] is False

    def test_toggle_task_status_not_found(self):
        """Test that toggle_task_status returns False when task doesn't exist"""
        # Act
        result = self.service.toggle_task_status(999)

        # Assert
        assert result is False