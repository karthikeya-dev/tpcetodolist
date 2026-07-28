"""
Navbar Component - Top navigation bar and header status.
"""

import streamlit as st
from utils.session import get_current_user, logout_user, navigate_to
from config.config import APP_NAME


def render_navbar() -> None:
    """
    Renders top navigation header with user info and action links.
    """
    user = get_current_user()
    if not user:
        return

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown(
            f"""
            <div style="display: flex; align-items: center; gap: 12px; padding: 6px 0;">
                <div style="background: linear-gradient(135deg, #6366f1, #8b5cf6); color: white; width: 38px; height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 1.2rem; box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);">
                    ✓
                </div>
                <div>
                    <span style="font-size: 1.4rem; font-weight: 800; background: linear-gradient(90deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{APP_NAME}</span>
                    <span style="font-size: 0.8rem; color: #9ca3af; margin-left: 8px;">Workspace</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        user_name = user.get("name", "User")
        first_name = user_name.split()[0] if user_name else "User"

        c_prof, c_out = st.columns([1, 1])
        with c_prof:
            if st.button(f"👤 {first_name}", key="nav_btn_profile", use_container_width=True):
                navigate_to("profile")
        with c_out:
            if st.button("🚪 Logout", key="nav_btn_logout", use_container_width=True):
                logout_user()

    st.markdown("<hr style='margin: 0.5rem 0 1.25rem 0; border: 0; border-top: 1px solid rgba(255, 255, 255, 0.08);'>", unsafe_allow_html=True)
