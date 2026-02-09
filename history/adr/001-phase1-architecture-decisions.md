# ADR-001: Phase 1 CLI Todo App Architecture

> **Scope**: Documents foundational architecture decisions for Phase 1 CLI application that establish patterns for future evolution to cloud-native distributed system (Phase 2+).

- **Status:** Accepted
- **Date:** 2026-01-02
- **Feature:** 002-cli-todo-app
- **Context:** Starting Phase 1 of "Evolution of Todo" project - building a console-based todo application that will evolve through multiple phases: Phase 1 (CLI), Phase 2 (Web Frontend + API Backend), Phase 3 (Database), Phase 4 (Containerization). Need to establish architecture patterns that support this evolution while delivering immediate value.

<!-- Significance checklist (ALL must be true to justify this ADR)
     ✅ 1) Impact: Long-term - establishes storage pattern, project structure, and tooling for entire project evolution
     ✅ 2) Alternatives: Multiple options (in-memory vs file, monorepo vs multi-repo, UV vs pip/poetry, dict vs list storage)
     ✅ 3) Scope: Cross-cutting - affects data layer, project organization, dependency management, and future migration paths
-->

## Decision

We adopt a **Phase 1 foundation architecture** consisting of three clustered decisions:

### 1. In-Memory Storage with Dictionary-Based Repository Pattern

**Decision**: Use Python `Dict[int, Task]` for in-memory task storage with TaskManager class abstracting storage operations.

**Rationale**:
- **Constitution Mandate**: Phase 1 explicitly requires in-memory storage only—NO databases (Constitution Principle IV)
- **Focus on CRUD Logic**: Eliminates database setup complexity, allowing focus on core Create/Read/Update/Delete operations
- **Migration Path**: TaskManager repository pattern enables seamless Phase 3 database migration (swap Dict for ORM/database without changing business logic)
- **Performance**: O(1) lookup by task ID, suitable for < 1000 tasks per session (spec assumption A-005)
- **Type Safety**: `Dict[int, Task]` provides clear type hints, better IDE support than plain lists

**Implementation**:
```python
# src/services/task_manager.py
class TaskManager:
    _tasks: Dict[int, Task]  # Key = ID, Value = Task
    _next_id: int            # Auto-increment counter
```

### 2. Monorepo Structure with `/src` and `/specs` Separation

**Decision**: Organize all project artifacts in a single repository with dedicated directories: `/src` for source code, `/specs` for documentation.

**Rationale**:
- **Future Complexity**: Phase 2 introduces Next.js frontend and FastAPI backend - monorepo handles multiple applications in single context without repository fragmentation
- **SDD Workflow**: Constitution requires Specify → Plan → Implement workflow - `/specs` centralizes all planning artifacts (spec.md, plan.md, tasks.md)
- **Constitution Alignment**: Tech Stack Requirements explicitly mandate "Monorepo structure for multi-phase evolution" with `/specs` and `/src` directories
- **Avoids Refactoring**: Prevents reorganization when adding frontend/backend in Phase 2
- **Traceability**: Keeps implementation (`/src`) and specifications (`/specs`) in sync within same repository

**Implementation**:
```
/
├── specs/
│   └── 002-cli-todo-app/        # Feature specifications
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
├── src/                          # Phase 1 Python code
│   ├── models/
│   ├── services/
│   ├── ui/
│   └── main.py
├── history/
│   ├── adr/                      # Architecture decisions
│   └── prompts/                  # Prompt history records
└── pyproject.toml
```

**Future Evolution Path**:
- Phase 2: Add `/frontend` (Next.js) and `/backend` (FastAPI) directories
- Phase 3: `/backend` integrates database (TaskManager swaps Dict for database)
- Phase 4: Add `/infrastructure` for Docker/Helm

### 3. UV Package Manager for Dependency Management

**Decision**: Use `uv` for all Python dependency management, virtual environment creation, and package installation.

**Rationale**:
- **Constitution Requirement**: Tech Stack Requirements explicitly mandate "UV MUST be used for all package installation and virtual environment management"
- **Performance**: UV provides faster dependency resolution than pip or poetry (Rust-based implementation)
- **Reproducibility**: Constitution requires "Dependency versions MUST be pinned for reproducibility" - UV handles this via `pyproject.toml`
- **Standard Compliance**: PEP 621 compliant (pyproject.toml standard)
- **Future Phases**: Consistent tooling across Phase 1 (Python CLI), Phase 2 (Python backend), and beyond

**Implementation**:
- Dependencies declared in `pyproject.toml`
- Execution: `uv run src/main.py` (per spec requirement)
- Virtual environment: `uv venv` (automatic isolation)

## Consequences

### Positive

**In-Memory Storage**:
- ✅ Fast development iteration (no database setup overhead)
- ✅ Simple testing (no fixtures, migrations, or teardown)
- ✅ Clear migration path via repository pattern abstraction
- ✅ Meets all Phase 1 success criteria (SC-001 to SC-009)

**Monorepo Structure**:
- ✅ Single source of truth for all project phases
- ✅ Unified versioning and release process
- ✅ Easier cross-cutting changes (e.g., shared types in Phase 2)
- ✅ Simplified CI/CD (single pipeline for all components)
- ✅ Specification and code stay in sync (same repository)

**UV Package Manager**:
- ✅ 10-100x faster dependency resolution than pip
- ✅ Built-in virtual environment management
- ✅ Deterministic builds (lock file support)
- ✅ Single tool for all Python needs (replaces pip + venv + virtualenv)
- ✅ Modern Python tooling (PEP 621 compliant)

### Negative

**In-Memory Storage**:
- ⚠️ Data loss on application exit (acceptable for Phase 1, documented in spec OS-001)
- ⚠️ No multi-session persistence (requires re-adding tasks each run)
- ⚠️ Limited scalability (< 1000 tasks per session, spec assumption A-005)
- ⚠️ Migration required in Phase 3 (mitigated by repository pattern)

**Monorepo Structure**:
- ⚠️ Larger repository size as project grows (mitigated by tooling)
- ⚠️ Potential for tighter coupling between phases if not disciplined
- ⚠️ Requires clear directory boundaries (enforced by constitution)
- ⚠️ IDE may load all code even when working on single phase

**UV Package Manager**:
- ⚠️ Newer tool with smaller ecosystem than pip/poetry
- ⚠️ Team must install UV (learning curve for new tool)
- ⚠️ Less mature than pip (though rapidly evolving)
- ⚠️ Some pip packages may have compatibility issues (rare)

## Alternatives Considered

### Alternative 1: File-Based Persistence (JSON/CSV)

**Option**: Store tasks in local JSON/CSV file, read on startup, write on each operation.

**Why Rejected**:
- ❌ **Constitution Violation**: Phase 1 explicitly mandates "in-memory data structures only—NO databases" and "Data persistence is OUT OF SCOPE for Phase 1"
- ❌ Adds complexity (file I/O, error handling, corruption recovery)
- ❌ Slower operations (disk writes after each add/complete/delete)
- ❌ Would need removal in Phase 3 database migration anyway

**When to Reconsider**: Never for Phase 1 (constitution violation). Consider in Phase 2 as optional backup mechanism if database unavailable.

### Alternative 2: List-Based Storage (`List[Task]`)

**Option**: Use Python list instead of dictionary, search by iterating to find task by ID.

**Why Rejected**:
- ❌ O(n) lookup performance vs O(1) for Dict (violates SC-004: "return to menu within 1 second")
- ❌ ID lookup requires iteration: `next((t for t in tasks if t.id == task_id), None)`
- ❌ Delete operation requires list reconstruction
- ❌ Less clear intent (why iterate when ID is natural key?)

**When to Reconsider**: If tasks must maintain custom ordering beyond ID (not in current spec).

### Alternative 3: Multi-Repo Structure

**Option**: Separate repositories for CLI app, future frontend, future backend.

**Why Rejected**:
- ❌ Constitution explicitly mandates "Monorepo structure for multi-phase evolution"
- ❌ Complicates specification tracking (specs split across repos)
- ❌ Harder to share types/models between frontend and backend in Phase 2
- ❌ Multiple CI/CD pipelines, version coordination complexity
- ❌ Violates SDD principle of keeping specs and code together

**When to Reconsider**: If team size exceeds 20+ developers with completely independent components.

### Alternative 4: Pip/Poetry for Dependency Management

**Option**: Use traditional pip or Poetry instead of UV.

**Why Rejected**:
- ❌ **Constitution Requirement**: "UV MUST be used for all package installation and virtual environment management"
- ❌ Pip lacks deterministic dependency resolution (security risk)
- ❌ Poetry slower than UV (5-10x in benchmarks)
- ❌ Mixing tools (pip + venv) vs single tool (uv)

**When to Reconsider**: If UV shows critical bugs or lacks necessary functionality (not observed).

## References

- **Feature Spec**: `specs/002-cli-todo-app/spec.md`
- **Implementation Plan**: `specs/002-cli-todo-app/plan.md`
- **Constitution**: `.specify/memory/constitution.md` (v1.0.0)
  - Principle IV: In-Memory Storage (Phase 1)
  - Tech Stack: Monorepo structure, UV requirement
- **Related ADRs**: None (first ADR for project)
- **Spec Requirements**:
  - FR-021: "Task data MUST be stored in-memory during the application session"
  - FR-022: "All tasks MUST be lost when the application exits"
  - OS-001: "Data persistence to files or databases (Phase 1 uses in-memory storage only per constitution)"
  - A-005: "The application will be used for managing a reasonable number of tasks (under 1000 tasks per session)"

## Migration Notes

**Phase 2 (Web Frontend + API Backend)**:
- Add `/frontend` and `/backend` directories to monorepo
- TaskManager remains in `/backend/src/services/task_manager.py`
- Frontend calls backend API (Task model shared via API contracts)
- In-memory storage continues in backend until Phase 3

**Phase 3 (Database Integration)**:
- TaskManager swaps `Dict[int, Task]` for SQLAlchemy/Prisma ORM
- Public interface (`add_task`, `get_task`, etc.) remains unchanged
- Task model maps to database schema
- Migration scripts initialize database with schema

**Phase 4 (Containerization)**:
- Monorepo structure supports multi-container deployment
- Single repository produces multiple Docker images (frontend, backend)
- Helm charts in `/infrastructure` reference both images

## Approval

- **Proposed By**: AI Agent (Claude Sonnet 4.5)
- **Reviewed By**: User (Ubaid2116)
- **Approved**: 2026-01-02
- **Status**: Accepted for Phase 1 implementation
