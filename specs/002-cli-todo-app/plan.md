# Implementation Plan: CLI Todo Application

**Branch**: `002-cli-todo-app` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-cli-todo-app/spec.md`

## Summary

Implement a Phase 1 CLI Todo Application following the Spec-Driven Development methodology. The application enables users to manage todo tasks through a console interface with CRUD operations (Add, List, Complete, Delete). Tasks are identified by auto-incrementing integer IDs (1, 2, 3...) and stored in-memory. The interface runs in a continuous while loop, returning to the main menu after each operation, and exits only when the user explicitly selects "Exit".

**Technical Approach**: Python 3.13+ with type hints, class-based architecture (Task and TaskManager classes), in-memory storage using Python data structures, and clean separation between business logic and UI.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (no external packages for Phase 1)
**Storage**: In-memory (Python dict/list data structures)
**Testing**: Testable architecture with separated business logic and I/O (testing framework TBD)
**Target Platform**: Cross-platform CLI (Windows, macOS, Linux terminals)
**Project Type**: Single Python application (monorepo `/src` structure)
**Performance Goals**: Operations complete in under 1 second, support 100+ consecutive operations
**Constraints**: In-memory only (no file/DB persistence), CLI-only interface, Python 3.13+ required
**Scale/Scope**: Single-user, single-session, under 1000 tasks per session

## Constitution Check

*GATE: Must pass before implementation. Based on constitution v1.0.0*

### ✅ I. Spec-Driven Development (SDD Mandate)
- ✅ Approved specification exists: `specs/002-cli-todo-app/spec.md`
- ✅ Following Specify → Plan → Implement workflow
- ✅ Implementation will reference spec document

### ✅ II. Python Best Practices
- ✅ Python 3.13+ compatible code
- ✅ Type hints required for all functions (Task, TaskManager methods)
- ✅ Class-based organization (Task dataclass, TaskManager business logic)
- ✅ Single Responsibility Principle (separate classes for models and business logic)

### ✅ III. CLI-First Interface
- ✅ Console/CLI interface per Phase 1 requirement
- ✅ stdin for input, stdout for output, stderr for errors
- ✅ Main menu with numbered options

### ✅ IV. In-Memory Storage (Phase 1)
- ✅ Python dict/list for task storage
- ✅ No database or file persistence
- ✅ Data models (Task) independent of storage mechanism

### ✅ V. Clean Code Standards
- ✅ Meaningful class and function names
- ✅ Small, focused functions
- ✅ Business logic (TaskManager) separated from UI (main.py)
- ✅ Testable architecture

**GATE STATUS**: ✅ PASSED - All constitution principles satisfied

## Project Structure

### Documentation (this feature)

```text
specs/002-cli-todo-app/
├── spec.md                 # Feature specification (completed)
├── plan.md                 # This file (in progress)
├── checklists/
│   └── requirements.md     # Spec quality checklist (completed)
└── tasks.md                # Implementation tasks (to be generated)
```

### Source Code (repository root)

```text
src/
├── __init__.py             # Package marker (empty or version info)
├── models/
│   ├── __init__.py         # Export Task class
│   └── task.py             # Task dataclass: id, description, status
├── services/
│   ├── __init__.py         # Export TaskManager class
│   └── task_manager.py     # TaskManager: CRUD operations, ID management
├── ui/
│   ├── __init__.py         # Export CLI interface functions
│   └── cli.py              # CLI functions: display_menu, get_input, handle_errors
└── main.py                 # Entry point: while loop, menu handling, task_manager integration

tests/                      # Testing structure (Phase 1: optional)
├── unit/                   # Unit tests for Task, TaskManager
├── integration/            # Integration tests for full workflows
└── __init__.py

pyproject.toml              # UV project configuration
README.md                   # Usage instructions (optional for Phase 1)
```

**Structure Decision**: Single project structure selected (Option 1 from template) as this is a standalone CLI application without frontend/backend separation. All code under `/src` with clear module separation: models (data), services (business logic), ui (interface), and main (orchestration).

## Complexity Tracking

> **No constitution violations** - implementation follows all principles without exceptions.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A       | N/A        | N/A                                 |

## Phase 0: Research & Analysis

### Existing Codebase Analysis

**Current State**: New project initialized from Specify template. No existing code for todo application.

**Key Findings**:
- No existing Python project structure in `/src`
- Constitution mandates UV for dependency management
- Standard library only (no external dependencies required)
- Type hints mandatory per constitution

**Decisions Made**:
1. Use Python `dataclass` for Task model (clean, type-safe, built-in)
2. Use `Dict[int, Task]` for in-memory storage (O(1) lookup by ID, ordered in Python 3.13+)
3. Separate UI logic from business logic for testability
4. Use `input()` for user prompts, `print()` for output (standard library)

### Data Model Design

**Task Entity**:
```python
# Conceptual structure (implementation in src/models/task.py)
Task:
  - id: int (auto-incremented, starts at 1)
  - description: str (task text)
  - status: str (enum-like: "pending" | "completed")
```

**Storage Structure**:
```python
# In TaskManager class
tasks: Dict[int, Task]  # Key = task ID, Value = Task object
next_id: int            # Tracks next available ID (auto-increment)
```

**ID Management Strategy**:
- Start at 1, increment by 1 for each new task
- Track highest ID ever used (next_id counter)
- Never reuse IDs even after deletion (ensures uniqueness)
- Example: IDs 1, 2, 3 → delete 2 → add new → ID 4 (not 2)

### Interface Design

**Menu Structure**:
```
=== Todo App Menu ===
1. Add Task
2. List Tasks
3. Complete Task
4. Delete Task
5. Exit
Enter choice:
```

**Operation Flows**:

1. **Add Task Flow**:
   - Prompt: "Enter task description: "
   - Validate: Non-empty input
   - Create task with next_id, status="pending"
   - Display: "Task {id} added successfully"
   - Return to menu

2. **List Tasks Flow**:
   - Check if tasks exist
   - If empty: "No tasks found"
   - If tasks exist: Display table format
     ```
     ID | Description      | Status
     ---|------------------|----------
     1  | Buy groceries    | pending
     2  | Write report     | completed
     ```
   - Return to menu

3. **Complete Task Flow**:
   - Prompt: "Enter task ID to complete: "
   - Validate: Numeric input
   - Check task exists → if not: "Task not found"
   - Update status to "completed"
   - Display: "Task {id} marked as completed"
   - Return to menu

4. **Delete Task Flow**:
   - Prompt: "Enter task ID to delete: "
   - Validate: Numeric input
   - Check task exists → if not: "Task not found"
   - Remove task from storage
   - Display: "Task {id} deleted successfully"
   - Return to menu

5. **Exit Flow**:
   - Display: "Goodbye! Your tasks will not be saved."
   - Terminate application (exit while loop)

**Error Handling Strategy**:
- Invalid menu choice: "Invalid choice. Please enter 1-5"
- Non-numeric task ID: "Invalid input. Please enter a number"
- Task not found: "Task not found" (exact message per spec)
- Empty task description: "Description cannot be empty"
- All errors return to main menu (no crashes)

## Phase 1: Architecture Design

### Class Design

**1. Task (Data Model)**
- **Location**: `src/models/task.py`
- **Purpose**: Immutable data structure representing a single task
- **Type**: `@dataclass` with frozen=False (allow status updates)
- **Attributes**:
  - `id: int` - Unique identifier
  - `description: str` - Task text
  - `status: str` - "pending" or "completed" (consider Literal type hint)
- **Methods**: None (pure data class, logic in TaskManager)
- **Type Hints**: All attributes fully typed

**2. TaskManager (Business Logic)**
- **Location**: `src/services/task_manager.py`
- **Purpose**: Manage task collection, enforce business rules
- **Attributes**:
  - `_tasks: Dict[int, Task]` - Private storage (encapsulation)
  - `_next_id: int` - Private ID counter
- **Methods**:
  - `add_task(description: str) -> Task` - Create and store new task
  - `get_all_tasks() -> List[Task]` - Return all tasks sorted by ID
  - `get_task(task_id: int) -> Optional[Task]` - Retrieve by ID
  - `complete_task(task_id: int) -> bool` - Mark complete, return success
  - `delete_task(task_id: int) -> bool` - Remove task, return success
- **Type Hints**: All methods fully typed with return types
- **Validation**: Check task existence, non-empty descriptions

**3. CLI Interface (UI Layer)**
- **Location**: `src/ui/cli.py`
- **Purpose**: Handle user I/O, display formatting
- **Functions** (not class - stateless):
  - `display_menu() -> None` - Print menu options
  - `get_menu_choice() -> str` - Read and return user input
  - `display_tasks(tasks: List[Task]) -> None` - Format and print task list
  - `get_task_description() -> str` - Prompt for task description
  - `get_task_id() -> Optional[int]` - Prompt for ID, validate numeric
  - `display_message(message: str, is_error: bool = False) -> None` - Print to stdout/stderr
- **Type Hints**: All functions fully typed
- **Responsibility**: Only I/O, no business logic

**4. Main Application (Orchestration)**
- **Location**: `src/main.py`
- **Purpose**: Application entry point, coordinate UI and business logic
- **Structure**:
  ```python
  def main() -> None:
      task_manager = TaskManager()
      while True:
          # Display menu
          # Get choice
          # Route to appropriate handler
          # Handle errors
          # Loop continues until Exit

  if __name__ == "__main__":
      main()
  ```
- **Handlers**: One function per menu option (add_task_handler, list_tasks_handler, etc.)
- **Error Handling**: Try-except blocks around user input, graceful error messages

### Dependency Flow

```
main.py
  ↓ uses
TaskManager (src/services/task_manager.py)
  ↓ uses
Task (src/models/task.py)

main.py
  ↓ uses
CLI functions (src/ui/cli.py)
```

**No circular dependencies** - Clean unidirectional flow

### Constants and Configuration

**Location**: `src/models/task.py` (close to usage)
```python
from typing import Literal

TaskStatus = Literal["pending", "completed"]
STATUS_PENDING: TaskStatus = "pending"
STATUS_COMPLETED: TaskStatus = "completed"

ERROR_TASK_NOT_FOUND = "Task not found"
ERROR_INVALID_INPUT = "Invalid input. Please enter a number"
ERROR_INVALID_CHOICE = "Invalid choice. Please enter 1-5"
ERROR_EMPTY_DESCRIPTION = "Description cannot be empty"
```

## Phase 2: Implementation Sequence

### Build Order (Dependencies First)

1. **Foundation** (No dependencies):
   - `src/models/task.py` - Task dataclass
   - Constants for status values and error messages

2. **Business Logic** (Depends on Task):
   - `src/services/task_manager.py` - TaskManager class

3. **UI Layer** (Depends on Task for display):
   - `src/ui/cli.py` - CLI display and input functions

4. **Orchestration** (Depends on all above):
   - `src/main.py` - Main application loop

5. **Project Setup** (Parallel to above):
   - `pyproject.toml` - UV configuration
   - `src/__init__.py` - Package markers

### Testing Strategy (Optional for Phase 1)

**If tests are implemented**:
- Unit tests for TaskManager methods (add, get, complete, delete)
- Integration tests for full user workflows
- Test task ID incrementing logic thoroughly
- Test error handling (invalid IDs, empty descriptions)

**Test Execution**: `uv run pytest` (if pytest added as dev dependency)

## Phase 3: Execution & Validation

### Running the Application

**Primary Command** (per requirement):
```bash
uv run src/main.py
```

**Alternative** (if configured in pyproject.toml):
```bash
uv run todo-app
```

### Validation Checklist

Match against specification success criteria:

- [ ] **SC-001**: Task add → list workflow completes in under 3 seconds
- [ ] **SC-002**: 100 consecutive operations without crash/slowdown
- [ ] **SC-003**: "Task not found" error appears within 1 second
- [ ] **SC-004**: Return to menu within 1 second after operations
- [ ] **SC-005**: Clean exit within 1 second on "Exit" selection
- [ ] **SC-006**: All edge cases have defined behavior
- [ ] **SC-007**: Full workflow (add → list → complete → delete → exit) under 30 seconds
- [ ] **SC-008**: IDs increment correctly after 50 random add/delete operations
- [ ] **SC-009**: New users understand features within 2 minutes

### Edge Case Handling

**Implementation Requirements**:
1. **Already completed task**: Allow re-completing (idempotent, no error)
2. **Very long descriptions (1000+ chars)**: Accept and store (no truncation in Phase 1)
3. **Empty task list + List operation**: Display "No tasks found"
4. **Extreme ID numbers (999999)**: Support without issues (int has no practical limit)
5. **Special characters/emojis**: Support via UTF-8 encoding
6. **Rapid operations**: No artificial delays (instant menu return)
7. **Empty description**: Reject with error "Description cannot be empty"

## Dependencies & Risk Analysis

### External Dependencies

**Python Runtime**:
- Requirement: Python 3.13+
- Risk: Users on older Python versions
- Mitigation: Document requirement clearly, UV manages runtime

**UV Package Manager**:
- Requirement: UV installed for project setup
- Risk: Users unfamiliar with UV
- Mitigation: Provide installation instructions

**Standard Library Only**:
- No external packages required
- Risk: Minimal (stdlib is stable)

### Internal Dependencies

**Spec Document**:
- Must reference `specs/002-cli-todo-app/spec.md` in code comments
- All functional requirements (FR-001 to FR-022) must be implemented

**Constitution Compliance**:
- Type hints mandatory (constitution principle II)
- In-memory storage only (constitution principle IV)
- Clean code standards (constitution principle V)

## Non-Functional Requirements

### Performance

**Target Metrics** (from spec SC):
- Operation response time: < 1 second
- Full workflow time: < 30 seconds
- Support 100+ consecutive operations

**Implementation Strategy**:
- Dict lookup: O(1) for get/complete/delete operations
- List all tasks: O(n) acceptable for < 1000 tasks
- No expensive operations in main loop

### Code Quality

**Type Safety**:
- 100% type coverage (all functions/methods typed)
- Use `mypy` for type checking (optional dev dependency)

**Readability**:
- Docstrings for all classes and public methods
- Clear variable names (task_manager, not tm)
- Consistent formatting (consider black or ruff)

**Maintainability**:
- Clear separation of concerns (models, services, UI, main)
- No magic numbers (use named constants)
- DRY principle (extract common error handling)

### Error Handling

**User Input Validation**:
- Menu choice: Validate 1-5 range
- Task ID: Validate numeric, check existence
- Description: Validate non-empty

**Error Recovery**:
- All errors return to main menu (no crashes)
- Clear error messages guide user correction
- stderr for errors, stdout for normal output

## Future Considerations

**Phase 2 Migration Path** (Out of scope for current plan):
- TaskManager could use repository pattern for DB abstraction
- Task model could map to ORM/database schema
- CLI could be replaced with GUI/web interface
- Current architecture supports these extensions

**Testing Infrastructure**:
- Current architecture is testable (separated logic from I/O)
- Can add pytest later without refactoring

**Configuration**:
- Could externalize constants to config file
- Not needed for Phase 1 scope

## Acceptance Criteria

**Plan Completeness** - This plan is considered complete when:
- [x] All constitution principles addressed
- [x] Project structure defined
- [x] Data model specified
- [x] Class responsibilities defined
- [x] Implementation sequence outlined
- [x] Execution command documented
- [x] Edge cases planned
- [x] Type hints strategy defined

**Implementation Ready** - Ready to generate tasks.md when:
- [x] Spec approved (specs/002-cli-todo-app/spec.md exists)
- [x] Plan approved (this document reviewed)
- [x] All requirements mapped to architecture
- [x] Dependencies identified
- [x] Risk mitigation planned

**Next Step**: Generate `tasks.md` with concrete implementation tasks using `/sp.tasks` command.
