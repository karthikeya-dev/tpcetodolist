"""
Metrics Component - Renders animated glassmorphic dashboard counters.
"""

import streamlit as st
from typing import Dict, Any


def render_dashboard_metrics(metrics: Dict[str, Any]) -> None:
    """
    Renders 5 metric cards across a responsive grid.
    """
    col1, col2, col3, col4, col5 = st.columns(5)

    cards = [
        (col1, "TOTAL TASKS", metrics.get("total", 0), "📋", "#6366f1"),
        (col2, "COMPLETED", metrics.get("completed", 0), "✅", "#10b981"),
        (col3, "PENDING", metrics.get("pending", 0), "⏳", "#8b5cf6"),
        (col4, "IN PROGRESS", metrics.get("in_progress", 0), "⚡", "#3b82f6"),
        (col5, "OVERDUE", metrics.get("overdue", 0), "🚨", "#ef4444"),
    ]

    for col, label, value, icon, color in cards:
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <span class="metric-label">{label}</span>
                        <span style="font-size: 1.2rem;">{icon}</span>
                    </div>
                    <div class="metric-value" style="color: {color};">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("<br>", unsafe_allow_html=True)
