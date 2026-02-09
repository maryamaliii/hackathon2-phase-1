<!--
=============================================================================
SYNC IMPACT REPORT
=============================================================================
Version Change: [Initial Template] → 1.0.0
Rationale: Initial constitution creation for Hackathon II project (MINOR version - first complete constitution)

Modified Principles:
- All principles newly defined (replacing template placeholders)

Added Sections:
- I. Spec-Driven Development (SDD Mandate)
- II. Python Best Practices
- III. CLI-First Interface
- IV. In-Memory Storage (Phase 1)
- V. Clean Code Standards
- Tech Stack Requirements
- Development Workflow

Removed Sections:
- None (template placeholders replaced)

Templates Requiring Updates:
- ✅ .specify/templates/plan-template.md (Constitution Check section aligns)
- ✅ .specify/templates/spec-template.md (Requirements align with SDD principles)
- ✅ .specify/templates/tasks-template.md (Task organization aligns with user story structure)

Follow-up TODOs:
- None - all placeholders resolved

=============================================================================
-->

# Hackathon II: Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (SDD Mandate)

**NON-NEGOTIABLE**: Implementation code MUST NOT be written without an approved specification
in the `/specs` folder.

**Workflow Requirements**:
- Every feature MUST follow the sequence: Specify → Plan → Implement
- Specifications MUST be reviewed and approved before implementation begins
- All implementation work MUST reference the corresponding spec file
- Deviations from the spec MUST be documented and re-approved

**Rationale**: SDD ensures clarity of requirements, enables parallel planning and implementation,
reduces rework, and maintains traceability between requirements and code.

### II. Python Best Practices

**Language Standard**: Python 3.13+

**Type Safety Requirements**:
- All function signatures MUST include type hints for parameters and return values
- Complex data structures MUST use `typing` module annotations (Dict, List, Optional, etc.)
- Type checking MUST pass without errors before code review

**Code Organization**:
- Business logic MUST be encapsulated in classes (e.g., TaskManager, TodoService)
- Functions MUST be single-purpose with clear, descriptive names
- Magic numbers and strings MUST be defined as named constants
- Module structure MUST follow single responsibility principle

**Rationale**: Type hints catch bugs early, improve IDE support, and serve as inline
documentation. Clean organization enables testing, maintenance, and team collaboration.

### III. CLI-First Interface

**Interface Requirement**: Phase 1 MUST implement a Console/CLI (Command Line Interface)

**Design Principles**:
- All user interactions happen via command-line arguments and stdin
- Output MUST be clear, human-readable text to stdout
- Errors MUST be reported to stderr with actionable messages
- Commands MUST follow standard CLI conventions (--help, --version, etc.)

**Rationale**: CLI interfaces are fast to develop, easy to test, scriptable, and serve as
foundation for future GUI/web interfaces. They enable automation and integration testing.

### IV. In-Memory Storage (Phase 1)

**Storage Constraint**: Phase 1 MUST use in-memory data structures only—NO databases

**Implementation Requirements**:
- All todo items stored in Python data structures (lists, dicts, dataclasses)
- Data persistence is OUT OF SCOPE for Phase 1
- Storage design MUST anticipate future database migration but not implement it
- Data models MUST be defined independently of storage mechanism

**Rationale**: In-memory storage accelerates development, simplifies testing, and allows
focus on business logic. Clean separation enables seamless database integration in Phase 2.

### V. Clean Code Standards

**Code Quality Requirements**:
- Follow Clean Code principles (Robert C. Martin): meaningful names, small functions,
  clear intent
- Functions MUST do one thing and do it well (Single Responsibility Principle)
- Code MUST be self-documenting; comments explain "why," not "what"
- Duplication MUST be eliminated through abstraction where it improves clarity

**Testing Philosophy**:
- While TDD is not mandatory for Phase 1, code MUST be written to be testable
- Business logic MUST be separated from I/O for unit testing
- Integration points MUST be clearly defined for future testing

**Rationale**: Clean code reduces bugs, accelerates onboarding, enables refactoring, and
makes the codebase maintainable as it grows through phases.

## Tech Stack Requirements

**Dependency Management**: UV (Python package manager)
- All dependencies MUST be declared in `pyproject.toml`
- UV MUST be used for all package installation and virtual environment management
- Dependency versions MUST be pinned for reproducibility

**Project Type**: Monorepo structure for multi-phase evolution
- `/specs`: All specification documents (features, architecture, plans)
- `/src`: Python source code for Phase 1 CLI application
- Future phases will add `/frontend`, `/backend`, `/mobile` as needed

**Development Tools**:
- Linting and formatting tools MUST be configured (ruff, black, or equivalent)
- Code MUST pass linting before commits
- Pre-commit hooks SHOULD be used to enforce standards

## Development Workflow

**Specification Process**:
1. Feature requirements gathered and documented in `/specs/<feature-name>/spec.md`
2. Architecture and implementation plan created in `/specs/<feature-name>/plan.md`
3. Detailed tasks generated in `/specs/<feature-name>/tasks.md`
4. User approval obtained before implementation begins

**Implementation Process**:
1. Create feature branch from main: `git checkout -b <feature-name>`
2. Implement according to approved spec and tasks
3. Ensure code meets all constitution principles
4. Submit for review with reference to spec document
5. Merge only after review approval

**Quality Gates**:
- All code MUST include type hints
- All code MUST pass linting
- All code MUST reference the originating spec
- Breaking changes to spec MUST be documented and re-approved

## Governance

**Authority**: This constitution supersedes all other development practices and preferences.

**Compliance**: All code reviews, pull requests, and architecture decisions MUST verify
compliance with these principles.

**Amendment Process**:
1. Proposed changes MUST be documented with rationale
2. Team consensus MUST be achieved before amendments
3. Version number MUST be incremented following semantic versioning:
   - MAJOR: Breaking changes to core principles or workflow
   - MINOR: New principles added or expanded guidance
   - PATCH: Clarifications, wording improvements, typo fixes
4. All dependent templates and documentation MUST be updated to reflect changes

**Complexity Justification**: Any violation of these principles (e.g., adding a database in
Phase 1, skipping specs) MUST be explicitly justified in writing with:
- Why the violation is necessary
- What simpler alternatives were considered and rejected
- How the violation will be mitigated or corrected

**Runtime Guidance**: For development workflow and agent-specific guidance, refer to
`CLAUDE.md` in the repository root.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
