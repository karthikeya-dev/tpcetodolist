"""
Session state manager for Streamlit app authentication and navigation.
"""

import streamlit as st
from typing import Optional, Dict, Any


def init_session_state() -> None:
    """
    Initialize all default session state keys if not already set.
    """
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False

    if "user" not in st.session_state:
        st.session_state["user"] = None

    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "login"

    if "selected_task_id" not in st.session_state:
        st.session_state["selected_task_id"] = None

    if "theme" not in st.session_state:
        st.session_state["theme"] = "Dark"

    if "flash_messages" not in st.session_state:
        st.session_state["flash_messages"] = []

    if "auto_save" not in st.session_state:
        st.session_state["auto_save"] = True

    if "notifications_enabled" not in st.session_state:
        st.session_state["notifications_enabled"] = True


def is_authenticated() -> bool:
    """Returns True if the user is currently logged in."""
    return st.session_state.get("authenticated", False) and st.session_state.get("user") is not None


def get_current_user() -> Optional[Dict[str, Any]]:
    """Returns current logged-in user dict."""
    return st.session_state.get("user")


def set_logged_in_user(user_data: Dict[str, Any], remember_me: bool = False) -> None:
    """
    Sets the session state to logged in with the provided user data.
    """
    st.session_state["authenticated"] = True
    st.session_state["user"] = user_data
    st.session_state["current_page"] = "dashboard"


def logout_user() -> None:
    """
    Clears all authentication session keys and redirects to login page.
    """
    st.session_state["authenticated"] = False
    st.session_state["user"] = None
    st.session_state["selected_task_id"] = None
    st.session_state["current_page"] = "login"
    st.rerun()


def navigate_to(page: str, task_id: Optional[str] = None) -> None:
    """
    Navigates to a target page and optionally sets a selected task ID.
    """
    st.session_state["current_page"] = page
    if task_id is not None:
        st.session_state["selected_task_id"] = task_id
    st.rerun()


def add_flash_message(message: str, type_: str = "info") -> None:
    """
    Adds a temporary message banner (success, error, warning, info).
    """
    st.session_state["flash_messages"].append({"message": message, "type": type_})


def pop_flash_messages() -> list:
    """
    Retrieves and clears flash messages.
    """
    messages = st.session_state.get("flash_messages", [])
    st.session_state["flash_messages"] = []
    return messages
