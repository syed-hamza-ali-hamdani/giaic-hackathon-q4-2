# Console Todo Application

A simple, in-memory console-based TODO application built with Python. This application allows users to manage their tasks through a command-line interface with no file persistence - all data is stored in memory only.

## Features

- Add new todo items
- View all todo items
- Mark todo items as complete
- Update todo item descriptions
- Delete todo items
- In-memory storage (no file persistence)

## Requirements

- Python 3.13 or higher

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Install the package using pip:

```bash
pip install .
```

Or run directly with Python:

```bash
python src/main.py
```

## Usage

Run the application:

```bash
python src/main.py
```

The application will present a menu with the following options:

1. Add new todo - Add a new todo item with a description
2. View all todos - Display all todo items with their status
3. Mark todo as complete - Mark a specific todo item as complete
4. Update todo description - Change the description of an existing todo
5. Delete todo - Remove a todo item from the list
6. Exit - Quit the application

## Project Structure

```
src/
├── main.py              # Entry point and main application loop
├── todo_manager.py      # Core business logic for todo operations
├── models/
│   └── todo_item.py     # Todo item data model
└── cli/
    └── interface.py     # Command-line interface handlers
```

## Architecture

The application follows a modular design with clear separation of concerns:

- **Models**: Define the data structures (TodoItem)
- **Business Logic**: Handle the core functionality (TodoManager)
- **CLI Interface**: Handle user interaction and input/output

## Design Principles

- In-memory storage only (no file or database persistence)
- Clean, modular code structure
- User-friendly console interface
- Comprehensive error handling and validation
- All data is lost when the application exits

## License

MIT License - see the LICENSE file for details.