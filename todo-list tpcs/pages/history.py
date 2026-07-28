"""
History Page - Trash bin for soft-deleted tasks with restore & permanent deletion.
"""

import streamlit as st
from services.history_service import HistoryService
from services.task_service import TaskService
from utils.session import get_current_user, navigate_to
from utils.constants import CATEGORIES, PRIORITIES, STATUSES, SORT_OPTIONS
from components.cards import render_task_card


def render_history_page() -> None:
    """
    Renders trash bin history page.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")

    st.markdown(
        """
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 1.8rem; font-weight: 800; color: #f9fafb; margin-bottom: 0.3rem;">🗑️ Trash & History</h1>
            <p style="color: #9ca3af; font-size: 0.9rem;">Soft-deleted tasks are safely archived here. You can restore them or permanently delete them.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    deleted_tasks = HistoryService.get_user_history(user_id)

    # Search & Filter Controls
    with st.expander("🔍 Search & Filter History", expanded=True):
        c_search, c_prio, c_cat, c_sort = st.columns([2, 1, 1, 1])

        with c_search:
            q_hist = st.text_input("Search Trash", placeholder="Filter deleted tasks...", key="hist_search")
        with c_prio:
            p_hist = st.selectbox("Priority", ["All"] + PRIORITIES, key="hist_prio")
        with c_cat:
            cat_hist = st.selectbox("Category", ["All"] + CATEGORIES, key="hist_cat")
        with c_sort:
            sort_hist = st.selectbox("Sort By", SORT_OPTIONS, key="hist_sort")

    st.markdown("<br>", unsafe_allow_html=True)

    filtered_history = TaskService.filter_and_sort_tasks(
        tasks=deleted_tasks,
        query=q_hist,
        priority=p_hist,
        status="All",
        category=cat_hist,
        date_filter="All",
        sort_by=sort_hist
    )

    if not filtered_history:
        st.markdown(
            """
            <div class="empty-state">
                <div class="empty-state-icon">🎉</div>
                <div class="empty-state-title">Trash Bin is Empty</div>
                <div class="empty-state-subtitle">No soft-deleted tasks found in your history archives.</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.info(f"Showing {len(filtered_history)} deleted task(s). Click 'Restore Task' to return a task to your active dashboard.")
        for task in filtered_history:
            render_task_card(task, user_id=user_id, is_history=True)
