"""
Add Task Page - Form interface to create new task records.
"""

import streamlit as st
from datetime import date, timedelta
from services.task_service import TaskService
from utils.session import get_current_user, navigate_to
from utils.constants import CATEGORIES, PRIORITIES, STATUSES, DEFAULT_TAGS


def render_add_task_page() -> None:
    """
    Renders add task form.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")

    st.markdown(
        """
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 1.8rem; font-weight: 800; color: #f9fafb; margin-bottom: 0.3rem;">➕ Create New Task</h1>
            <p style="color: #9ca3af; font-size: 0.9rem;">Fill in task details below to organize your workflow.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("add_task_form", clear_on_submit=False):
        col1, col2 = st.columns(2)

        with col1:
            title = st.text_input("Task Title *", placeholder="e.g. Design homepage wireframe", key="add_title")
            category = st.selectbox("Category", CATEGORIES, index=0, key="add_category")
            priority = st.selectbox("Priority Level", PRIORITIES, index=1, key="add_priority")
            status = st.selectbox("Current Status", STATUSES, index=0, key="add_status")
            tags = st.multiselect("Tags", DEFAULT_TAGS, default=["Feature"], key="add_tags")

        with col2:
            start_date = st.date_input("Start Date", value=date.today(), key="add_start_date")
            due_date = st.date_input("Due Date", value=date.today() + timedelta(days=1), key="add_due_date")
            estimated_time = st.text_input("Estimated Time", placeholder="e.g. 2 hours / 30 mins", key="add_est_time")
            reminder = st.checkbox("Set Reminder Alert 🔔", value=True, key="add_reminder")

        description = st.text_area("Description", placeholder="Enter detailed task description...", height=100, key="add_desc")
        notes = st.text_area("Internal Notes / Sub-tasks", placeholder="Add extra notes or checklist bullet points...", height=80, key="add_notes")

        st.markdown("<br>", unsafe_allow_html=True)
        c_save, c_cancel = st.columns([2, 1])

        with c_save:
            submit_btn = st.form_submit_button("💾 Save Task", type="primary", use_container_width=True)

        with c_cancel:
            cancel_btn = st.form_submit_button("Cancel", use_container_width=True)

        if submit_btn:
            start_str = start_date.strftime("%Y-%m-%d") if start_date else ""
            due_str = due_date.strftime("%Y-%m-%d") if due_date else ""

            success, msg, task_dict = TaskService.create_task(
                user_id=user_id,
                title=title,
                description=description,
                category=category,
                priority=priority,
                status=status,
                start_date=start_str,
                due_date=due_str,
                reminder=reminder,
                tags=tags,
                estimated_time=estimated_time,
                notes=notes
            )

            if success:
                st.success(msg)
                st.balloons()
                navigate_to("dashboard")
            else:
                st.error(msg)

        if cancel_btn:
            navigate_to("dashboard")
