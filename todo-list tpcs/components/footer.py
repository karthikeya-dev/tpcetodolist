"""
Footer Component - SaaS Footer display.
"""

import streamlit as st
from config.config import APP_NAME, APP_VERSION


def render_footer() -> None:
    """
    Renders footer at bottom of the page.
    """
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="text-align: center; padding: 1.5rem 0; border-top: 1px solid rgba(255, 255, 255, 0.06); margin-top: 2rem; color: #6b7280; font-size: 0.8rem;">
            <p style="margin: 0;">© 2026 <strong style="color: #818cf8;">{APP_NAME}</strong> — Production Todo List System v{APP_VERSION}</p>
            <p style="margin-top: 4px; font-size: 0.75rem;">Engineered with Streamlit, Custom CSS, and Thread-Safe JSON Engine</p>
        </div>
        """,
        unsafe_allow_html=True
    )
