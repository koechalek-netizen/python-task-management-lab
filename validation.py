"""
task_manager.validation
~~~~~~~~~~~~~~~~~~~~~~~
Functions to validate user input for task details.
Each function returns (is_valid: bool, error_message: str | None).
"""

from datetime import datetime


def validate_task_title(title: str) -> tuple[bool, str | None]:
    """
    Validate a task title.

    Rules:
        - Must be a non-empty string
        - Must be between 3 and 100 characters (after stripping whitespace)

    Args:
        title: The title string provided by the user.

    Returns:
        (True, None) if valid.
        (False, error_message) if invalid.

    Examples:
        >>> validate_task_title("Buy groceries")
        (True, None)
        >>> validate_task_title("")
        (False, 'Title cannot be empty.')
    """
    if not isinstance(title, str) or not title.strip():
        return False, "Title cannot be empty."
    if len(title.strip()) < 3:
        return False, "Title must be at least 3 characters long."
    if len(title.strip()) > 100:
        return False, "Title cannot exceed 100 characters."
    return True, None


def validate_task_description(description: str) -> tuple[bool, str | None]:
    """
    Validate a task description.

    Rules:
        - Must be a non-empty string
        - Must be between 5 and 500 characters (after stripping whitespace)

    Args:
        description: The description string provided by the user.

    Returns:
        (True, None) if valid.
        (False, error_message) if invalid.

    Examples:
        >>> validate_task_description("Pick up milk and eggs")
        (True, None)
        >>> validate_task_description("Hi")
        (False, 'Description must be at least 5 characters long.')
    """
    if not isinstance(description, str) or not description.strip():
        return False, "Description cannot be empty."
    if len(description.strip()) < 5:
        return False, "Description must be at least 5 characters long."
    if len(description.strip()) > 500:
        return False, "Description cannot exceed 500 characters."
    return True, None


def validate_due_date(due_date: str) -> tuple[bool, str | None]:
    """
    Validate a due date string.

    Rules:
        - Must be a non-empty string
        - Must follow the YYYY-MM-DD format
        - Must not be a date in the past

    Args:
        due_date: The due date string provided by the user.

    Returns:
        (True, None) if valid.
        (False, error_message) if invalid.

    Examples:
        >>> validate_due_date("2099-12-31")
        (True, None)
        >>> validate_due_date("31/12/2099")
        (False, 'Due date must be in YYYY-MM-DD format (e.g. 2025-12-31).')
    """
    if not isinstance(due_date, str) or not due_date.strip():
        return False, "Due date cannot be empty."
    try:
        parsed = datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        return False, "Due date must be in YYYY-MM-DD format (e.g. 2025-12-31)."
    if parsed.date() < datetime.today().date():
        return False, "Due date cannot be in the past."
    return True, None