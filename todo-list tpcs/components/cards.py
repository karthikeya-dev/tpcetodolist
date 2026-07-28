"""
Task Cards Component - Renders task cards with actions for Dashboard and Trash view.
"""

import streamlit as st
from typing import Dict, Any, Callable
from utils.helpers import get_priority_badge, get_status_badge, format_date_display, is_overdue
from utils.session import navigate_to
from services.task_service import TaskService
from services.history_service import HistoryService


def render_task_card(task: Dict[str, Any], user_id: str, is_history: bool = False) -> None:
    """
    Renders an animated task card with badge pills and interactive quick action buttons.
    """
    t_id = task.get("id")
    title = task.get("title", "Untitled Task")
    desc = task.get("description", "")
    category = task.get("category", "General")
    priority = task.get("priority", "Medium")
    status = task.get("status", "Pending")
    due_date = task.get("due_date", "")
    completed = task.get("completed", False) or status == "Completed"
    tags = task.get("tags", [])
    overdue = is_overdue(due_date, status)

    # Determine border accent class
    border_cls = ""
    if overdue and not completed:
        border_cls = "overdue-border"
    elif completed:
        border_cls = "completed-border"

    with st.container():
        # Card Header & Metadata HTML
        p_badge = get_priority_badge(priority)
        s_badge = get_status_badge(status, overdue=overdue)
        date_str = format_date_display(due_date)

        tags_html = "".join([f'<span class="tag-pill">#{t}</span>' for t in tags])

        st.markdown(
            f"""
            <div class="task-card {border_cls}">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px; margin-bottom: 8px;">
                    <div>
                        <span class="category-badge">{category}</span>
                        <h3 class="task-title" style="margin-top: 6px; {'text-decoration: line-through; opacity: 0.7;' if completed else ''}">{title}</h3>
                    </div>
                    <div style="display: flex; gap: 6px; align-items: center;">
                        {p_badge}
                        {s_badge}
                    </div>
                </div>
                {f'<p class="task-desc">{desc[:140] + ("..." if len(desc) > 140 else "")}</p>' if desc else ''}
                <div style="display: flex; justify-content: space-between; align-items: center; font-size: 0.8rem; color: #9ca3af; margin-top: 10px;">
                    <div>📅 Due: <strong style="color: {'#ef4444' if overdue and not completed else '#d1d5db'}">{date_str}</strong></div>
                    <div>{tags_html}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Action Buttons Row
        if not is_history:
            c1, c2, c3, c4 = st.columns([1, 1, 1, 1])
            with c1:
                btn_txt = "↺ Undo" if completed else "✓ Complete"
                if st.button(btn_txt, key=f"btn_comp_{t_id}", use_container_width=True):
                    TaskService.toggle_complete(t_id, user_id)
                    st.rerun()

            with c2:
                if st.button("🔍 Details", key=f"btn_det_{t_id}", use_container_width=True):
                    navigate_to("task_details", task_id=t_id)

            with c3:
                if st.button("✏️ Edit", key=f"btn_edit_{t_id}", use_container_width=True):
                    navigate_to("edit_task", task_id=t_id)

            with c4:
                if st.button("🗑️ Trash", key=f"btn_del_{t_id}", use_container_width=True):
                    TaskService.soft_delete_task(t_id, user_id)
                    st.rerun()
        else:
            c1, c2 = st.columns([1, 1])
            with c1:
                if st.button("🔄 Restore Task", key=f"btn_rest_{t_id}", use_container_width=True):
                    HistoryService.restore_task(t_id, user_id)
                    st.rerun()
            with c2:
                # Trigger confirmation modal / popover
                with st.popover("❌ Delete Permanently", use_container_width=True):
                    st.warning("⚠️ Are you sure? This action cannot be undone.")
                    if st.button("Yes, Delete Forever", key=f"btn_perm_del_{t_id}", type="primary", use_container_width=True):
                        HistoryService.permanent_delete_task(t_id, user_id)
                        st.rerun()

        st.markdown("<div style='margin-bottom: 0.5rem;'></div>", unsafe_allow_html=True)
