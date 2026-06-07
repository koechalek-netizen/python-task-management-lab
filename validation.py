"""
task_manager.validation
~~~~~~~~~~~~~~~~~~~~~~~
Functions to validate user input for task details.
Each function raises ValueError with a descriptive message on bad input,
and returns the cleaned value on success.
"""

from datetime import datetime


def validate_task_title(title: str) -> str:
    """
    Validate a task title.

    Rules:
        - Must be a non-empty string
        - Must be between 3 and 100 characters (after stripping whitespace)

    Args:
        title: The title string provided by the user.

    Returns:
        The stripped title string if valid.

    Raises:
        ValueError: With a descriptive message if validation fails.

    Examples:
        >>> validate_task_title("Buy groceries")
        'Buy groceries'
        >>> validate_task_title("")
        ValueError: Title cannot be empty.
    """
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) < 3:
        raise ValueError("Title must be at least 3 characters long.")
    if len(title.strip()) > 100:
        raise ValueError("Title cannot exceed 100 characters.")
    return title.strip()


def validate_task_description(description: str) -> str:
    """
    Validate a task description.

    Rules:
        - Must be a non-empty string
        - Must be between 5 and 500 characters (after stripping whitespace)

    Args:
        description: The description string provided by the user.

    Returns:
        The stripped description string if valid.

    Raises:
        ValueError: With a descriptive message if validation fails.

    Examples:
        >>> validate_task_description("Pick up milk and eggs")
        'Pick up milk and eggs'
        >>> validate_task_description("Hi")
        ValueError: Description must be at least 5 characters long.
    """
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) < 5:
        raise ValueError("Description must be at least 5 characters long.")
    if len(description.strip()) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    return description.strip()


def validate_due_date(due_date: str) -> str:
    """
    Validate a due date string.

    Rules:
        - Must be a non-empty string
        - Must follow the YYYY-MM-DD format

    Args:
        due_date: The due date string provided by the user.

    Returns:
        The stripped due date string if valid.

    Raises:
        ValueError: With a descriptive message if validation fails.

    Examples:
        >>> validate_due_date("2025-12-31")
        '2025-12-31'
        >>> validate_due_date("31/12/2025")
        ValueError: Due date must be in YYYY-MM-DD format (e.g. 2025-12-31).
    """
    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format (e.g. 2025-12-31).")
    return due_date.strip()