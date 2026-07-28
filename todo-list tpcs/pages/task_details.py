"""
Task Details Page - Comprehensive view of task properties and progress.
"""

import streamlit as st
from services.task_service import TaskService
from utils.session import get_current_user, navigate_to
from utils.helpers import get_priority_badge, get_status_badge, format_date_display, is_overdue


def render_task_details_page() -> None:
    """
    Renders single task detailed view.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")
    task_id = st.session_state.get("selected_task_id")

    if not task_id:
        st.warning("No task selected.")
        if st.button("⬅️ Back to Dashboard"):
            navigate_to("dashboard")
        return

    task = TaskService.get_task_by_id(task_id, user_id)
    if not task or task.get("deleted", False):
        st.error("Task not found or has been deleted.")
        if st.button("⬅️ Back to Dashboard"):
            navigate_to("dashboard")
        return

    title = task.get("title", "")
    desc = task.get("description", "")
    category = task.get("category", "")
    priority = task.get("priority", "")
    status = task.get("status", "")
    created_at = task.get("created_at", "")
    start_date = task.get("start_date", "")
    due_date = task.get("due_date", "")
    completed = task.get("completed", False) or status == "Completed"
    tags = task.get("tags", [])
    est_time = task.get("estimated_time", "")
    notes = task.get("notes", "")
    reminder = task.get("reminder", False)
    overdue = is_overdue(due_date, status)

    # Progress bar percentage calculation
    if completed or status == "Completed":
        progress_val = 100
        progress_color = "#10b981"
    elif status == "In Progress":
        progress_val = 50
        progress_color = "#3b82f6"
    else:
        progress_val = 15
        progress_color = "#8b5cf6"

    # Action Toolbar
    col_back, col_actions = st.columns([1, 2])
    with col_back:
        if st.button("⬅️ Back to Dashboard", key="td_back_btn"):
            navigate_to("dashboard")

    with col_actions:
        a1, a2, a3 = st.columns(3)
        with a1:
            btn_lbl = "↺ Undo Complete" if completed else "✓ Mark Complete"
            if st.button(btn_lbl, key="td_comp_btn", type="primary", use_container_width=True):
                TaskService.toggle_complete(task_id, user_id)
                st.rerun()

        with a2:
            if st.button("✏️ Edit Task", key="td_edit_btn", use_container_width=True):
                navigate_to("edit_task", task_id=task_id)

        with a3:
            if st.button("🗑️ Move to Trash", key="td_del_btn", use_container_width=True):
                TaskService.soft_delete_task(task_id, user_id)
                st.success("Task moved to history trash!")
                navigate_to("dashboard")

    st.markdown("<br>", unsafe_allow_html=True)

    # Task Content Card
    p_badge = get_priority_badge(priority)
    s_badge = get_status_badge(status, overdue=overdue)
    tags_html = "".join([f'<span class="tag-pill">#{t}</span>' for t in tags])

    st.markdown(
        f"""
        <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 20px; padding: 2rem; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1rem;">
                <div>
                    <span class="category-badge">{category}</span>
                    <h1 style="font-size: 2.2rem; font-weight: 800; color: #f9fafb; margin-top: 8px;">{title}</h1>
                </div>
                <div style="display: flex; gap: 8px; align-items: center;">
                    {p_badge}
                    {s_badge}
                </div>
            </div>

            <div style="margin: 1.5rem 0;">
                <p style="font-size: 0.8rem; font-weight: 700; color: #9ca3af; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px;">Completion Status</p>
                <div style="background: rgba(255, 255, 255, 0.08); border-radius: 10px; height: 12px; overflow: hidden;">
                    <div style="width: {progress_val}%; background: {progress_color}; height: 100%; transition: width 0.5s ease;"></div>
                </div>
                <div style="font-size: 0.8rem; color: #9ca3af; margin-top: 4px; text-align: right;">{progress_val}% Completed</div>
            </div>

            <div style="margin-bottom: 1.5rem;">
                <h3 style="font-size: 1rem; color: #818cf8; font-weight: 700;">Description</h3>
                <p style="color: #d1d5db; line-height: 1.6; font-size: 1rem;">{desc if desc else 'No description provided.'}</p>
            </div>

            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; background: rgba(255,255,255,0.03); padding: 1.25rem; border-radius: 12px; margin-bottom: 1.5rem;">
                <div>
                    <span style="font-size: 0.8rem; color: #9ca3af;">Created Date:</span><br>
                    <strong style="color: #f9fafb;">{format_date_display(created_at[:10] if created_at else None)}</strong>
                </div>
                <div>
                    <span style="font-size: 0.8rem; color: #9ca3af;">Start Date:</span><br>
                    <strong style="color: #f9fafb;">{format_date_display(start_date)}</strong>
                </div>
                <div>
                    <span style="font-size: 0.8rem; color: #9ca3af;">Due Date:</span><br>
                    <strong style="color: {'#ef4444' if overdue and not completed else '#f9fafb'};">{format_date_display(due_date)}</strong>
                </div>
                <div>
                    <span style="font-size: 0.8rem; color: #9ca3af;">Estimated Time:</span><br>
                    <strong style="color: #f9fafb;">{est_time if est_time else 'N/A'}</strong>
                </div>
            </div>

            <div style="margin-bottom: 1.5rem;">
                <h3 style="font-size: 1rem; color: #818cf8; font-weight: 700;">Tags & Reminder</h3>
                <div style="margin-top: 6px;">
                    {tags_html if tags_html else '<span style="color: #9ca3af; font-size: 0.85rem;">No tags</span>'}
                    {' <span style="background: rgba(245,158,11,0.2); color: #f59e0b; padding: 2px 8px; border-radius: 6px; font-size: 0.75rem; margin-left: 8px;">🔔 Reminder Enabled</span>' if reminder else ''}
                </div>
            </div>

            <div>
                <h3 style="font-size: 1rem; color: #818cf8; font-weight: 700;">Internal Notes / Subtasks</h3>
                <div style="background: rgba(0,0,0,0.2); border: 1px solid rgba(255,255,255,0.06); border-radius: 10px; padding: 1rem; color: #d1d5db; font-size: 0.95rem; white-space: pre-wrap;">{notes if notes else 'No notes available.'}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
