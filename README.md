# Todo Task Manager

A simple command-line Todo application with full CRUD operations for tasks. The application provides a console interface allowing users to add, view, update, delete, and toggle completion status of tasks. All data is stored in-memory only with no persistent storage.

## Features

- **Add Tasks**: Create new tasks with a required title and optional description
- **View Tasks**: See all tasks in a clear, organized list showing titles and completion status
- **Update Tasks**: Modify existing tasks to correct mistakes or update information
- **Delete Tasks**: Remove tasks you no longer need to maintain a clean task list
- **Manage Task Completion Status**: Mark tasks as complete or incomplete to track progress
- **Handle Invalid Inputs Gracefully**: Receive clear, helpful feedback when making input errors

## Requirements

- Python 3.13 or higher
- uv package manager (optional, for virtual environment management)

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:

```bash
python src/cli/main.py
```

The application will present a menu with options to:
- Add a new task
- View all tasks
- Update an existing task
- Delete a task
- Mark a task as complete/incomplete

### Basic Usage Steps

1. **Add Task**: Select option 1, enter a title (and optional description)
2. **View Tasks**: Select option 2 to see all tasks with their status
3. **Update Task**: Select option 3, enter task ID and new details
4. **Delete Task**: Select option 4, enter task ID to remove
5. **Toggle Status**: Select option 5, enter task ID to flip completion status

## Project Structure

```
src/
├── models/
│   └── task.py          # Task entity and data model
├── services/
│   └── task_service.py  # Business logic for task operations
├── cli/
│   └── main.py          # Main CLI application entry point
└── lib/
    └── utils.py         # Utility functions

tests/
├── unit/
│   ├── test_task.py     # Unit tests for Task model
│   └── test_task_service.py  # Unit tests for task service
├── integration/
│   └── test_cli_integration.py  # Integration tests for CLI
└── contract/
    └── test_task_contract.py     # Contract tests
```

## Testing

Run the tests using pytest:

```bash
pytest
```

Or for more verbose output:

```bash
pytest -v
```

## Limitations

- Data is stored in-memory only and is lost when the application exits
- Maximum 200 characters for task titles
- Console-only interface

## License

This project is created for educational purposes as part of a hackathon challenge.