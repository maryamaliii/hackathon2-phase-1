"""Models package - exports Task class and constants."""

from .task import (
    Task,
    TaskStatus,
    STATUS_PENDING,
    STATUS_COMPLETED,
    ERROR_TASK_NOT_FOUND,
    ERROR_INVALID_INPUT,
    ERROR_INVALID_CHOICE,
    ERROR_EMPTY_DESCRIPTION,
)

__all__ = [
    "Task",
    "TaskStatus",
    "STATUS_PENDING",
    "STATUS_COMPLETED",
    "ERROR_TASK_NOT_FOUND",
    "ERROR_INVALID_INPUT",
    "ERROR_INVALID_CHOICE",
    "ERROR_EMPTY_DESCRIPTION",
]
