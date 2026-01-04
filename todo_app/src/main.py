"""
Main entry point for the console todo application.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from todo_manager import TodoManager
from cli.interface import TodoCLI


def main():
    """
    Main function to run the todo application.
    Initializes the TodoManager and CLI interface, then starts the application loop.
    """
    print("Starting Todo Application...")

    # Initialize the TodoManager
    todo_manager = TodoManager()

    # Initialize the CLI interface with the TodoManager
    cli = TodoCLI(todo_manager)

    # Run the application
    try:
        cli.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Goodbye!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        print("Please restart the application.")


if __name__ == "__main__":
    main()