"""
TodoManager class for managing todo items in memory.
Handles CRUD operations and maintains the todo list.
"""
from typing import List, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.todo_item import TodoItem


class TodoManager:
    def __init__(self):
        """
        Initialize a TodoManager instance with an empty todo list and next_id counter.
        """
        self.todo_list: List[TodoItem] = []
        self.next_id = 1

    def add_todo(self, description: str) -> TodoItem:
        """
        Add a new todo item to the list.

        Args:
            description (str): Description of the todo task

        Returns:
            TodoItem: The newly created TodoItem instance

        Raises:
            ValueError: If description is empty or exceeds 500 characters
        """
        if not description or not isinstance(description, str):
            raise ValueError("Description must be a non-empty string")

        if len(description) > 500:
            raise ValueError("Description must be 500 characters or less")

        # Create new TodoItem with unique ID and default incomplete status
        new_todo = TodoItem(id=self.next_id, description=description, completed=False)

        # Add to the list
        self.todo_list.append(new_todo)

        # Increment next_id for the next item
        self.next_id += 1

        return new_todo

    def get_all_todos(self) -> List[TodoItem]:
        """
        Get all todo items in the list.

        Returns:
            List[TodoItem]: List of all TodoItem instances
        """
        return self.todo_list

    def mark_complete(self, todo_id: int) -> TodoItem:
        """
        Mark a todo item as complete.

        Args:
            todo_id (int): ID of the todo item to mark complete

        Returns:
            TodoItem: The updated TodoItem instance

        Raises:
            ValueError: If todo_id does not exist in the list
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer")

        for todo in self.todo_list:
            if todo.id == todo_id:
                todo.completed = True
                return todo

        raise ValueError(f"Todo with ID {todo_id} does not exist")

    def update_todo(self, todo_id: int, new_description: str) -> TodoItem:
        """
        Update the description of an existing todo item.

        Args:
            todo_id (int): ID of the todo item to update
            new_description (str): New description for the todo item

        Returns:
            TodoItem: The updated TodoItem instance

        Raises:
            ValueError: If todo_id does not exist or new_description is invalid
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer")

        if not new_description or not isinstance(new_description, str):
            raise ValueError("Description must be a non-empty string")

        if len(new_description) > 500:
            raise ValueError("Description must be 500 characters or less")

        for todo in self.todo_list:
            if todo.id == todo_id:
                todo.description = new_description
                return todo

        raise ValueError(f"Todo with ID {todo_id} does not exist")

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item from the list.

        Args:
            todo_id (int): ID of the todo item to delete

        Returns:
            bool: True if the item was successfully deleted, False otherwise

        Raises:
            ValueError: If todo_id does not exist in the list
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer")

        for i, todo in enumerate(self.todo_list):
            if todo.id == todo_id:
                del self.todo_list[i]
                return True

        raise ValueError(f"Todo with ID {todo_id} does not exist")

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item by its ID.

        Args:
            todo_id (int): ID of the todo item to retrieve

        Returns:
            Optional[TodoItem]: The TodoItem if found, None otherwise
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer")

        for todo in self.todo_list:
            if todo.id == todo_id:
                return todo

        return None