"""
Utility helper functions for dates, greetings, badge formatting, and unique IDs.
"""

import uuid
from datetime import datetime, date, timedelta
from typing import Union


def generate_id() -> str:
    """Generate a unique 12-character hex ID string."""
    return uuid.uuid4().hex[:12]


def get_greeting() -> str:
    """Returns greeting based on the current hour of the day."""
    hour = datetime.now().hour
    if hour < 12:
        return "Good Morning ☀️"
    elif hour < 18:
        return "Good Afternoon 🌤️"
    else:
        return "Good Evening 🌙"


def format_date_display(date_val: Union[str, date, datetime, None]) -> str:
    """Format date to human readable string (e.g. 'Oct 24, 2026')."""
    if not date_val:
        return "No Due Date"
    if isinstance(date_val, str):
        try:
            date_val = datetime.strptime(date_val[:10], "%Y-%m-%d").date()
        except ValueError:
            return date_val
    if isinstance(date_val, datetime):
        date_val = date_val.date()
    return date_val.strftime("%b %d, %Y")


def is_overdue(due_date_str: str, status: str) -> bool:
    """
    Check if a task is overdue (due_date before today and status is not Completed).
    """
    if not due_date_str or status == "Completed":
        return False
    try:
        due_date = datetime.strptime(due_date_str[:10], "%Y-%m-%d").date()
        return due_date < date.today()
    except ValueError:
        return False


def get_priority_badge(priority: str) -> str:
    """
    Returns HTML pill badge for Priority.
    """
    p_lower = priority.lower()
    if p_lower == "high":
        color = "#ef4444"
        bg = "rgba(239, 68, 68, 0.15)"
        border = "rgba(239, 68, 68, 0.4)"
    elif p_lower == "medium":
        color = "#f59e0b"
        bg = "rgba(245, 158, 11, 0.15)"
        border = "rgba(245, 158, 11, 0.4)"
    else:
        color = "#10b981"
        bg = "rgba(16, 185, 129, 0.15)"
        border = "rgba(16, 185, 129, 0.4)"

    return f'<span style="background:{bg}; color:{color}; border: 1px solid {border}; padding: 3px 10px; border-radius: 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase;">{priority}</span>'


def get_status_badge(status: str, overdue: bool = False) -> str:
    """
    Returns HTML pill badge for Status.
    """
    if overdue:
        color = "#f43f5e"
        bg = "rgba(244, 63, 94, 0.2)"
        border = "rgba(244, 63, 94, 0.5)"
        label = "OVERDUE"
    elif status == "Completed":
        color = "#10b981"
        bg = "rgba(16, 185, 129, 0.18)"
        border = "rgba(16, 185, 129, 0.4)"
        label = "Completed"
    elif status == "In Progress":
        color = "#3b82f6"
        bg = "rgba(59, 130, 246, 0.18)"
        border = "rgba(59, 130, 246, 0.4)"
        label = "In Progress"
    else:
        color = "#8b5cf6"
        bg = "rgba(139, 92, 246, 0.18)"
        border = "rgba(139, 92, 246, 0.4)"
        label = "Pending"

    return f'<span style="background:{bg}; color:{color}; border: 1px solid {border}; padding: 3px 10px; border-radius: 12px; font-size: 0.75rem; font-weight: 600;">{label}</span>'
