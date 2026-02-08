import sys
from src.services.task_service import TaskService
from src.lib.utils import validate_task_title, validate_task_id, sanitize_input


class TodoApp:
    """
    Main CLI application for the Todo task manager
    """

    def __init__(self):
        """Initialize the application with a task service"""
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options"""
        print("\n" + "="*40)
        print("         TODO TASK MANAGER")
        print("="*40)
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Toggle task completion status")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """Get and validate user's menu choice"""
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
                return None
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)

    def add_task(self):
        """Handle adding a new task"""
        print("\n--- Add New Task ---")

        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Title cannot be empty.")
            return

        is_valid, error_msg = validate_task_title(title)
        if not is_valid:
            print(f"Error: {error_msg}")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:  # If empty, set to None
            description = None

        try:
            task_id = self.task_service.add_task(title, description)
            print(f"Success: Task '{title}' added with ID {task_id}")
        except ValueError as e:
            print(f"Error: {str(e)}")

    def view_tasks(self):
        """Handle viewing all tasks"""
        print("\n--- All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Title':<20} {'Status':<12} {'Description'}")
        print("-" * 60)
        for task in tasks:
            status = "Completed" if task['completed'] else "Pending"
            description = task['description'] if task['description'] else ""
            print(f"{task['id']:<4} {task['title'][:18]:<20} {status:<12} {description}")

    def update_task(self):
        """Handle updating a task"""
        print("\n--- Update Task ---")

        task_id_input = input("Enter task ID to update: ").strip()
        is_valid, error_msg = validate_task_id(task_id_input)
        if not is_valid:
            print(f"Error: {error_msg}")
            return

        task_id = int(task_id_input)
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {task['title']}")
        new_title = input(f"Enter new title (leave blank to keep '{task['title']}'): ").strip()
        if new_title:  # Only update if user provided a new title
            is_valid, error_msg = validate_task_title(new_title)
            if not is_valid:
                print(f"Error: {error_msg}")
                return

        new_description = input(f"Enter new description (leave blank to keep current, currently: '{task['description'] or ''}'): ").strip()
        if not new_description:  # If empty, keep the current description or set to None
            new_description = task['description']

        try:
            success = self.task_service.update_task(
                task_id,
                new_title if new_title else None,
                new_description if new_description != task['description'] else None
            )
            if success:
                print(f"Success: Task {task_id} updated successfully.")
            else:
                print(f"Error: Failed to update task {task_id}.")
        except ValueError as e:
            print(f"Error: {str(e)}")

    def delete_task(self):
        """Handle deleting a task"""
        print("\n--- Delete Task ---")

        task_id_input = input("Enter task ID to delete: ").strip()
        is_valid, error_msg = validate_task_id(task_id_input)
        if not is_valid:
            print(f"Error: {error_msg}")
            return

        task_id = int(task_id_input)
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{task['title']}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Success: Task {task_id} deleted successfully.")
            else:
                print(f"Error: Failed to delete task {task_id}.")
        else:
            print("Deletion cancelled.")

    def toggle_task_status(self):
        """Handle toggling task completion status"""
        print("\n--- Toggle Task Status ---")

        task_id_input = input("Enter task ID to toggle: ").strip()
        is_valid, error_msg = validate_task_id(task_id_input)
        if not is_valid:
            print(f"Error: {error_msg}")
            return

        task_id = int(task_id_input)
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        success = self.task_service.toggle_task_status(task_id)
        if success:
            new_status = "completed" if not task['completed'] else "pending"
            print(f"Success: Task {task_id} marked as {new_status}.")
        else:
            print(f"Error: Failed to toggle status for task {task_id}.")

    def run(self):
        """Run the main application loop"""
        print("Welcome to the Todo Task Manager!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.toggle_task_status()
            elif choice == '6':
                print("Thank you for using the Todo Task Manager. Goodbye!")
                break

            # Pause before showing menu again
            input("\nPress Enter to continue...")


def main():
    """Entry point for the application"""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()