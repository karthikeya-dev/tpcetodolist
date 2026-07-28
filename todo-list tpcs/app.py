"""
SmartTodo - Main Application Entry Point & Navigation Routing Engine.
"""

import streamlit as st
from pathlib import Path

# Set Streamlit Page Config as VERY FIRST Streamlit command
st.set_page_config(
    page_title="SmartTodo | Task Management System",
    page_icon="✓",
    layout="wide",
    initial_sidebar_state="expanded"
)

from config.config import STYLES_FILE, APP_NAME
from utils.session import init_session_state, is_authenticated
from components.navbar import render_navbar
from components.sidebar import render_sidebar
from components.footer import render_footer
from components.notifications import render_notifications

# Import Page Views
from pages.login import render_login_page
from pages.register import render_register_page
from pages.dashboard import render_dashboard_page
from pages.add_task import render_add_task_page
from pages.task_details import render_task_details_page
from pages.edit_task import render_edit_task_page
from pages.history import render_history_page
from pages.settings import render_settings_page
from pages.profile import render_profile_page


def inject_custom_css() -> None:
    """
    Injects custom styles.css with active theme class override.
    """
    if STYLES_FILE.exists():
        with open(STYLES_FILE, "r", encoding="utf-8") as f:
            css_content = f.read()

        theme = st.session_state.get("theme", "Dark")
        theme_class = "light-mode" if theme == "Light" else "dark-mode"

        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
        st.markdown(f'<div class="{theme_class}"></div>', unsafe_allow_html=True)


def main() -> None:
    """
    Main application routing controller.
    """
    # 1. Initialize Session State
    init_session_state()

    # 2. Inject Custom CSS Styles
    inject_custom_css()

    # 3. Authentication & Page Routing Guard
    authenticated = is_authenticated()
    current_page = st.session_state.get("current_page", "login")

    if not authenticated:
        # User is NOT logged in: only allow login or register
        if current_page not in ["login", "register"]:
            current_page = "login"
            st.session_state["current_page"] = "login"

        render_notifications()

        if current_page == "register":
            render_register_page()
        else:
            render_login_page()
    else:
        # User IS logged in: Render full app layout with navbar & sidebar
        render_sidebar()
        render_navbar()
        render_notifications()

        # Route authenticated pages
        if current_page == "dashboard":
            render_dashboard_page()
        elif current_page == "add_task":
            render_add_task_page()
        elif current_page == "task_details":
            render_task_details_page()
        elif current_page == "edit_task":
            render_edit_task_page()
        elif current_page == "history":
            render_history_page()
        elif current_page == "settings":
            render_settings_page()
        elif current_page == "profile":
            render_profile_page()
        else:
            render_dashboard_page()

        render_footer()


if __name__ == "__main__":
    main()
