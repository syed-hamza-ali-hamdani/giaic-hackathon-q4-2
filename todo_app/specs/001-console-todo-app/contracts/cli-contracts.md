# CLI Contracts: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## CLI Command Interface Specifications

### Add Todo Command
- **Input**: User selects option '1' or 'add', then provides a description string
- **Validation**: Description must not be empty
- **Output**: Success message with assigned ID, or error message if invalid input
- **State Change**: New Todo Item added to in-memory list with 'incomplete' status

### View Todos Command
- **Input**: User selects option '2' or 'view'
- **Validation**: No specific validation required
- **Output**: Formatted list of all Todo Items with ID, description, and completion status
- **State Change**: None

### Update Todo Command
- **Input**: User selects option '3' or 'update', provides Todo ID, then provides new description
- **Validation**: Todo ID must exist, description must not be empty
- **Output**: Success message, or error message if invalid ID or description
- **State Change**: Todo Item description updated in memory

### Delete Todo Command
- **Input**: User selects option '4' or 'delete', provides Todo ID
- **Validation**: Todo ID must exist
- **Output**: Success message, or error message if invalid ID
- **State Change**: Todo Item removed from in-memory list

### Mark Complete Command
- **Input**: User selects option '5' or 'complete', provides Todo ID
- **Validation**: Todo ID must exist
- **Output**: Success message, or error message if invalid ID
- **State Change**: Todo Item completion status updated to 'complete'

### Exit Command
- **Input**: User selects option '6' or 'exit'
- **Validation**: No validation required
- **Output**: Goodbye message
- **State Change**: Application terminates

## Error Handling Contracts

### Invalid Input
- **Trigger**: User enters invalid menu option or invalid Todo ID
- **Response**: Clear error message explaining the issue and suggesting valid options
- **State**: Application continues running, prompts user again

### Empty Description
- **Trigger**: User attempts to add or update a todo with empty description
- **Response**: Error message indicating description is required
- **State**: Application continues running, allows user to retry

## Data Model Contracts

### Todo Item Format
- **ID**: Integer, unique, auto-incremented
- **Description**: String, 1-500 characters, non-empty
- **Completed**: Boolean, default False