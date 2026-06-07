"""
task_manager.task_utils
~~~~~~~~~~~~~~~~~~~~~~~
Core functions for managing tasks: adding, completing, viewing, and
tracking progress. All user input is validated before any mutation.

Task dictionary structure
-------------------------
    task = {
        "title":       str,   # Short name for the task
        "description": str,   # Longer detail about what needs to be done
        "due_date":    str,   # ISO-8601 date string  (YYYY-MM-DD)
        "completed":   bool,  # False = pending, True = complete
    }
"""

from datetime import datetime

from .validation import validate_task_title, validate_task_description, validate_due_date

# ---------------------------------------------------------------------------
# Shared in-memory task store
# ---------------------------------------------------------------------------

# Each element is a task dictionary as described in the module docstring.
tasks: list[dict] = []


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def add_task(title: str, description: str, due_date: str) -> bool:
    """
    Validate inputs and, if all pass, append a new task to ``tasks``.

    Args:
        title:       Short label for the task (3–100 characters).
        description: Detailed description (5–500 characters).
        due_date:    Due date in YYYY-MM-DD format; must not be in the past.

    Returns:
        True if the task was added successfully, False otherwise.

    Side-effects:
        Prints an error message for the first failing validation rule and
        prints a success message when the task is added.

    Example:
        >>> add_task("Buy groceries", "Shop at Market Basket for food", "2099-06-26")
        Task added successfully!
        True
    """
    # --- Validate each field; stop at the first error ---
    for is_valid, error in [
        validate_task_title(title),
        validate_task_description(description),
        validate_due_date(due_date),
    ]:
        if not is_valid:
            print(f"  Error: {error}")
            return False

    task = {
        "title":       title.strip(),
        "description": description.strip(),
        "due_date":    due_date.strip(),
        "completed":   False,
    }

    tasks.append(task)
    print("  Task added successfully!")
    return True


def mark_task_as_complete(task_number: int) -> bool:
    """
    Mark the task identified by its 1-based position as complete.

    Args:
        task_number: 1-based index displayed to the user in the menu.

    Returns:
        True if the task was updated, False otherwise.

    Side-effects:
        Prints a confirmation or an appropriate error message.

    Example:
        >>> mark_task_as_complete(1)
        Task 'Buy groceries' marked as complete!
        True
    """
    if not tasks:
        print("  No tasks available to mark as complete.")
        return False

    index = task_number - 1  # convert to 0-based

    if index < 0 or index >= len(tasks):
        print(f"  Invalid task number. Please enter a number between 1 and {len(tasks)}.")
        return False

    if tasks[index]["completed"]:
        print(f"  '{tasks[index]['title']}' is already marked as complete.")
        return False

    tasks[index]["completed"] = True
    print(f"  Task '{tasks[index]['title']}' marked as complete!")
    return True


def view_pending_tasks() -> list[dict]:
    """
    Display all tasks whose ``completed`` flag is False.

    Returns:
        A list of pending task dictionaries (may be empty).

    Side-effects:
        Prints a formatted table of pending tasks, or a message when none
        exist.

    Example output::

        --- Pending Tasks ---
          [1] Buy groceries
               Description : Shop at Market Basket for food
               Due Date    : 2099-06-26
    """
    pending = [(i + 1, t) for i, t in enumerate(tasks) if not t["completed"]]

    if not pending:
        print("  No pending tasks — you're all caught up!")
        return []

    print("\n  --- Pending Tasks ---")
    for num, task in pending:
        print(f"  [{num}] {task['title']}")
        print(f"       Description : {task['description']}")
        print(f"       Due Date    : {task['due_date']}")
    print()

    return [t for _, t in pending]


def calculate_progress() -> float:
    """
    Calculate the percentage of completed tasks and display a progress bar.

    Returns:
        Progress as a float between 0.0 and 100.0.
        Returns 0.0 when there are no tasks.

    Side-effects:
        Prints a progress report including a visual bar to stdout.

    Example output::

        --- Progress Report ---
          Total tasks  : 4
          Completed    : 3
          Pending      : 1
          Progress     : 75.0%
          [███████████████░░░░░] 75.0%
    """
    if not tasks:
        print("  No tasks yet — add some tasks to track your progress.")
        return 0.0

    total     = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    progress  = (completed / total) * 100

    # Build a 20-character progress bar
    filled = int(progress / 5)
    bar    = "█" * filled + "░" * (20 - filled)

    print("\n  --- Progress Report ---")
    print(f"  Total tasks  : {total}")
    print(f"  Completed    : {completed}")
    print(f"  Pending      : {total - completed}")
    print(f"  Progress     : {progress:.1f}%")
    print(f"  [{bar}] {progress:.1f}%\n")

    return progress