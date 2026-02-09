---

description: "Task list for CLI Todo Application implementation"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/002-cli-todo-app/`
**Prerequisites**: spec.md (completed), plan.md (completed), ADR-001 (completed)

**Tests**: Not included for Phase 1 (testing optional per constitution)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root (per plan.md structure)
- All paths are relative to project root: `/hackathon-2/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure: `src/`, `src/models/`, `src/services/`, `src/ui/`
- [ ] T002 [P] Create package marker files: `src/__init__.py`, `src/models/__init__.py`, `src/services/__init__.py`, `src/ui/__init__.py`
- [ ] T003 Create `pyproject.toml` with UV configuration (project name: "todo-cli", Python 3.13+ requirement)
- [ ] T004 [P] Initialize git ignore rules if needed (.gitignore for __pycache__, .pyc, venv, etc.)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data structures and constants that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T005 [P] Define constants in `src/models/task.py`: STATUS_PENDING = "pending", STATUS_COMPLETED = "completed", ERROR_TASK_NOT_FOUND = "Task not found", ERROR_INVALID_INPUT = "Invalid input. Please enter a number", ERROR_INVALID_CHOICE = "Invalid choice. Please enter 1-5", ERROR_EMPTY_DESCRIPTION = "Description cannot be empty"
- [ ] T006 Create Task dataclass in `src/models/task.py` with fields: id (int), description (str), status (str with Literal["pending", "completed"] type hint)
- [ ] T007 Update `src/models/__init__.py` to export Task class and constants (from .task import Task, STATUS_PENDING, STATUS_COMPLETED, ERROR_*)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Manages Todo Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement core CRUD operations (add, list, complete, delete) with auto-incrementing IDs

**Independent Test**: Launch app, add task, list to verify, complete task, delete task, verify removal

**Spec Reference**: spec.md lines 9-25 (User Story 1), FR-001 to FR-010

### Implementation for User Story 1

- [ ] T008 [US1] Create TaskManager class skeleton in `src/services/task_manager.py` with __init__ method initializing _tasks: Dict[int, Task] = {}, _next_id: int = 1
- [ ] T009 [US1] Implement TaskManager.add_task(description: str) -> Task method in `src/services/task_manager.py` (validate non-empty, create Task with next_id, increment _next_id, store in _tasks, return Task)
- [ ] T010 [US1] Implement TaskManager.get_all_tasks() -> List[Task] method in `src/services/task_manager.py` (return sorted list of tasks by ID)
- [ ] T011 [US1] Implement TaskManager.get_task(task_id: int) -> Optional[Task] method in `src/services/task_manager.py` (return _tasks.get(task_id))
- [ ] T012 [US1] Implement TaskManager.complete_task(task_id: int) -> bool method in `src/services/task_manager.py` (check existence, update status to STATUS_COMPLETED, return True if found else False)
- [ ] T013 [US1] Implement TaskManager.delete_task(task_id: int) -> bool method in `src/services/task_manager.py` (check existence, delete from _tasks, return True if found else False)
- [ ] T014 [US1] Update `src/services/__init__.py` to export TaskManager (from .task_manager import TaskManager)
- [ ] T015 [P] [US1] Create CLI display_menu() -> None function in `src/ui/cli.py` (print menu with numbered options 1-5: Add Task, List Tasks, Complete Task, Delete Task, Exit)
- [ ] T016 [P] [US1] Create CLI get_menu_choice() -> str function in `src/ui/cli.py` (display prompt "Enter choice: ", read input, return as string)
- [ ] T017 [P] [US1] Create CLI display_tasks(tasks: List[Task]) -> None function in `src/ui/cli.py` (handle empty list with "No tasks found", otherwise print table with ID | Description | Status columns)
- [ ] T018 [P] [US1] Create CLI get_task_description() -> str function in `src/ui/cli.py` (prompt "Enter task description: ", read and return input)
- [ ] T019 [P] [US1] Create CLI get_task_id() -> Optional[int] function in `src/ui/cli.py` (prompt "Enter task ID: ", read input, validate numeric, return int or None if invalid)
- [ ] T020 [P] [US1] Create CLI display_message(message: str, is_error: bool = False) -> None function in `src/ui/cli.py` (print to stderr if is_error else stdout)
- [ ] T021 [US1] Update `src/ui/__init__.py` to export all CLI functions (from .cli import display_menu, get_menu_choice, display_tasks, get_task_description, get_task_id, display_message)
- [ ] T022 [US1] Create `src/main.py` with main() -> None function containing while True loop and TaskManager instantiation
- [ ] T023 [US1] Implement add_task_handler in `src/main.py` (get description via get_task_description, validate non-empty or show ERROR_EMPTY_DESCRIPTION, call task_manager.add_task, display success message)
- [ ] T024 [US1] Implement list_tasks_handler in `src/main.py` (call task_manager.get_all_tasks, pass to display_tasks)
- [ ] T025 [US1] Implement complete_task_handler in `src/main.py` (get ID via get_task_id, call task_manager.complete_task, display success or ERROR_TASK_NOT_FOUND)
- [ ] T026 [US1] Implement delete_task_handler in `src/main.py` (get ID via get_task_id, call task_manager.delete_task, display success or ERROR_TASK_NOT_FOUND)
- [ ] T027 [US1] Implement menu routing logic in main() while loop (call display_menu, get_menu_choice, route 1-5 to handlers, handle invalid choices)
- [ ] T028 [US1] Add if __name__ == "__main__": main() entry point to `src/main.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - User Handles Invalid Operations Gracefully (Priority: P2)

**Goal**: Add robust error handling for invalid IDs and non-numeric input

**Independent Test**: Try complete/delete with non-existent IDs, verify "Task not found" error and return to menu

**Spec Reference**: spec.md lines 28-43 (User Story 2), FR-016 to FR-020

### Implementation for User Story 2

- [ ] T029 [US2] Add input validation to get_task_id() in `src/ui/cli.py` (wrap int() conversion in try-except, catch ValueError, display ERROR_INVALID_INPUT, return None on error)
- [ ] T030 [US2] Add error handling to complete_task_handler in `src/main.py` (check if get_task_id returns None, handle gracefully and return to menu)
- [ ] T031 [US2] Add error handling to delete_task_handler in `src/main.py` (check if get_task_id returns None, handle gracefully and return to menu)
- [ ] T032 [US2] Verify ERROR_TASK_NOT_FOUND is displayed for non-existent IDs in complete_task_handler (already implemented in T025 but validate behavior)
- [ ] T033 [US2] Verify ERROR_TASK_NOT_FOUND is displayed for non-existent IDs in delete_task_handler (already implemented in T026 but validate behavior)
- [ ] T034 [US2] Add try-except wrapper around entire while loop in `src/main.py` to catch unexpected exceptions and prevent crashes

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - User Controls Application Lifecycle (Priority: P3)

**Goal**: Implement Exit functionality and ensure smooth continuous loop operation

**Independent Test**: Perform multiple operations in sequence, then exit cleanly with goodbye message

**Spec Reference**: spec.md lines 46-61 (User Story 3), FR-012, FR-013

### Implementation for User Story 3

- [ ] T035 [US3] Implement exit_handler in `src/main.py` (display "Goodbye! Your tasks will not be saved.", break while loop to terminate application)
- [ ] T036 [US3] Update menu routing in main() to call exit_handler when choice == "5"
- [ ] T037 [US3] Add invalid menu choice handling in main() (if choice not in ["1", "2", "3", "4", "5"], display ERROR_INVALID_CHOICE, continue loop)
- [ ] T038 [US3] Verify menu loop returns smoothly after each operation (all handlers should return to top of while loop, no artificial delays)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final touches, edge case handling, and verification

- [ ] T039 [P] Add edge case handling: allow re-completing already completed tasks (make complete_task idempotent - no error if already completed)
- [ ] T040 [P] Verify very long descriptions (1000+ chars) are accepted and stored without truncation
- [ ] T041 [P] Verify empty task list displays "No tasks found" when list_tasks_handler is called (already implemented in T017 but validate)
- [ ] T042 [P] Verify special characters and emojis in task descriptions are handled correctly (UTF-8 encoding)
- [ ] T043 [P] Add type hints to all functions in `src/main.py` (all handlers should have -> None return type)
- [ ] T044 [P] Review all error messages match spec requirements exactly ("Task not found", "Invalid input. Please enter a number", etc.)
- [ ] T045 Run application via `uv run src/main.py` and perform full workflow validation (add → list → complete → delete → exit)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Builds on User Story 1 - enhances error handling for existing operations
- **User Story 3 (P3)**: Depends on User Story 1 core functionality being implemented

### Within Each User Story

- **User Story 1**:
  - T008 (TaskManager skeleton) must complete before T009-T013 (TaskManager methods)
  - T015-T020 (CLI functions) can run in parallel [P] - no dependencies on each other
  - T022 (main.py skeleton) must complete before T023-T027 (handlers)
  - T027 (menu routing) depends on T023-T026 (all handlers implemented)

- **User Story 2**:
  - T029 (get_task_id validation) must complete before T030-T031
  - T032-T033 can run in parallel with T029-T031 (validation tasks)

- **User Story 3**:
  - T035 (exit handler) must complete before T036 (menu routing update)
  - T037-T038 can proceed after T036

### Parallel Opportunities

- **Setup (Phase 1)**: T002 and T004 marked [P] - can run in parallel with T001 and T003
- **Foundational (Phase 2)**: T005 and T006 can start in parallel, T007 waits for both
- **User Story 1**: Tasks T015-T020 all marked [P] - CLI functions can be implemented in parallel
- **User Story 2**: T032-T033 can validate in parallel with T029-T031 implementation
- **Polish (Phase 6)**: All tasks marked [P] - can run in parallel after user stories complete

---

## Parallel Example: User Story 1 CLI Functions

```bash
# Launch all CLI functions for User Story 1 together:
Task T015: "Create CLI display_menu() function in src/ui/cli.py"
Task T016: "Create CLI get_menu_choice() function in src/ui/cli.py"
Task T017: "Create CLI display_tasks() function in src/ui/cli.py"
Task T018: "Create CLI get_task_description() function in src/ui/cli.py"
Task T019: "Create CLI get_task_id() function in src/ui/cli.py"
Task T020: "Create CLI display_message() function in src/ui/cli.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T007) - CRITICAL blocker
3. Complete Phase 3: User Story 1 (T008-T028)
4. **STOP and VALIDATE**: Test User Story 1 independently (add, list, complete, delete work)
5. Proceed to Phase 4 and 5 if User Story 1 validates successfully

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Basic todo app functional (MVP!)
3. Add User Story 2 → Test independently → Robust error handling added
4. Add User Story 3 → Test independently → Clean exit and lifecycle control
5. Add Polish → Final edge cases and validation → Production-ready CLI

### Sequential Execution (Single Developer)

1. Execute phases in order: Setup → Foundational → US1 → US2 → US3 → Polish
2. Within each user story, follow task order T008 → T009 → ... (dependencies handled)
3. Take advantage of [P] parallel tasks by implementing multiple functions in same session
4. Validate at each checkpoint before proceeding to next phase

---

## Notes

- [P] tasks = different files, no dependencies - can implement simultaneously
- [Story] label maps task to specific user story for traceability (US1, US2, US3)
- Each user story should be independently completable and testable
- **Constitution Compliance**: All code must include type hints (per Principle II)
- **Execution Command**: `uv run src/main.py` (per spec and ADR-001)
- **Success Criteria**: Operations < 1 second, 100+ consecutive operations supported, full workflow < 30 seconds
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- **Edge Cases**: See Phase 6 (T039-T042) for comprehensive edge case coverage

## Validation Checklist

Before considering implementation complete, verify:

- [ ] All 22 functional requirements (FR-001 to FR-022) implemented
- [ ] All 3 user stories independently testable
- [ ] Constitution principles satisfied (type hints, in-memory storage, CLI interface, clean code)
- [ ] ADR-001 decisions implemented (Dict[int, Task] storage, monorepo structure, UV execution)
- [ ] All edge cases from spec handled
- [ ] Application runs via `uv run src/main.py`
- [ ] Full workflow completes in < 30 seconds
- [ ] No crashes on invalid input
