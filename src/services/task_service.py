from datetime import datetime
from typing import List, Dict, Optional
from src.models.task import Task


class TaskService:
    """
    Service class for managing tasks with in-memory storage
    """

    def __init__(self):
        """Initialize the task service with an empty storage"""
        self._tasks = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = None) -> int:
        """
        Creates a new task with the given title and optional description

        Args:
            title: Required string (1-200 characters)
            description: Optional string

        Returns:
            Integer ID of the created task

        Raises:
            ValueError: If title validation fails
        """
        if not title or len(title.strip()) == 0:
            raise ValueError("Title cannot be empty")

        if len(title) > 200:
            raise ValueError("Title must be 200 characters or less")

        task_id = self._next_id
        task = Task(task_id, title.strip(), description)
        self._tasks[task_id] = task
        self._next_id += 1

        return task_id

    def get_all_tasks(self) -> List[Dict]:
        """
        Retrieves all tasks from storage

        Returns:
            List of task dictionaries with all fields
        """
        tasks_list = []
        for task_id in sorted(self._tasks.keys()):
            tasks_list.append(self._tasks[task_id].to_dict())
        return tasks_list

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates an existing task's title or description

        Args:
            task_id: Integer ID of the task to update
            title: Optional new title (if provided, must be valid)
            description: Optional new description

        Returns:
            True if update successful, False if task not found
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]

        if title is not None:
            if not title or len(title.strip()) == 0:
                raise ValueError("Title cannot be empty")

            if len(title) > 200:
                raise ValueError("Title must be 200 characters or less")

            task.title = title.strip()

        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task from storage

        Args:
            task_id: Integer ID of the task to delete

        Returns:
            True if deletion successful, False if task not found
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggles the completion status of a task

        Args:
            task_id: Integer ID of the task to toggle

        Returns:
            True if toggle successful, False if task not found
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        task.completed = not task.completed
        return True

    def get_task_by_id(self, task_id: int) -> Optional[Dict]:
        """
        Retrieves a specific task by its ID

        Args:
            task_id: Integer ID of the task to retrieve

        Returns:
            Task dictionary if found, None if not found
        """
        if task_id not in self._tasks:
            return None

        return self._tasks[task_id].to_dict()