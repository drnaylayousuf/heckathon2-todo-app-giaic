# Quickstart Guide: Phase 1 Console Todo Application

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Navigate to the project directory: `cd phase-1-console`
3. Install dependencies using UV: `uv sync` (or use pip: `pip install -r requirements.txt`)
4. Run the application: `python -m todo.main`

## Usage Examples

### Running the Application
```bash
python -m todo.main
```

The application will start and display a numbered menu with the following options:

```
Todo Application
================
1. View all tasks
2. Add a new task
3. Update an existing task
4. Delete a task
5. Mark task as complete
6. Mark task as incomplete
7. Exit
Choose an option (1-7):
```

### Menu Options

1. **View all tasks**: Displays all tasks with ID, title, status, and creation timestamp
2. **Add a new task**: Prompts for task title (1-200 chars) and optional description (max 1000 chars)
3. **Update an existing task**: Prompts for task ID and new title/description
4. **Delete a task**: Prompts for task ID and requires confirmation
5. **Mark task as complete**: Prompts for task ID
6. **Mark task as incomplete**: Prompts for task ID
7. **Exit**: Exits the application with warning about non-persistence

## TDD Workflow Example

When implementing the application following TDD:

1. **Write a test first**:
   ```python
   def test_add_task():
       manager = TaskManager()
       task = manager.add_task("Test task")
       assert len(manager.get_all_tasks()) == 1
       assert task.title == "Test task"
   ```

2. **Run the test** - it should fail (Red phase)

3. **Implement minimal code** to make the test pass (Green phase)

4. **Refactor** if needed while keeping tests passing

5. **Repeat** for each requirement

## Development Commands

- Run all tests: `pytest`
- Run tests with coverage: `pytest --cov=todo`
- Run specific test file: `pytest tests/test_manager.py`
- Lint code: `flake8 src/`
- Format code: `black src/`