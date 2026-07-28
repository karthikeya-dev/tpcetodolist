"""
Profile Page - User statistics and task completion analytics.
"""

import streamlit as st
from services.task_service import TaskService
from utils.session import get_current_user, navigate_to
from utils.helpers import format_date_display


def render_profile_page() -> None:
    """
    Renders user profile and statistics view.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")
    name = user.get("name", "User")
    username = user.get("username", "user")
    email = user.get("email", "")
    created_at = user.get("created_at", "")
    joined_date = format_date_display(created_at[:10] if created_at else None)

    metrics = TaskService.get_user_metrics(user_id)
    completion_pct = metrics.get("completion_pct", 0.0)

    # Hero Avatar & User Info Header
    st.markdown(
        f"""
        <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 20px; padding: 2rem; margin-bottom: 2rem; display: flex; align-items: center; gap: 1.5rem; flex-wrap: wrap; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);">
            <div style="width: 80px; height: 80px; background: linear-gradient(135deg, #6366f1, #d946ef); border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2.2rem; font-weight: 800; color: white; box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4);">
                {name[0].upper() if name else 'U'}
            </div>
            <div>
                <h1 style="font-size: 1.8rem; font-weight: 800; color: #f9fafb; margin: 0;">{name}</h1>
                <p style="color: #818cf8; font-size: 0.95rem; margin: 2px 0;">@{username} • {email}</p>
                <p style="color: #9ca3af; font-size: 0.8rem; margin: 0;">📅 Member since {joined_date}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("📊 Performance & Task Analytics")

    # Completion Rate Progress Bar Card
    st.markdown(
        f"""
        <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 16px; padding: 1.5rem; margin-bottom: 2rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.8rem;">
                <span style="font-size: 1rem; font-weight: 700; color: #f9fafb;">Overall Task Completion Efficiency</span>
                <span style="font-size: 1.4rem; font-weight: 800; color: #10b981;">{completion_pct}%</span>
            </div>
            <div style="background: rgba(255, 255, 255, 0.08); border-radius: 10px; height: 16px; overflow: hidden;">
                <div style="width: {completion_pct}%; background: linear-gradient(90deg, #6366f1, #10b981); height: 100%; transition: width 0.6s ease;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Metric Breakdown Grid
    c1, c2, c3, c4 = st.columns(4)

    metrics_list = [
        (c1, "Total Tasks", metrics.get("total", 0), "📋", "#6366f1"),
        (c2, "Completed", metrics.get("completed", 0), "✅", "#10b981"),
        (c3, "Pending / In Progress", metrics.get("pending", 0) + metrics.get("in_progress", 0), "⚡", "#3b82f6"),
        (c4, "Overdue", metrics.get("overdue", 0), "🚨", "#ef4444")
    ]

    for col, label, val, icon, color in metrics_list:
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <span class="metric-label">{label}</span>
                        <span style="font-size: 1.2rem;">{icon}</span>
                    </div>
                    <div class="metric-value" style="color: {color};">{val}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
