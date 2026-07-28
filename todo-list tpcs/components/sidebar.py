"""
Sidebar Component - Navigation sidebar menu and quick metrics overview.
"""

import streamlit as st
from utils.session import navigate_to, get_current_user, logout_user
from services.task_service import TaskService
from config.config import APP_NAME, APP_VERSION


def render_sidebar() -> None:
    """
    Renders sidebar navigation and mini status widget.
    """
    user = get_current_user()
    if not user:
        return

    with st.sidebar:
        # App Header Brand
        st.markdown(
            f"""
            <div style="text-align: center; padding: 1rem 0; border-bottom: 1px solid rgba(255, 255, 255, 0.08); margin-bottom: 1.5rem;">
                <div style="display: inline-flex; align-items: center; justify-content: center; width: 50px; height: 50px; background: linear-gradient(135deg, #6366f1, #d946ef); border-radius: 14px; font-weight: 800; font-size: 1.6rem; color: white; margin-bottom: 0.5rem; box-shadow: 0 6px 18px rgba(99, 102, 241, 0.4);">
                    ✓
                </div>
                <h2 style="font-size: 1.3rem; font-weight: 800; margin: 0; color: #f9fafb;">{APP_NAME}</h2>
                <span style="font-size: 0.75rem; color: #9ca3af;">v{APP_VERSION}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        curr_page = st.session_state.get("current_page", "dashboard")

        # Navigation Buttons
        st.markdown("<p style='font-size: 0.75rem; font-weight: 700; color: #6b7280; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>Navigation</p>", unsafe_allow_html=True)

        pages = [
            ("dashboard", "📊", "Dashboard"),
            ("add_task", "➕", "Add New Task"),
            ("history", "🗑️", "Trash & History"),
            ("profile", "👤", "User Profile"),
            ("settings", "⚙️", "Settings"),
        ]

        for p_id, icon, label in pages:
            is_active = (curr_page == p_id)
            btn_label = f"{icon} {label}" + ("  ◀" if is_active else "")
            btn_type = "primary" if is_active else "secondary"

            if st.button(btn_label, key=f"side_nav_{p_id}", use_container_width=True, type=btn_type):
                navigate_to(p_id)

        st.markdown("<hr style='margin: 1.5rem 0; border: 0; border-top: 1px solid rgba(255, 255, 255, 0.08);'>", unsafe_allow_html=True)

        # Quick Metrics Overview in Sidebar
        metrics = TaskService.get_user_metrics(user.get("id"))
        st.markdown("<p style='font-size: 0.75rem; font-weight: 700; color: #6b7280; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>Task Overview</p>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div style="background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 12px; padding: 0.85rem; font-size: 0.85rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 6px;">
                    <span style="color: #9ca3af;">Total Tasks</span>
                    <strong style="color: #f9fafb;">{metrics['total']}</strong>
                </div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 6px;">
                    <span style="color: #10b981;">Completed</span>
                    <strong style="color: #10b981;">{metrics['completed']}</strong>
                </div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 6px;">
                    <span style="color: #8b5cf6;">Pending</span>
                    <strong style="color: #8b5cf6;">{metrics['pending']}</strong>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span style="color: #ef4444;">Overdue</span>
                    <strong style="color: #ef4444;">{metrics['overdue']}</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🚪 Logout Account", key="side_logout_btn", use_container_width=True):
            logout_user()
