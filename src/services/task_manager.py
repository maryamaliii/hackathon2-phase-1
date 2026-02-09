"""
TaskManager service for managing todo tasks.

Spec Reference: specs/002-cli-todo-app/spec.md
ADR Reference: history/adr/001-phase1-architecture-decisions.md
- Uses Dict[int, Task] for O(1) lookup (ADR-001 Decision 1)
- Auto-incrementing IDs starting from 1 (FR-002, FR-003)
"""

from typing import Dict, List, Optional
from src.models import Task, STATUS_PENDING, STATUS_COMPLETED


class TaskManager:
    """
    Manages a collection of tasks with CRUD operations.

    Uses in-memory dictionary storage per Constitution Principle IV
    and ADR-001. Provides O(1) lookup by task ID.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects
        _next_id: Counter for auto-incrementing task IDs
    """

    def __init__(self) -> None:
        """Initialize TaskManager with empty task storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, description: str) -> Task:
        """
        Create and add a new task.

        Args:
            description: Task description text

        Returns:
            The newly created Task object

        Raises:
            ValueError: If description is empty

        Spec Reference: FR-001, FR-002, FR-005
        """
        if not description or not description.strip():
            raise ValueError("Description cannot be empty")

        task = Task(
            id=self._next_id,
            description=description.strip(),
            status=STATUS_PENDING
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks sorted by ID.

        Returns:
            List of all tasks in ID order

        Spec Reference: FR-006
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by ID.

        Args:
            task_id: The task ID to look up

        Returns:
            Task if found, None otherwise

        Spec Reference: FR-007, FR-008 (used by complete and delete)
        """
        return self._tasks.get(task_id)

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id: The ID of the task to complete

        Returns:
            True if task was found and marked complete, False otherwise

        Spec Reference: FR-007, FR-009
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False

        task.status = STATUS_COMPLETED
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Permanently remove a task.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was found and deleted, False otherwise

        Spec Reference: FR-008, FR-010
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
