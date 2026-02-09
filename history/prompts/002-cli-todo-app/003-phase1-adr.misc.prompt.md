---
id: 003
title: Phase 1 Architecture Decision Record
stage: misc
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5
feature: 002-cli-todo-app
branch: 002-cli-todo-app
user: Ubaid2116
command: /sp.adr
labels: ["adr", "architecture", "in-memory-storage", "monorepo", "uv", "phase1"]
links:
  spec: specs/002-cli-todo-app/spec.md
  ticket: null
  adr: history/adr/001-phase1-architecture-decisions.md
  pr: null
files:
  - history/adr/001-phase1-architecture-decisions.md
tests:
  - N/A (documentation artifact)
---

## Prompt

# ADR 001: Phase 1 Architecture Decisions

## Context
We are starting Phase 1 of the "Evolution of Todo" project. We need to establish a foundation that allows us to evolve from a simple console app into a cloud-native distributed system.

## Decisions

### 1. In-Memory Storage (Phase 1)
* **Decision:** Use a Python list/dictionary to store tasks in memory.
* [cite_start]**Reason:** Phase 1 requirements strictly specify an "In-Memory Console App"[cite: 92]. This allows us to focus on the core CRUD logic (Create, Read, Update, Delete) without the overhead of database connectivity setup this early.

### 2. Monorepo Structure
* **Decision:** specific source code directory (`/src`) and specs directory (`/specs`) within the root.
* [cite_start]**Reason:** The Hackathon guide recommends a Monorepo to handle the future complexity of Phase 2 (Next.js Frontend + FastAPI Backend) in a single context[cite: 170, 405]. This avoids refactoring the folder structure later.

### 3. UV Package Manager
* **Decision:** Use `uv` for dependency management.
* [cite_start]**Reason:** It is explicitly required by the Hackathon tech stack [cite: 99] and provides faster environment resolution than pip/poetry.

## Response snapshot

Created comprehensive Architecture Decision Record (ADR-001) documenting Phase 1 architectural foundations.

**ADR Location**: history/adr/001-phase1-architecture-decisions.md

**Decisions Documented** (3 clustered decisions):

**1. In-Memory Storage with Dictionary-Based Repository Pattern**:
- **Decision**: Use `Dict[int, Task]` for task storage with TaskManager abstraction
- **Rationale**: Constitution mandate (Principle IV), focuses on CRUD logic, O(1) lookup performance, enables Phase 3 database migration via repository pattern
- **Implementation**: TaskManager class with `_tasks: Dict[int, Task]` and `_next_id: int` counter
- **Positive**: Fast development, simple testing, clear migration path, meets all success criteria
- **Negative**: Data loss on exit (acceptable), no multi-session persistence, < 1000 task limit

**2. Monorepo Structure with `/src` and `/specs` Separation**:
- **Decision**: Single repository with dedicated directories for code, specs, history
- **Rationale**: Phase 2 complexity (frontend + backend), SDD workflow support, constitution alignment, avoids refactoring
- **Implementation**: `/specs` for documentation, `/src` for Phase 1 code, `/frontend` and `/backend` for Phase 2
- **Positive**: Single source of truth, unified versioning, easier cross-cutting changes, spec-code sync
- **Negative**: Larger repo size, potential coupling, requires directory discipline

**3. UV Package Manager for Dependency Management**:
- **Decision**: Use UV for all Python dependency management
- **Rationale**: Constitution requirement, 10-100x faster than pip, reproducibility, PEP 621 compliance
- **Implementation**: Dependencies in pyproject.toml, execution via `uv run src/main.py`
- **Positive**: Fast resolution, built-in venv, deterministic builds, modern tooling
- **Negative**: Newer tool, team learning curve, smaller ecosystem than pip

**Alternatives Considered** (4 rejected options):
1. File-based persistence (JSON/CSV) - Rejected: Constitution violation, added complexity
2. List-based storage (`List[Task]`) - Rejected: O(n) lookup vs O(1), slower performance
3. Multi-repo structure - Rejected: Constitution mandate, complicates spec tracking
4. Pip/Poetry - Rejected: Constitution requirement, slower than UV

**Significance Validation** ✅:
- Impact: Long-term (establishes patterns for entire project evolution)
- Alternatives: Multiple options evaluated with tradeoffs
- Scope: Cross-cutting (affects data layer, project organization, tooling)

**Migration Notes**:
- Phase 2: Add /frontend and /backend directories, TaskManager moves to backend
- Phase 3: Swap Dict for ORM/database, public interface unchanged
- Phase 4: Monorepo produces multiple Docker images

**References**:
- Feature spec: specs/002-cli-todo-app/spec.md
- Implementation plan: specs/002-cli-todo-app/plan.md
- Constitution v1.0.0: Principle IV (in-memory), Tech Stack (monorepo, UV)
- Spec requirements: FR-021, FR-022, OS-001, A-005

## Outcome

- ✅ Impact: Architectural foundation documented for Phase 1-4 evolution; decisions traceable and justified
- 🧪 Tests: N/A (documentation artifact)
- 📁 Files: Created history/adr/001-phase1-architecture-decisions.md
- 🔁 Next prompts: Ready for /sp.tasks to generate implementation tasks based on plan + ADR
- 🧠 Reflection: ADR groups 3 related decisions (storage, structure, tooling) into single document per template guidance - captures constitution requirements and provides migration path for future phases; alternatives section documents rejected options with clear rationale

## Evaluation notes (flywheel)

- Failure modes observed: None - ADR creation successful with significance validation
- Graders run and results (PASS/FAIL): Significance checklist PASS (impact + alternatives + scope all true), Constitution alignment PASS (all 3 decisions reference constitution principles)
- Prompt variant (if applicable): User provided decisions upfront with citations - ADR expanded these into full format with consequences and alternatives
- Next experiment (smallest change to try): Validate if ADR provides sufficient architectural guidance when generating tasks.md
