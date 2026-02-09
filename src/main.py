"""
CLI Todo Application - Main Entry Point

Spec Reference: specs/002-cli-todo-app/spec.md
Plan Reference: specs/002-cli-todo-app/plan.md
ADR Reference: history/adr/001-phase1-architecture-decisions.md

Phase 1: CLI Console Todo App with in-memory storage
"""

from src.services import TaskManager
from src.ui import (
    display_menu,
    get_menu_choice,
    display_tasks,
    get_task_description,
    get_task_id,
    display_message,
    display_welcome,
    display_goodbye,
)
from src.models import (
    ERROR_TASK_NOT_FOUND,
    ERROR_INVALID_CHOICE,
    ERROR_EMPTY_DESCRIPTION,
)


def add_task_handler(task_manager: TaskManager) -> None:
    """
    Handle adding a new task.

    Args:
        task_manager: TaskManager instance

    Spec Reference: FR-001, FR-002, FR-005
    """
    description = get_task_description()

    if not description:
        display_message(ERROR_EMPTY_DESCRIPTION, is_error=True)
        return

    try:
        task = task_manager.add_task(description)
        display_message(f"Task {task.id} added successfully")
    except ValueError as e:
        display_message(str(e), is_error=True)


def list_tasks_handler(task_manager: TaskManager) -> None:
    """
    Handle listing all tasks.

    Args:
        task_manager: TaskManager instance

    Spec Reference: FR-006
    """
    tasks = task_manager.get_all_tasks()
    display_tasks(tasks)


def complete_task_handler(task_manager: TaskManager) -> None:
    """
    Handle marking a task as completed.

    Args:
        task_manager: TaskManager instance

    Spec Reference: FR-007, FR-009, FR-016
    """
    task_id = get_task_id()

    if task_id is None:
        return  # Error already displayed by get_task_id

    if task_manager.complete_task(task_id):
        display_message(f"Task {task_id} marked as completed")
    else:
        display_message(ERROR_TASK_NOT_FOUND, is_error=True)


def delete_task_handler(task_manager: TaskManager) -> None:
    """
    Handle deleting a task.

    Args:
        task_manager: TaskManager instance

    Spec Reference: FR-008, FR-010, FR-017
    """
    task_id = get_task_id()

    if task_id is None:
        return  # Error already displayed by get_task_id

    if task_manager.delete_task(task_id):
        display_message(f"Task {task_id} deleted successfully")
    else:
        display_message(ERROR_TASK_NOT_FOUND, is_error=True)


def exit_handler() -> None:
    """
    Handle application exit.

    Spec Reference: FR-013, FR-022 (data loss on exit)
    """
    display_goodbye()


def main() -> None:
    """
    Main application loop.

    Implements continuous while loop that displays menu, handles user input,
    and routes to appropriate handlers. Exits only when user selects Exit.

    Spec Reference: FR-012, FR-013, FR-019
    """
    display_welcome()
    task_manager = TaskManager()

    try:
        while True:
            display_menu()
            choice = get_menu_choice()

            if choice == "1":
                add_task_handler(task_manager)
            elif choice == "2":
                list_tasks_handler(task_manager)
            elif choice == "3":
                complete_task_handler(task_manager)
            elif choice == "4":
                delete_task_handler(task_manager)
            elif choice == "5":
                exit_handler()
                break
            else:
                display_message(ERROR_INVALID_CHOICE, is_error=True)

    except KeyboardInterrupt:
        print("\n")
        exit_handler()
    except Exception as e:
        display_message(f"An unexpected error occurred: {e}", is_error=True)


if __name__ == "__main__":
    main()
