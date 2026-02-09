"""UI package - exports CLI interface functions."""

from .cli import (
    display_menu,
    get_menu_choice,
    display_tasks,
    get_task_description,
    get_task_id,
    display_message,
    display_welcome,
    display_goodbye,
)

__all__ = [
    "display_menu",
    "get_menu_choice",
    "display_tasks",
    "get_task_description",
    "get_task_id",
    "display_message",
    "display_welcome",
    "display_goodbye",
]
