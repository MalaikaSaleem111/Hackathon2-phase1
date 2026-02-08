# Task API Contract

## Task Service Interface

### Methods

#### `add_task(title: str, description: str = None) -> int`
- **Description**: Creates a new task with the given title and optional description
- **Parameters**:
  - `title`: Required string (1-200 characters)
  - `description`: Optional string
- **Returns**: Integer ID of the created task
- **Side Effects**: Task is added to in-memory storage
- **Validation**: Title must not be empty and must be ≤ 200 characters
- **Errors**: Raises ValueError if title validation fails

#### `get_all_tasks() -> List[Dict]`
- **Description**: Retrieves all tasks from storage
- **Returns**: List of task dictionaries with all fields
- **Ordering**: Tasks ordered by ascending ID
- **Empty Case**: Returns empty list if no tasks exist

#### `update_task(task_id: int, title: str = None, description: str = None) -> bool`
- **Description**: Updates an existing task's title or description
- **Parameters**:
  - `task_id`: Integer ID of the task to update
  - `title`: Optional new title (if provided, must be valid)
  - `description`: Optional new description
- **Returns**: True if update successful, False if task not found
- **Validation**: If title is provided, it must be valid (not empty, ≤ 200 chars)

#### `delete_task(task_id: int) -> bool`
- **Description**: Removes a task from storage
- **Parameters**: `task_id`: Integer ID of the task to delete
- **Returns**: True if deletion successful, False if task not found
- **Side Effects**: Task is permanently removed

#### `toggle_task_status(task_id: int) -> bool`
- **Description**: Toggles the completion status of a task
- **Parameters**: `task_id`: Integer ID of the task to toggle
- **Returns**: True if toggle successful, False if task not found
- **Behavior**: If task is incomplete → marks as complete; if complete → marks as incomplete

#### `get_task_by_id(task_id: int) -> Dict or None`
- **Description**: Retrieves a specific task by its ID
- **Parameters**: `task_id`: Integer ID of the task to retrieve
- **Returns**: Task dictionary if found, None if not found