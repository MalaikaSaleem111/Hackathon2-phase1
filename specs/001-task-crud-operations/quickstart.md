# Quickstart Guide for Task CRUD Operations

## Prerequisites
- Python 3.13 or higher
- uv package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using uv:
   ```bash
   uv venv
   uv pip install -r requirements.txt
   ```

## Running the Application
1. Execute the main CLI application:
   ```bash
   python src/cli/main.py
   ```
2. The application will present a menu with options to:
   - Add a new task
   - View all tasks
   - Update an existing task
   - Delete a task
   - Mark a task as complete/incomplete

## Basic Usage
1. **Add Task**: Select option 1, enter a title (and optional description)
2. **View Tasks**: Select option 2 to see all tasks with their status
3. **Update Task**: Select option 3, enter task ID and new details
4. **Delete Task**: Select option 4, enter task ID to remove
5. **Toggle Status**: Select option 5, enter task ID to flip completion status

## Exiting the Application
Press Ctrl+C or select the exit option from the menu.