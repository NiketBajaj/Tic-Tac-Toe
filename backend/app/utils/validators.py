"""Validation utilities for game inputs."""

from typing import Tuple, Optional


def validate_move_input(data: dict) -> Tuple[bool, Optional[str], Optional[int]]:
    """
    Validate move input from API request.

    Args:
        data: Request data dictionary

    Returns:
        Tuple of (is_valid, error_message, position)
    """
    if not data:
        return False, "No data provided", None

    if 'index' not in data:
        return False, "Missing 'index' field", None

    try:
        position = int(data['index'])
    except (ValueError, TypeError):
        return False, "Invalid index format, must be integer", None

    if position < 0 or position > 8:
        return False, "Index must be between 0 and 8", None

    return True, None, position


def validate_difficulty(difficulty: str) -> Tuple[bool, Optional[str]]:
    """
    Validate AI difficulty level.

    Args:
        difficulty: The difficulty level string

    Returns:
        Tuple of (is_valid, error_message)
    """
    valid_difficulties = ['easy', 'medium', 'hard']

    if difficulty not in valid_difficulties:
        return False, f"Invalid difficulty. Must be one of: {', '.join(valid_difficulties)}"

    return True, None
