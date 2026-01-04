"""
TodoItem model representing a single task with attributes: unique identifier, description, and completion status.
"""

class TodoItem:
    def __init__(self, id: int, description: str, completed: bool = False):
        """
        Initialize a TodoItem instance.

        Args:
            id (int): Unique identifier for the todo item
            description (str): Description of the todo task
            completed (bool): Status indicating completion, default is False
        """
        if not isinstance(id, int) or id < 0:
            raise ValueError("ID must be a non-negative integer")

        if not description or not isinstance(description, str):
            raise ValueError("Description must be a non-empty string")

        if len(description) > 500:
            raise ValueError("Description must be 500 characters or less")

        if not isinstance(completed, bool):
            raise ValueError("Completed must be a boolean value")

        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self):
        """Return a string representation of the TodoItem."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.description}"

    def __repr__(self):
        """Return a detailed string representation of the TodoItem."""
        return f"TodoItem(id={self.id}, description='{self.description}', completed={self.completed})"

    def to_dict(self):
        """Convert the TodoItem to a dictionary."""
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        """Create a TodoItem from a dictionary."""
        return cls(
            id=data["id"],
            description=data["description"],
            completed=data.get("completed", False)
        )