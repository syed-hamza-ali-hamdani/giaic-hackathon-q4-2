"""
Command-line interface for the todo application.
Handles user input and output.
"""
from typing import Optional
import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from todo_manager import TodoManager


class TodoCLI:
    def __init__(self, todo_manager: TodoManager):
        """
        Initialize the CLI interface with a TodoManager instance.

        Args:
            todo_manager (TodoManager): The TodoManager to interact with
        """
        self.todo_manager = todo_manager

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*50)
        print("TODO APPLICATION - MAIN MENU")
        print("="*50)
        print("1. Add new todo")
        print("2. View all todos")
        print("3. Mark todo as complete")
        print("4. Update todo description")
        print("5. Delete todo")
        print("6. Exit")
        print("="*50)

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            str: The user's choice
        """
        try:
            choice = input("Enter your choice (1-6): ").strip().lower()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nExiting application...")
            return "6"

    def handle_add_todo(self):
        """Handle the add todo functionality."""
        try:
            description = input("Enter todo description: ").strip()
            if not description:
                print("Error: Description cannot be empty.")
                return

            new_todo = self.todo_manager.add_todo(description)
            print(f"✓ Successfully added todo: '{new_todo.description}' with ID {new_todo.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_todos(self):
        """Handle the view todos functionality."""
        todos = self.todo_manager.get_all_todos()

        if not todos:
            print("\nYour todo list is empty.")
            return

        print(f"\nYour Todo List ({len(todos)} items):")
        print("-" * 50)
        for todo in todos:
            status = "✓ Completed" if todo.completed else "○ Pending"
            print(f"{todo.id}. [{status}] {todo.description}")
        print("-" * 50)

    def handle_mark_complete(self):
        """Handle the mark complete functionality."""
        if not self.todo_manager.get_all_todos():
            print("Your todo list is empty. Nothing to mark as complete.")
            return

        try:
            todo_id_str = input("Enter the ID of the todo to mark as complete: ").strip()
            if not todo_id_str:
                print("Error: Please enter a valid ID.")
                return

            todo_id = int(todo_id_str)
            updated_todo = self.todo_manager.mark_complete(todo_id)
            print(f"✓ Successfully marked todo '{updated_todo.description}' as complete")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: Invalid ID format. Please enter a number.")

    def handle_update_todo(self):
        """Handle the update todo functionality."""
        if not self.todo_manager.get_all_todos():
            print("Your todo list is empty. Nothing to update.")
            return

        try:
            todo_id_str = input("Enter the ID of the todo to update: ").strip()
            if not todo_id_str:
                print("Error: Please enter a valid ID.")
                return

            todo_id = int(todo_id_str)
            current_todo = self.todo_manager.get_todo_by_id(todo_id)

            if current_todo is None:
                print(f"Error: Todo with ID {todo_id} does not exist.")
                return

            new_description = input(f"Enter new description for '{current_todo.description}': ").strip()
            if not new_description:
                print("Error: Description cannot be empty.")
                return

            updated_todo = self.todo_manager.update_todo(todo_id, new_description)
            print(f"✓ Successfully updated todo ID {updated_todo.id} to: '{updated_todo.description}'")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: Invalid ID format. Please enter a number.")

    def handle_delete_todo(self):
        """Handle the delete todo functionality."""
        if not self.todo_manager.get_all_todos():
            print("Your todo list is empty. Nothing to delete.")
            return

        try:
            todo_id_str = input("Enter the ID of the todo to delete: ").strip()
            if not todo_id_str:
                print("Error: Please enter a valid ID.")
                return

            todo_id = int(todo_id_str)
            success = self.todo_manager.delete_todo(todo_id)
            if success:
                print(f"✓ Successfully deleted todo with ID {todo_id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: Invalid ID format. Please enter a number.")

    def handle_exit(self):
        """Handle the exit functionality."""
        print("Thank you for using the Todo Application. Goodbye!")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        print("This application stores all data in memory only (no file persistence).")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice in ["1", "add"]:
                self.handle_add_todo()
            elif choice in ["2", "view"]:
                self.handle_view_todos()
            elif choice in ["3", "complete"]:
                self.handle_mark_complete()
            elif choice in ["4", "update"]:
                self.handle_update_todo()
            elif choice in ["5", "delete"]:
                self.handle_delete_todo()
            elif choice in ["6", "exit"]:
                self.handle_exit()
                break
            else:
                print("Invalid choice. Please enter a number between 1-6 or the command name.")