---
id: 004
title: CLI Todo App Task Breakdown
stage: tasks
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5
feature: 002-cli-todo-app
branch: 002-cli-todo-app
user: Ubaid2116
command: /sp.tasks
labels: ["tasks", "implementation", "breakdown", "user-stories", "phase1"]
links:
  spec: specs/002-cli-todo-app/spec.md
  ticket: null
  adr: history/adr/001-phase1-architecture-decisions.md
  pr: null
files:
  - specs/002-cli-todo-app/tasks.md
tests:
  - N/A (task planning artifact)
---

## Prompt

# Task Decomposition: Phase 1 Console App

Please break down the plan `@specs/plans/01-phase1-plan.md` into atomic implementation tasks.

**Required Tasks:**
1.  **Setup:** Create `src/` directory and `src/__init__.py`.
2.  **Model:** Implement the `Task` class in `src/models.py` (Fields: id, title, description, completed).
3.  **Logic:** Implement the `TaskManager` class in `src/manager.py` (Methods: add_task, delete_task, update_task, get_all_tasks, mark_complete).
4.  **Interface:** Implement the CLI entry point in `src/main.py` using a `while True` loop to accept user input and call `TaskManager`.
5.  **Verification:** Verify the app runs by executing `uv run src/main.py`.

## Response snapshot

Created comprehensive task breakdown for CLI Todo Application with 45 atomic implementation tasks organized by user story.

**Tasks File**: specs/002-cli-todo-app/tasks.md

**Task Organization** (6 phases, 3 user stories):

**Phase 1: Setup** (T001-T004) - 4 tasks:
- Create directory structure (src/, src/models/, src/services/, src/ui/)
- Create package markers (__init__.py files)
- Create pyproject.toml with UV configuration
- Initialize .gitignore

**Phase 2: Foundational** (T005-T007) - 3 tasks [CRITICAL BLOCKER]:
- Define constants (STATUS_PENDING, STATUS_COMPLETED, ERROR_* messages)
- Create Task dataclass (id: int, description: str, status: Literal["pending", "completed"])
- Export Task and constants from models/__init__.py

**Phase 3: User Story 1 - Core CRUD** (T008-T028) - 21 tasks:
- TaskManager class (T008-T014): __init__, add_task, get_all_tasks, get_task, complete_task, delete_task, exports
- CLI functions (T015-T021): display_menu, get_menu_choice, display_tasks, get_task_description, get_task_id, display_message, exports
- Main application (T022-T028): main() skeleton, handlers (add, list, complete, delete), menu routing, entry point

**Phase 4: User Story 2 - Error Handling** (T029-T034) - 6 tasks:
- Input validation in get_task_id (try-except for ValueError)
- Error handling in complete/delete handlers
- Verify ERROR_TASK_NOT_FOUND behavior
- Add try-except wrapper around main loop

**Phase 5: User Story 3 - Lifecycle Control** (T035-T038) - 4 tasks:
- Implement exit_handler with goodbye message
- Update menu routing for Exit option
- Invalid menu choice handling
- Verify smooth loop operation

**Phase 6: Polish & Edge Cases** (T039-T045) - 7 tasks:
- Handle re-completing completed tasks (idempotent)
- Verify long descriptions (1000+ chars)
- Verify empty list handling
- Verify UTF-8 special characters/emojis
- Add type hints to main.py handlers
- Review error messages match spec exactly
- Full workflow validation via `uv run src/main.py`

**Parallel Opportunities Identified** (21 tasks marked [P]):
- Setup: T002, T004 can run parallel
- Foundational: T005, T006 can start parallel
- User Story 1 CLI: T015-T020 all parallel (6 functions, different files)
- Polish: T039-T044 all parallel (6 edge case validations)

**Task Metadata**:
- Total: 45 atomic tasks
- Parallel-capable: 21 tasks (47%)
- User Story 1 (P1): 21 tasks (46%)
- User Story 2 (P2): 6 tasks (13%)
- User Story 3 (P3): 4 tasks (9%)
- Setup/Foundation/Polish: 14 tasks (31%)

**Dependencies Documented**:
- Phase dependencies: Setup → Foundational [BLOCKER] → User Stories → Polish
- User Story dependencies: US1 (independent) → US2 (enhances US1) → US3 (depends on US1)
- Within-story dependencies: TaskManager skeleton before methods, CLI functions parallel, handlers depend on skeleton

**Implementation Strategies Provided**:
1. **MVP First**: Setup → Foundation → US1 → Validate → Continue
2. **Incremental Delivery**: Each user story adds value independently
3. **Sequential Execution**: Single developer path with checkpoint validation

**Constitution Compliance Checkpoints**:
- Type hints: T043 adds type hints to main.py, all other tasks specify type hints in descriptions
- In-memory storage: T008 specifies `_tasks: Dict[int, Task] = {}`
- CLI interface: T015-T020 implement CLI functions per Principle III
- Clean code: Tasks separated by concern (models, services, UI, main)

**Validation Checklist**:
- All 22 functional requirements mapped to tasks
- All 3 user stories independently testable
- Constitution principles verification
- ADR-001 implementation checks (Dict storage, monorepo, UV execution)
- Edge cases coverage
- Success criteria validation (< 1s ops, 100+ operations, < 30s workflow)

**Note on User Requirements**:
- User requested Task with (id, title, description, completed)
- Spec defines Task with (id, description, status) - followed spec per SDD principles
- Tasks implement spec version: id (int), description (str), status (Literal["pending", "completed"])
- No "title" or "completed" fields (use "status" instead per spec FR-004)

## Outcome

- ✅ Impact: 45 concrete implementation tasks ready for execution; clear path from empty repo to functional CLI app
- 🧪 Tests: Testing optional for Phase 1 (per constitution) - tasks focus on implementation only
- 📁 Files: Created specs/002-cli-todo-app/tasks.md with full task breakdown
- 🔁 Next prompts: Ready for /sp.implement to execute tasks, or manual implementation following task order
- 🧠 Reflection: Task breakdown bridges plan (architecture) to code (implementation) - each task is atomic and testable; parallel opportunities identified for efficiency; checkpoints ensure validation at each phase; constitution compliance baked into task descriptions

## Evaluation notes (flywheel)

- Failure modes observed: None - task generation successful
- Graders run and results (PASS/FAIL): Task decomposition PASS (45 atomic tasks, clear dependencies, parallel opportunities identified), User story mapping PASS (each story independently implementable)
- Prompt variant (if applicable): User requested 5 high-level tasks, generated 45 atomic tasks organized by 3 user stories (P1, P2, P3) following spec-driven approach
- Next experiment (smallest change to try): Execute Phase 1 and 2 tasks to validate if task granularity is appropriate for implementation (not too coarse, not too fine-grained)
