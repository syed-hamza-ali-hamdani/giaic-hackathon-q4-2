# Data Model: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## Todo Item Entity

### Attributes
- **id**: Integer (auto-generated unique identifier)
- **description**: String (text description of the todo task)
- **completed**: Boolean (status indicating completion, default: False)

### Validation Rules
- **id**: Must be unique, auto-incremented from the last assigned ID
- **description**: Must not be empty or null, maximum length 500 characters
- **completed**: Must be a boolean value (True/False)

### State Transitions
- **Initial State**: completed = False (when item is created)
- **Transition 1**: completed = False → completed = True (when marked complete)
- **Transition 2**: completed = True → completed = True (no change when already complete)

## Todo Manager Data Structure

### Storage Model
- **todo_list**: List of Todo Item objects (maintains order of creation)
- **next_id**: Integer (tracks the next available ID, starts at 1)

### Operations
- **Add**: Append new Todo Item to todo_list, assign next available ID
- **View**: Iterate through todo_list and return all items
- **Update**: Find Todo Item by ID, modify description
- **Delete**: Find Todo Item by ID, remove from todo_list
- **Mark Complete**: Find Todo Item by ID, update completed status to True