"""
Task model for CLI Todo Application.

Spec Reference: specs/002-cli-todo-app/spec.md
- FR-002: Auto-incrementing integer IDs
- FR-004: Status must be "pending" or "completed"
- FR-005: New tasks default to "pending"
"""

from dataclasses import dataclass
from typing import Literal

# Type alias for task status
TaskStatus = Literal["pending", "completed"]

# Status constants
STATUS_PENDING: TaskStatus = "pending"
STATUS_COMPLETED: TaskStatus = "completed"

# Error message constants (per spec FR-016, FR-017, FR-020)
ERROR_TASK_NOT_FOUND = "Task not found"
ERROR_INVALID_INPUT = "Invalid input. Please enter a number"
ERROR_INVALID_CHOICE = "Invalid choice. Please enter 1-5"
ERROR_EMPTY_DESCRIPTION = "Description cannot be empty"


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique integer identifier (auto-incremented by TaskManager)
        description: Task description text
        status: Current status ("pending" or "completed")

    Spec Reference: FR-001 to FR-010
    """
    id: int
    description: str
    status: TaskStatus
