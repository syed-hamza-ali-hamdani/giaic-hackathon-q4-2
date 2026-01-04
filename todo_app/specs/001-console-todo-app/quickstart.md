# Quickstart: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Navigate to the project directory
3. Run the application with: `python src/main.py`

## Usage

### Running the Application
```bash
python src/main.py
```

### Available Commands
- **Add Todo**: Enter '1' or 'add' to add a new todo item
- **View Todos**: Enter '2' or 'view' to see all todo items
- **Update Todo**: Enter '3' or 'update' to modify a todo description
- **Delete Todo**: Enter '4' or 'delete' to remove a todo item
- **Mark Complete**: Enter '5' or 'complete' to mark a todo as completed
- **Exit**: Enter '6' or 'exit' to quit the application

### Example Workflow
1. Start the application
2. Choose option '1' to add a new todo
3. Enter your todo description when prompted
4. Choose option '2' to view your todo list
5. Continue using other options as needed
6. Choose option '6' to exit the application

## Project Structure
```
src/
├── main.py              # Entry point and CLI interface
├── todo_manager.py      # Core business logic for todo operations
├── models/
│   └── todo_item.py     # Todo item data model
└── cli/
    └── interface.py     # Command-line interface handlers
```

## Dependencies
- Python 3.13+ (no external packages required)
- Standard library only (built-in Python modules)