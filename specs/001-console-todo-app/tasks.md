# Tasks: Phase 1 Console Todo Application

**Feature**: Phase 1 Console Todo Application
**Branch**: `001-console-todo-app`
**Created**: 2025-12-29
**Status**: Ready for implementation
**Input**: User stories from spec.md, contracts from task-manager-interface.md, implementation plan from plan.md

## Implementation Strategy

The implementation will follow a test-driven development approach with the following phases:
- Phase 1: Project setup and foundational components
- Phase 2: Core data model and manager implementation
- Phase 3: User Story 1 (View all tasks)
- Phase 4: User Story 2 (Add new task)
- Phase 5: User Story 3 (Mark task complete/incomplete)
- Phase 6: User Story 4 (Update task)
- Phase 7: User Story 5 (Delete task)
- Phase 8: User Story 6 (Navigate menu and exit)
- Phase 9: Polish and cross-cutting concerns

Each user story will be implemented with its associated tests, models, and UI components, following the TDD Red-Green-Refactor cycle.

## Phase 1: Setup (Project Initialization)

**Goal**: Initialize the project structure and dependencies

- [X] T001 Create project directory structure: phase-1-console/src/todo/ and phase-1-console/tests/
- [X] T002 Create pyproject.toml with Python 3.13+ requirement and pytest dependency
- [X] T003 Create README.md with setup and usage instructions
- [X] T004 Create phase-1-console/src/todo/__init__.py
- [X] T005 Create all source files: models.py, manager.py, ui.py, main.py
- [X] T006 Create all test files: test_models.py, test_manager.py, test_ui.py
- [X] T007 [P] Setup basic pytest configuration in pyproject.toml

## Phase 2: Foundational Components (Blocking Prerequisites)

**Goal**: Implement core data model and manager interface as defined in contracts

- [X] T008 [P] Implement Task dataclass in phase-1-console/src/todo/models.py with all required fields (id, title, description, completed, created_at)
- [X] T009 [P] Add validation methods to Task dataclass following data-model.md rules
- [X] T010 [P] Implement TaskManager class in phase-1-console/src/todo/manager.py
- [X] T011 [P] Implement get_next_id() method in TaskManager
- [X] T012 [P] Implement get_all_tasks() method in TaskManager
- [X] T013 [P] Implement add_task() method in TaskManager with validation
- [X] T014 [P] Implement get_task_by_id() method in TaskManager
- [X] T015 [P] Implement update_task() method in TaskManager with validation
- [X] T016 [P] Implement delete_task() method in TaskManager
- [X] T017 [P] Implement mark_task_complete() method in TaskManager
- [X] T018 [P] Implement mark_task_incomplete() method in TaskManager
- [X] T019 [P] Add proper exception handling (ValueError, KeyError) as specified in contracts
- [X] T020 Create basic unit tests for Task model in phase-1-console/tests/test_models.py

## Phase 3: User Story 1 (View All Tasks - Priority P1)

**Goal**: Implement functionality to view all tasks with proper formatting

**Story Goal**: As a user, I want to see all my tasks in a clear, organized format so that I can understand my current workload and priorities.

**Independent Test**: Can be fully tested by adding tasks and then viewing the complete list, delivering immediate value of task visibility.

- [X] T021 [US1] Create test for get_all_tasks() method in phase-1-console/tests/test_manager.py
- [X] T022 [US1] Create test for viewing tasks when list is empty in phase-1-console/tests/test_manager.py
- [X] T023 [US1] Create test for viewing tasks with many tasks (100+) in phase-1-console/tests/test_manager.py
- [X] T024 [US1] Implement UI function to display tasks in phase-1-console/src/todo/ui.py
- [X] T025 [US1] Format display with ID, title, status, and creation timestamp
- [X] T026 [US1] Handle empty task list case with clear message
- [X] T027 [US1] Test view functionality with integration test in phase-1-console/tests/test_ui.py

## Phase 4: User Story 2 (Add New Task - Priority P2)

**Goal**: Implement functionality to add new tasks with validation

**Story Goal**: As a user, I want to add new tasks to my todo list so that I can track what I need to do.

**Independent Test**: Can be fully tested by adding a new task and then viewing it in the task list, delivering immediate value of task creation.

- [X] T028 [US2] Create test for add_task() method with valid title in phase-1-console/tests/test_manager.py
- [X] T029 [US2] Create test for add_task() method with empty title (should raise ValueError) in phase-1-console/tests/test_manager.py
- [X] T030 [US2] Create test for add_task() method with title longer than 200 chars (should raise ValueError) in phase-1-console/tests/test_manager.py
- [X] T031 [US2] Create test for auto-generated sequential IDs in phase-1-console/tests/test_manager.py
- [X] T032 [US2] Create UI function to get task input from user in phase-1-console/src/todo/ui.py
- [X] T033 [US2] Implement input validation for title (1-200 chars) in UI
- [X] T034 [US2] Implement optional description input (max 1000 chars) in UI
- [X] T035 [US2] Test add functionality with integration test in phase-1-console/tests/test_ui.py

## Phase 5: User Story 3 (Mark Task Complete/Incomplete - Priority P3)

**Goal**: Implement functionality to mark tasks as complete or incomplete

**Story Goal**: As a user, I want to mark tasks as complete or incomplete so that I can track my progress and know what still needs to be done.

**Independent Test**: Can be fully tested by marking a task as complete and then viewing the updated status, delivering immediate value of task status management.

- [X] T036 [US3] Create test for mark_task_complete() method in phase-1-console/tests/test_manager.py
- [X] T037 [US3] Create test for mark_task_incomplete() method in phase-1-console/tests/test_manager.py
- [X] T038 [US3] Create test for invalid task ID (should raise KeyError) in phase-1-console/tests/test_manager.py
- [X] T039 [US3] Create UI functions to get task ID and mark complete/incomplete in phase-1-console/src/todo/ui.py
- [X] T040 [US3] Implement input validation for task ID in UI
- [X] T041 [US3] Test mark complete/incomplete functionality with integration test in phase-1-console/tests/test_ui.py

## Phase 6: User Story 4 (Update Task - Priority P4)

**Goal**: Implement functionality to update existing tasks

**Story Goal**: As a user, I want to update existing tasks so that I can modify titles or descriptions as needed.

**Independent Test**: Can be fully tested by updating a task and then viewing the changes, delivering immediate value of task modification.

- [X] T042 [US4] Create test for update_task() method with valid inputs in phase-1-console/tests/test_manager.py
- [X] T043 [US4] Create test for update_task() method with invalid title length (should raise ValueError) in phase-1-console/tests/test_manager.py
- [X] T044 [US4] Create test for update_task() method with non-existent task ID (should raise KeyError) in phase-1-console/tests/test_manager.py
- [X] T045 [US4] Create UI function to get task ID and new information for update in phase-1-console/src/todo/ui.py
- [X] T046 [US4] Implement input validation for update in UI
- [X] T047 [US4] Test update functionality with integration test in phase-1-console/tests/test_ui.py

## Phase 7: User Story 5 (Delete Task - Priority P5)

**Goal**: Implement functionality to delete tasks with confirmation

**Story Goal**: As a user, I want to delete tasks that are no longer needed so that I can keep my todo list organized and focused.

**Independent Test**: Can be fully tested by deleting a task and then verifying it no longer appears in the task list, delivering immediate value of task removal.

- [X] T048 [US5] Create test for delete_task() method with valid task ID in phase-1-console/tests/test_manager.py
- [X] T049 [US5] Create test for delete_task() method with non-existent task ID in phase-1-console/tests/test_manager.py
- [X] T050 [US5] Create UI function to get task ID and confirmation for deletion in phase-1-console/src/todo/ui.py
- [X] T051 [US5] Implement delete confirmation prompt in UI
- [X] T052 [US5] Test delete functionality with integration test in phase-1-console/tests/test_ui.py

## Phase 8: User Story 6 (Navigate Menu and Exit - Priority P6)

**Goal**: Implement interactive menu system and exit functionality

**Story Goal**: As a user, I want to navigate through an intuitive menu system and exit the application cleanly so that I can use the application efficiently.

**Independent Test**: Can be fully tested by navigating through the menu options and exiting the application, delivering immediate value of application usability.

- [X] T053 [US6] Create main menu display function in phase-1-console/src/todo/ui.py
- [X] T054 [US6] Implement menu option processing with numbered choices in phase-1-console/src/todo/main.py
- [X] T055 [US6] Implement graceful exit with non-persistence warning in phase-1-console/src/todo/main.py
- [X] T056 [US6] Implement Ctrl+C handling with KeyboardInterrupt in phase-1-console/src/todo/main.py
- [X] T057 [US6] Implement invalid menu input handling with error messages in phase-1-console/src/todo/main.py
- [X] T058 [US6] Implement return-to-menu behavior after each operation in phase-1-console/src/todo/main.py
- [X] T059 [US6] Test menu navigation and exit functionality in phase-1-console/tests/test_ui.py

## Phase 9: Polish & Cross-Cutting Concerns

**Goal**: Complete the application with error handling, validation, and final touches

- [X] T060 Add type hints to all functions following Clean Code principles
- [X] T061 Add docstrings to all classes and functions following Clean Code principles
- [X] T062 Implement comprehensive error handling for all edge cases from spec.md
- [X] T063 Add input validation for special characters in task titles and descriptions
- [X] T064 Test large number of tasks (100+) performance
- [X] T065 Implement proper logging/error reporting
- [X] T066 Test all edge cases mentioned in spec.md
- [X] T067 Run full test suite to ensure all requirements are met
- [X] T068 [P] Update README.md with complete usage instructions
- [X] T069 [P] Final integration test of complete application workflow

## Dependencies

- User Story 1 (View tasks) has no dependencies
- User Story 2 (Add task) has no dependencies
- User Story 3 (Mark complete/incomplete) depends on User Story 1 (to view status changes)
- User Story 4 (Update task) depends on User Story 2 (to have tasks to update)
- User Story 5 (Delete task) depends on User Story 2 (to have tasks to delete)
- User Story 6 (Menu navigation) depends on all other user stories (to access all functionality)

## Parallel Execution Examples

- Tasks T008-T019 can be executed in parallel as they're all in different areas of the manager.py file
- UI tasks (T024, T032, T039, T045, T050, T053) can be developed in parallel
- Test tasks can be developed in parallel with implementation tasks for the same user story
- Setup tasks (T001-T007) can be executed in parallel as they create different files