---
id: 002
title: CLI Todo App Implementation Plan
stage: plan
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5
feature: 002-cli-todo-app
branch: 002-cli-todo-app
user: Ubaid2116
command: /sp.plan
labels: ["plan", "architecture", "python", "cli", "task-manager", "dataclass"]
links:
  spec: specs/002-cli-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-cli-todo-app/plan.md
tests:
  - N/A (planning artifact)
---

## Prompt

# Implementation Plan: Phase 1 Console App

Based on `@specs/features/01-basic-console.md`, please create a step-by-step plan to implement the Todo Console App.

**Requirements for the Plan:**
1.  **Project Structure:** Create a `src` directory if it doesn't exist.
2.  **Data Model:** Define a simple `Task` class (or dictionary structure) with fields: `id`, `title`, `description`, `status`.
3.  **Logic:** Create a `TaskManager` class to handle adding, viewing, updating, and deleting tasks (CRUD operations).
4.  **Interface:** Create a `main.py` file that runs a `while` loop to accept user input (1. Add, 2. View, etc.) and call `TaskManager`.
5.  **Execution:** Ensure the app can be run via `uv run src/main.py`.

Please generate a high-level plan file (e.g., `specs/plans/01-phase1-plan.md`).

## Response snapshot

Created comprehensive implementation plan for CLI Todo Application following SDD methodology and constitution principles.

**Plan Location**: specs/002-cli-todo-app/plan.md

**Architecture Highlights**:

**Constitution Compliance** ✅:
- All 5 principles validated and passed
- Python 3.13+ with mandatory type hints
- Class-based architecture (Task, TaskManager)
- CLI-first interface with stdin/stdout
- In-memory storage (Dict[int, Task])
- Clean code separation (models, services, UI, main)

**Project Structure**:
```
src/
├── models/task.py          # Task dataclass (id, description, status)
├── services/task_manager.py # TaskManager (CRUD, ID management)
├── ui/cli.py               # CLI functions (display, input, errors)
└── main.py                 # Entry point (while loop, orchestration)
```

**Data Model Design**:
- Task: `@dataclass` with id (int), description (str), status (Literal["pending", "completed"])
- Storage: `Dict[int, Task]` for O(1) lookup
- ID Management: Auto-increment from 1, never reuse IDs (track next_id counter)

**Class Architecture**:
1. **Task** (src/models/task.py): Immutable data structure, no methods
2. **TaskManager** (src/services/task_manager.py): Business logic with 5 typed methods:
   - add_task(description: str) -> Task
   - get_all_tasks() -> List[Task]
   - get_task(task_id: int) -> Optional[Task]
   - complete_task(task_id: int) -> bool
   - delete_task(task_id: int) -> bool
3. **CLI** (src/ui/cli.py): Stateless UI functions for display and input
4. **Main** (src/main.py): While loop orchestration, route menu choices to handlers

**Error Handling Strategy**:
- Constants for error messages ("Task not found", "Invalid input", etc.)
- All errors return to main menu (no crashes)
- Validation: menu choice (1-5), numeric ID, non-empty description
- stderr for errors, stdout for normal output

**Edge Cases Planned**:
- Already completed tasks (allow re-complete, idempotent)
- Very long descriptions (accept 1000+ chars)
- Empty list operations (display "No tasks found")
- Extreme ID numbers (int supports 999999+)
- Special characters/emojis (UTF-8 support)
- Empty descriptions (reject with error)

**Implementation Sequence**:
1. Foundation: Task dataclass + constants
2. Business Logic: TaskManager class
3. UI Layer: CLI display/input functions
4. Orchestration: main.py while loop
5. Project Setup: pyproject.toml (UV config)

**Execution Command**: `uv run src/main.py`

**Success Criteria Mapped**:
- Operations < 1 second (Dict O(1) lookup)
- 100+ consecutive operations (no memory leaks)
- Full workflow < 30 seconds (efficient logic)
- IDs increment correctly (next_id counter)

## Outcome

- ✅ Impact: Complete architecture plan ready for task generation; all constitution principles satisfied
- 🧪 Tests: Testable architecture (separated logic from I/O) - testing optional for Phase 1
- 📁 Files: Created specs/002-cli-todo-app/plan.md with full architecture design
- 🔁 Next prompts: Ready for /sp.tasks to generate concrete implementation tasks
- 🧠 Reflection: Plan translates spec requirements into Python architecture - dataclass for Task, class-based TaskManager, separated UI concerns follow clean code principles; type hints throughout ensures constitution compliance

## Evaluation notes (flywheel)

- Failure modes observed: None - planning successful with constitution validation
- Graders run and results (PASS/FAIL): Constitution check PASS (all 5 principles), Architecture design PASS (clear separation of concerns, typed interfaces)
- Prompt variant (if applicable): User requested Task with id/title/description/status but spec only has id/description/status - plan follows spec (no title field)
- Next experiment (smallest change to try): Generate tasks.md to validate if plan is detailed enough for concrete implementation steps
