# Data Model for Task CRUD Operations

## Task Entity

### Fields
- **id**: `int` - Unique identifier for the task (auto-generated)
- **title**: `str` - Short task title (required, max 200 characters)
- **description**: `str` - Optional detailed description (nullable)
- **completed**: `bool` - Completion status (default: False)
- **created_at**: `datetime` - Creation timestamp (auto-generated)

### Validation Rules
- `title` must not be empty (length > 0)
- `title` must be at most 200 characters
- `id` must be unique within the system
- `completed` is a boolean value (True/False)
- `created_at` is set automatically on creation

### State Transitions
- **Initial State**: `completed = False` (pending)
- **Transition**: `completed = False` → `completed = True` (mark as complete)
- **Reverse Transition**: `completed = True` → `completed = False` (mark as incomplete)

## Data Relationships
- The Task entity is standalone (no relationships with other entities required)

## Storage Model
- **In-memory storage**: Dictionary with `id` as key and Task object as value
- **Auto-incrementing IDs**: Sequential integer IDs starting from 1
- **Memory management**: All data exists only in RAM and is lost on application exit