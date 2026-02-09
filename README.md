# Todo CLI Application - Phase 1

A command-line todo application built following Spec-Driven Development methodology.

## Overview

Phase 1 CLI Console Todo App with in-memory storage. This is the foundation for the "Evolution of Todo" project that will expand through multiple phases.

## Features

- ✅ Add tasks with auto-incrementing IDs (1, 2, 3...)
- ✅ List all tasks with ID, description, and status
- ✅ Mark tasks as completed
- ✅ Delete tasks permanently
- ✅ Continuous menu loop until explicit exit
- ✅ Robust error handling with clear messages
- ✅ In-memory storage (tasks lost on exit)

## Requirements

- Python 3.13+
- UV package manager

## Installation

```bash
# Install UV if not already installed
# See: https://github.com/astral-sh/uv

# Clone the repository
cd hackathon-2

# No additional dependencies needed (standard library only)
```

## Usage

Run the application:

```bash
uv run src/main.py
```

### Menu Options

1. **Add Task** - Create a new task with a description
2. **List Tasks** - Display all tasks with their status
3. **Complete Task** - Mark a task as completed by ID
4. **Delete Task** - Permanently remove a task by ID
5. **Exit** - Close the application (all data will be lost)

### Example Session

```
=== Todo App Menu ===
1. Add Task
2. List Tasks
3. Complete Task
4. Delete Task
5. Exit
Enter choice: 1
Enter task description: Buy groceries
Task 1 added successfully

=== Todo App Menu ===
1. Add Task
2. List Tasks
3. Complete Task
4. Delete Task
5. Exit
Enter choice: 2

============================================================
ID    | Description                    | Status
============================================================
1     | Buy groceries                  | pending
============================================================
```

## Project Structure

```
src/
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass and constants
├── services/
│   ├── __init__.py
│   └── task_manager.py  # Business logic (CRUD operations)
├── ui/
│   ├── __init__.py
│   └── cli.py           # CLI display and input functions
└── main.py              # Application entry point

specs/002-cli-todo-app/
├── spec.md              # Feature specification
├── plan.md              # Implementation plan
└── tasks.md             # Task breakdown

history/
├── adr/
│   └── 001-phase1-architecture-decisions.md
└── prompts/             # Development history
```

## Architecture

### Design Decisions (ADR-001)

1. **In-Memory Storage**: Uses `Dict[int, Task]` for O(1) lookup performance
2. **Monorepo Structure**: Single repository for all phases
3. **UV Package Manager**: Fast dependency resolution and environment management

### Key Components

- **Task**: Dataclass with `id`, `description`, `status` fields
- **TaskManager**: Manages task collection with CRUD operations
- **CLI Functions**: Separated UI layer for display and input
- **Main Loop**: Orchestrates user interaction and business logic

## Constitution Compliance

This implementation follows the Hackathon II Constitution (v1.0.0):

- ✅ **Spec-Driven Development**: Implementation based on approved spec
- ✅ **Python Best Practices**: Type hints on all functions
- ✅ **CLI-First Interface**: Console interface with stdin/stdout
- ✅ **In-Memory Storage**: No database or file persistence (Phase 1)
- ✅ **Clean Code**: Separated concerns (models, services, UI, main)

## Specification

See `specs/002-cli-todo-app/spec.md` for complete functional requirements.

**Key Requirements**:
- Auto-incrementing integer IDs starting from 1
- IDs never reused (continue incrementing even after deletions)
- Status: "pending" (default) or "completed"
- "Task not found" error for invalid IDs
- Empty list displays "No tasks found"

## Testing

Manual testing scenarios documented in `test_run.txt`.

**Test Coverage**:
- ✅ Add, list, complete, delete operations
- ✅ ID auto-increment and uniqueness
- ✅ Error handling (invalid IDs, non-numeric input, invalid menu)
- ✅ Edge cases (empty list, long descriptions, special characters)
- ✅ Continuous loop and clean exit

## Future Phases

- **Phase 2**: Next.js frontend + FastAPI backend
- **Phase 3**: Database integration (PostgreSQL)
- **Phase 4**: Containerization (Docker) and orchestration (Kubernetes)

## License

Hackathon II Project - Educational Purpose

## Documentation

- **Specification**: `specs/002-cli-todo-app/spec.md`
- **Implementation Plan**: `specs/002-cli-todo-app/plan.md`
- **Task Breakdown**: `specs/002-cli-todo-app/tasks.md`
- **Architecture Decisions**: `history/adr/001-phase1-architecture-decisions.md`
- **Constitution**: `.specify/memory/constitution.md`
