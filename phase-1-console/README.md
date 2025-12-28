# Phase 1 Console Todo Application

A command-line interface (CLI) application that allows users to manage their tasks through an interactive menu system. The application stores all data in memory and does not persist data between sessions. The application provides core todo functionality including viewing, adding, updating, deleting, and marking tasks as complete/incomplete.

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Install dependencies using UV: `uv sync` (or pip: `pip install -r requirements.txt`)
3. Run the application: `python -m todo.main`

## Usage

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

## Development

To run tests: `pytest`
To run tests with coverage: `pytest --cov=todo`