"""
Validation utilities for input fields.
"""

import re


def validate_email(email: str) -> tuple[bool, str]:
    """
    Validates an email address syntax.
    """
    if not email or not email.strip():
        return False, "Email address is required."
    
    email = email.strip()
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        return False, "Please enter a valid email address."
    return True, ""


def validate_username(username: str) -> tuple[bool, str]:
    """
    Validates a username format (alphanumeric and underscores, 3-20 chars).
    """
    if not username or not username.strip():
        return False, "Username is required."
    
    username = username.strip()
    if len(username) < 3 or len(username) > 20:
        return False, "Username must be between 3 and 20 characters."
    
    pattern = r"^[a-zA-Z0-9_]+$"
    if not re.match(pattern, username):
        return False, "Username can only contain letters, numbers, and underscores."
    return True, ""


def validate_name(name: str) -> tuple[bool, str]:
    """
    Validates full name field.
    """
    if not name or not name.strip():
        return False, "Full Name is required."
    if len(name.strip()) < 2:
        return False, "Full Name must be at least 2 characters long."
    return True, ""
