"""
main.py
-------
Entry point for the Task Management System.

Directory layout expected:
    project/
    ├── main.py                ← this file
    └── task_manager/
        ├── __init__.py
        ├── task_utils.py
        └── validation.py

Run with:
    python main.py
"""

# Import functions directly from the task_manager package modules
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks,
)

# ---------------------------------------------------------------------------
# Helper prompts
# ---------------------------------------------------------------------------

def _prompt_add_task() -> None:
    """Collect task details from the user and call add_task()."""
    print("\n  --- Add New Task ---")
    title       = input("  Title       : ").strip()
    description = input("  Description : ").strip()
    due_date    = input("  Due date (YYYY-MM-DD) : ").strip()
    add_task(title, description, due_date)


def _prompt_mark_complete() -> None:
    """Show all tasks, then ask the user which to mark complete."""
    if not tasks:
        print("  No tasks available yet. Add a task first.")
        return

    print("\n  --- All Tasks ---")
    for i, task in enumerate(tasks, start=1):
        icon = "✔" if task["completed"] else "○"
        print(f"  {i}. [{icon}] {task['title']}  (due: {task['due_date']})")

    raw = input("\n  Enter task number to mark as complete: ").strip()
    if not raw.isdigit():
        print("  Invalid input — please enter a numeric task number.")
        return

    mark_task_as_complete(int(raw))


# ---------------------------------------------------------------------------
# Main menu loop
# ---------------------------------------------------------------------------

MENU = """
╔══════════════════════════════════╗
║    Task Management System        ║
╠══════════════════════════════════╣
║  1. Add Task                     ║
║  2. Mark Task as Complete        ║
║  3. View Pending Tasks           ║
║  4. View Progress                ║
║  5. Exit                         ║
╚══════════════════════════════════╝"""


def main() -> None:
    """Run the interactive menu loop."""
    print("\nWelcome to the Task Management System!")

    while True:
        print(MENU)
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "1":
            _prompt_add_task()

        elif choice == "2":
            _prompt_mark_complete()

        elif choice == "3":
            view_pending_tasks()

        elif choice == "4":
            calculate_progress()

        elif choice == "5":
            print("\n  Goodbye! Stay productive.\n")
            break

        else:
            print("  Invalid choice — please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()