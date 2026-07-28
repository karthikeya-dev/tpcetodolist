"""
Edit Task Page - Form interface to edit existing task records.
"""

import streamlit as st
from datetime import datetime, date
from services.task_service import TaskService
from utils.session import get_current_user, navigate_to
from utils.constants import CATEGORIES, PRIORITIES, STATUSES, DEFAULT_TAGS


def render_edit_task_page() -> None:
    """
    Renders edit task form.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")
    task_id = st.session_state.get("selected_task_id")

    if not task_id:
        st.warning("No task selected to edit.")
        if st.button("⬅️ Back to Dashboard"):
            navigate_to("dashboard")
        return

    task = TaskService.get_task_by_id(task_id, user_id)
    if not task:
        st.error("Task not found.")
        if st.button("⬅️ Back to Dashboard"):
            navigate_to("dashboard")
        return

    st.markdown(
        """
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 1.8rem; font-weight: 800; color: #f9fafb; margin-bottom: 0.3rem;">✏️ Edit Task</h1>
            <p style="color: #9ca3af; font-size: 0.9rem;">Modify the task details and save changes.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Parse date objects
    try:
        cur_due = datetime.strptime(task.get("due_date", "")[:10], "%Y-%m-%d").date() if task.get("due_date") else date.today()
    except ValueError:
        cur_due = date.today()

    try:
        cur_start = datetime.strptime(task.get("start_date", "")[:10], "%Y-%m-%d").date() if task.get("start_date") else date.today()
    except ValueError:
        cur_start = date.today()

    cur_category = task.get("category", "General")
    cat_index = CATEGORIES.index(cur_category) if cur_category in CATEGORIES else 0

    cur_priority = task.get("priority", "Medium")
    prio_index = PRIORITIES.index(cur_priority) if cur_priority in PRIORITIES else 1

    cur_status = task.get("status", "Pending")
    if cur_status == "Overdue":
        cur_status = "Pending"
    status_index = STATUSES.index(cur_status) if cur_status in STATUSES else 0

    cur_tags = [t for t in task.get("tags", []) if t in DEFAULT_TAGS]

    with st.form("edit_task_form", clear_on_submit=False):
        col1, col2 = st.columns(2)

        with col1:
            title = st.text_input("Task Title *", value=task.get("title", ""), key="edit_title")
            category = st.selectbox("Category", CATEGORIES, index=cat_index, key="edit_category")
            priority = st.selectbox("Priority Level", PRIORITIES, index=prio_index, key="edit_priority")
            status = st.selectbox("Current Status", STATUSES, index=status_index, key="edit_status")
            tags = st.multiselect("Tags", DEFAULT_TAGS, default=cur_tags, key="edit_tags")

        with col2:
            start_date = st.date_input("Start Date", value=cur_start, key="edit_start_date")
            due_date = st.date_input("Due Date", value=cur_due, key="edit_due_date")
            estimated_time = st.text_input("Estimated Time", value=task.get("estimated_time", ""), key="edit_est_time")
            reminder = st.checkbox("Set Reminder Alert 🔔", value=task.get("reminder", False), key="edit_reminder")

        description = st.text_area("Description", value=task.get("description", ""), height=100, key="edit_desc")
        notes = st.text_area("Internal Notes / Sub-tasks", value=task.get("notes", ""), height=80, key="edit_notes")

        st.markdown("<br>", unsafe_allow_html=True)
        c_save, c_cancel = st.columns([2, 1])

        with c_save:
            submit_btn = st.form_submit_button("💾 Save Changes", type="primary", use_container_width=True)

        with c_cancel:
            cancel_btn = st.form_submit_button("Cancel", use_container_width=True)

        if submit_btn:
            updates = {
                "title": title.strip(),
                "description": description.strip(),
                "category": category,
                "priority": priority,
                "status": status,
                "start_date": start_date.strftime("%Y-%m-%d") if start_date else "",
                "due_date": due_date.strftime("%Y-%m-%d") if due_date else "",
                "reminder": reminder,
                "tags": tags,
                "estimated_time": estimated_time.strip(),
                "notes": notes.strip()
            }

            success, msg = TaskService.update_task(task_id, user_id, updates)
            if success:
                st.success(msg)
                navigate_to("task_details", task_id=task_id)
            else:
                st.error(msg)

        if cancel_btn:
            navigate_to("task_details", task_id=task_id)
