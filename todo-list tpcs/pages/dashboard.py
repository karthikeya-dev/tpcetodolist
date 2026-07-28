"""
Dashboard Page - Main task dashboard with metrics, search, filtering, and animated task cards.
"""

import streamlit as st
from datetime import datetime
from services.task_service import TaskService
from utils.session import get_current_user, navigate_to
from utils.helpers import get_greeting, format_date_display
from utils.constants import CATEGORIES, PRIORITIES, STATUSES, DATE_FILTERS, SORT_OPTIONS
from components.metrics import render_dashboard_metrics
from components.cards import render_task_card


def render_dashboard_page() -> None:
    """
    Renders main dashboard page.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")
    user_name = user.get("name", "User")
    first_name = user_name.split()[0] if user_name else "User"

    # Hero Banner Header
    greeting = get_greeting()
    today_str = datetime.now().strftime("%A, %B %d, %Y")

    st.markdown(
        f"""
        <div class="hero-banner">
            <h1>{greeting}, {first_name}!</h1>
            <p>📅 {today_str} — Here is your productivity summary for today.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # 1. Summary Metrics
    metrics = TaskService.get_user_metrics(user_id)
    render_dashboard_metrics(metrics)

    # 2. Control Bar: Quick Add Task & Search Bar
    c_add, c_search = st.columns([1, 3])
    with c_add:
        if st.button("➕ Quick Add Task", type="primary", use_container_width=True, key="dash_quick_add"):
            navigate_to("add_task")

    with c_search:
        search_query = st.text_input("🔍 Search Tasks", placeholder="Search by title, description, category, tags, or notes...", label_visibility="collapsed", key="dash_search")

    # 3. Filters & Sorting Section
    with st.expander("🎛️ Search Filters & Sorting Options", expanded=True):
        f_col1, f_col2, f_col3, f_col4, f_col5 = st.columns(5)

        with f_col1:
            sel_priority = st.selectbox("Priority", ["All"] + PRIORITIES, key="filter_priority")
        with f_col2:
            sel_status = st.selectbox("Status", ["All"] + STATUSES + ["Overdue"], key="filter_status")
        with f_col3:
            sel_category = st.selectbox("Category", ["All"] + CATEGORIES, key="filter_category")
        with f_col4:
            sel_date = st.selectbox("Due Date Filter", DATE_FILTERS, key="filter_date")
        with f_col5:
            sel_sort = st.selectbox("Sort By", SORT_OPTIONS, key="filter_sort")

    st.markdown("<br>", unsafe_allow_html=True)

    # 4. Fetch & Filter User Tasks
    raw_tasks = TaskService.get_user_tasks(user_id, include_deleted=False)
    filtered_tasks = TaskService.filter_and_sort_tasks(
        tasks=raw_tasks,
        query=search_query,
        priority=sel_priority,
        status=sel_status,
        category=sel_category,
        date_filter=sel_date,
        sort_by=sel_sort
    )

    # 5. Display Tasks List or Empty State
    st.markdown(
        f"""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
            <h2 style="font-size: 1.3rem; font-weight: 800; margin: 0; color: #f9fafb;">Your Tasks ({len(filtered_tasks)})</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    if not filtered_tasks:
        st.markdown(
            """
            <div class="empty-state">
                <div class="empty-state-icon">📋</div>
                <div class="empty-state-title">No tasks found</div>
                <div class="empty-state-subtitle">There are no tasks matching your search or filter criteria. Click 'Quick Add Task' to create one!</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        for task in filtered_tasks:
            render_task_card(task, user_id=user_id, is_history=False)
