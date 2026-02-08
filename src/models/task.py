from datetime import datetime
from typing import Optional


class Task:
    """
    Task entity representing a single todo item
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Task instance

        Args:
            task_id: Unique identifier for the task
            title: Short task title (required, max 200 characters)
            description: Optional detailed description
            completed: Completion status (default: False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()

    def validate_title(self, title: str) -> bool:
        """
        Validate the task title according to business rules

        Args:
            title: The title to validate

        Returns:
            True if title is valid, False otherwise
        """
        if not title or len(title.strip()) == 0:
            return False
        if len(title) > 200:
            return False
        return True

    def to_dict(self) -> dict:
        """
        Convert the Task instance to a dictionary representation

        Returns:
            Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }