# Task Manager Interface Contract

## Overview

The TaskManager class provides the core business logic for the Todo application. It handles all CRUD operations for tasks and manages the in-memory storage.

## Public Methods

### 1. `add_task(title: str, description: str = "") -> Task`
- **Purpose**: Create and add a new task to the collection
- **Parameters**:
  - `title`: Required string (1-200 characters)
  - `description`: Optional string (max 1000 characters)
- **Returns**: Task object with auto-generated ID and timestamp
- **Raises**: `ValueError` if title is invalid
- **Side effects**: Increments internal ID counter

### 2. `get_all_tasks() -> List[Task]`
- **Purpose**: Retrieve all tasks in the collection
- **Parameters**: None
- **Returns**: List of all Task objects, empty list if none exist
- **Raises**: None
- **Side effects**: None

### 3. `get_task_by_id(task_id: int) -> Task`
- **Purpose**: Retrieve a specific task by its ID
- **Parameters**: `task_id`: Integer ID of the task
- **Returns**: Task object matching the ID
- **Raises**: `KeyError` if task ID not found
- **Side effects**: None

### 4. `update_task(task_id: int, title: str = None, description: str = None) -> Task`
- **Purpose**: Update properties of an existing task
- **Parameters**:
  - `task_id`: Integer ID of the task to update
  - `title`: Optional new title (if provided, must be 1-200 characters)
  - `description`: Optional new description (if provided, max 1000 characters)
- **Returns**: Updated Task object
- **Raises**:
  - `KeyError` if task ID not found
  - `ValueError` if provided title is invalid
- **Side effects**: None

### 5. `delete_task(task_id: int) -> bool`
- **Purpose**: Remove a task from the collection
- **Parameters**: `task_id`: Integer ID of the task to delete
- **Returns**: True if task was deleted, False if not found
- **Raises**: None
- **Side effects**: Task is removed from internal storage

### 6. `mark_task_complete(task_id: int) -> Task`
- **Purpose**: Mark a task as completed
- **Parameters**: `task_id`: Integer ID of the task to update
- **Returns**: Updated Task object with completed=True
- **Raises**: `KeyError` if task ID not found
- **Side effects**: Task's completed status is set to True

### 7. `mark_task_incomplete(task_id: int) -> Task`
- **Purpose**: Mark a task as incomplete
- **Parameters**: `task_id`: Integer ID of the task to update
- **Returns**: Updated Task object with completed=False
- **Raises**: `KeyError` if task ID not found
- **Side effects**: Task's completed status is set to False

### 8. `get_next_id() -> int`
- **Purpose**: Get the next available ID for a new task
- **Parameters**: None
- **Returns**: Integer ID that will be assigned to the next task
- **Raises**: None
- **Side effects**: None

## Error Contract

The TaskManager raises the following exceptions:
- `ValueError`: For invalid input parameters (e.g., title length)
- `KeyError`: For operations on non-existent task IDs

## Usage Example

```python
from todo.manager import TaskManager

# Create manager instance
manager = TaskManager()

# Add a new task
task = manager.add_task("Buy groceries", "Milk, eggs, bread")

# Get all tasks
all_tasks = manager.get_all_tasks()

# Update a task
updated_task = manager.update_task(1, title="Buy groceries (done)")

# Mark task as complete
completed_task = manager.mark_task_complete(1)

# Delete a task
success = manager.delete_task(1)
```

## Future Evolution Notes

- Storage mechanism can be swapped without changing this interface
- Additional methods could be added for filtering/sorting tasks
- Validation rules could be made configurable