"""
Notifications Component - Flash alerts and notification banners.
"""

import streamlit as st
from utils.session import pop_flash_messages


def render_notifications() -> None:
    """
    Renders flash notifications if present in session state.
    """
    messages = pop_flash_messages()
    for msg in messages:
        m_text = msg.get("message", "")
        m_type = msg.get("type", "info")

        if m_type == "success":
            st.success(m_text)
        elif m_type == "error":
            st.error(m_text)
        elif m_type == "warning":
            st.warning(m_text)
        else:
            st.info(m_text)
