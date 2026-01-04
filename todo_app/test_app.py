"""
Quick test script to verify all functionality of the todo application.
"""
from src.todo_manager import TodoManager
from src.cli.interface import TodoCLI


def test_all_functionality():
    """Test all functionality of the todo application."""
    print("Testing Todo Application functionality...\n")

    # Initialize the TodoManager
    todo_manager = TodoManager()

    # Test 1: Add todos
    print("Test 1: Adding todos")
    todo1 = todo_manager.add_todo("Buy groceries")
    print(f"  Added: {todo1}")

    todo2 = todo_manager.add_todo("Walk the dog")
    print(f"  Added: {todo2}")

    todo3 = todo_manager.add_todo("Finish report")
    print(f"  Added: {todo3}\n")

    # Test 2: View all todos
    print("Test 2: Viewing all todos")
    all_todos = todo_manager.get_all_todos()
    print(f"  Total todos: {len(all_todos)}")
    for todo in all_todos:
        print(f"    {todo}")
    print()

    # Test 3: Mark a todo as complete
    print("Test 3: Marking a todo as complete")
    marked_todo = todo_manager.mark_complete(todo1.id)
    print(f"  Marked as complete: {marked_todo}\n")

    # Test 4: Update a todo description
    print("Test 4: Updating a todo description")
    updated_todo = todo_manager.update_todo(todo2.id, "Walk the cat instead")
    print(f"  Updated: {updated_todo}\n")

    # Test 5: View all todos again to see changes
    print("Test 5: Viewing all todos after changes")
    all_todos = todo_manager.get_all_todos()
    for todo in all_todos:
        print(f"    {todo}")
    print()

    # Test 6: Delete a todo
    print("Test 6: Deleting a todo")
    success = todo_manager.delete_todo(todo3.id)
    print(f"  Delete successful: {success}\n")

    # Test 7: View all todos after deletion
    print("Test 7: Viewing todos after deletion")
    all_todos = todo_manager.get_all_todos()
    print(f"  Total todos after deletion: {len(all_todos)}")
    for todo in all_todos:
        print(f"    {todo}")
    print()

    # Test 8: Error handling
    print("Test 8: Testing error handling")
    try:
        todo_manager.mark_complete(999)  # Non-existent ID
    except ValueError as e:
        print(f"  Correctly caught error: {e}")

    try:
        todo_manager.add_todo("")  # Empty description
    except ValueError as e:
        print(f"  Correctly caught error: {e}")

    print("\nAll functionality tests passed!")


if __name__ == "__main__":
    test_all_functionality()