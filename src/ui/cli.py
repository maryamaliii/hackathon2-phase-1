"""
CLI interface functions for Todo Application.

Spec Reference: specs/002-cli-todo-app/spec.md
- FR-011 to FR-015: Menu display and user input
- FR-014: Clear prompts for user input

Enhanced with colors and attractive formatting
"""

import sys
from typing import List, Optional
from src.models import Task, ERROR_INVALID_INPUT


# ANSI Color codes for attractive CLI
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


def display_menu() -> None:
    """
    Display the main menu with numbered options.

    Spec Reference: FR-011, FR-015
    """
    print("\n" + "=" * 50)
    print(f"{Colors.BOLD}{Colors.CYAN}✨ TODO APP - YOUR TASK MANAGER ✨{Colors.RESET}")
    print("=" * 50)
    print(f"{Colors.GREEN}📝 1.{Colors.RESET} Add Task")
    print(f"{Colors.BLUE}📋 2.{Colors.RESET} List Tasks")
    print(f"{Colors.YELLOW}✅ 3.{Colors.RESET} Complete Task")
    print(f"{Colors.RED}🗑️  4.{Colors.RESET} Delete Task")
    print(f"{Colors.HEADER}🚪 5.{Colors.RESET} Exit")
    print("=" * 50)


def get_menu_choice() -> str:
    """
    Get user's menu choice.

    Returns:
        User input as string

    Spec Reference: FR-014
    """
    return input(f"{Colors.BOLD}{Colors.CYAN}Enter your choice ➜ {Colors.RESET}").strip()


def display_tasks(tasks: List[Task]) -> None:
    """
    Display all tasks in attractive table format.

    Args:
        tasks: List of tasks to display

    Spec Reference: FR-006, Edge Case: empty list
    """
    if not tasks:
        print(f"\n{Colors.YELLOW}📭 No tasks found!{Colors.RESET}")
        print(f"{Colors.CYAN}💡 Tip: Add your first task using option 1{Colors.RESET}\n")
        return

    print(f"\n{Colors.BOLD}{Colors.HEADER}{'─' * 70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN} {'ID':<5} │ {'DESCRIPTION':<35} │ {'STATUS':<12}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.HEADER}{'─' * 70}{Colors.RESET}")

    for task in tasks:
        # Color code based on status
        if task.status == "completed":
            status_icon = f"{Colors.GREEN}✓ Completed{Colors.RESET}"
            desc_color = Colors.CYAN
        else:
            status_icon = f"{Colors.YELLOW}⏳ Pending{Colors.RESET}"
            desc_color = Colors.BOLD

        # Truncate long descriptions
        description = task.description[:35] if len(task.description) > 35 else task.description

        print(f" {Colors.BOLD}{task.id:<5}{Colors.RESET} │ {desc_color}{description:<35}{Colors.RESET} │ {status_icon}")

    print(f"{Colors.BOLD}{Colors.HEADER}{'─' * 70}{Colors.RESET}")
    print(f"{Colors.CYAN}📊 Total Tasks: {len(tasks)} | ✅ Completed: {sum(1 for t in tasks if t.status == 'completed')} | ⏳ Pending: {sum(1 for t in tasks if t.status == 'pending')}{Colors.RESET}\n")


def get_task_description() -> str:
    """
    Prompt user for task description.

    Returns:
        Task description entered by user

    Spec Reference: FR-001, FR-014
    """
    return input(f"{Colors.GREEN}📝 Enter task description ➜ {Colors.RESET}").strip()


def get_task_id() -> Optional[int]:
    """
    Prompt user for task ID with validation.

    Returns:
        Task ID as integer if valid, None if invalid input

    Spec Reference: FR-007, FR-008, FR-020 (error handling)
    """
    try:
        task_id_input = input(f"{Colors.YELLOW}🔢 Enter task ID ➜ {Colors.RESET}").strip()
        return int(task_id_input)
    except ValueError:
        display_message(f"❌ {ERROR_INVALID_INPUT}", is_error=True)
        return None


def display_message(message: str, is_error: bool = False) -> None:
    """
    Display a message to the user with appropriate formatting.

    Args:
        message: Message text to display
        is_error: If True, print to stderr with red color; otherwise stdout with green

    Spec Reference: Constitution Principle III (stderr for errors)
    """
    if is_error:
        print(f"{Colors.RED}{message}{Colors.RESET}", file=sys.stderr)
    else:
        print(f"{Colors.GREEN}{message}{Colors.RESET}")


def display_welcome() -> None:
    """Display welcome banner on app start."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 50}")
    print("         🎯 WELCOME TO TODO APP 🎯")
    print(f"    Manage your tasks efficiently & beautifully!")
    print(f"{'=' * 50}{Colors.RESET}\n")


def display_goodbye() -> None:
    """Display goodbye message with style."""
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'=' * 50}")
    print(f"              👋 GOODBYE! SEE YOU SOON")
    print(f"{'=' * 50}{Colors.RESET}")
    print(f"{Colors.YELLOW}💾 Note: Your tasks are stored in-memory only")
    print(f"📝 They will be lost when you exit (Phase 1){Colors.RESET}\n")
