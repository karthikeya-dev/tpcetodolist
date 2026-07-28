"""
Register Page - User account creation view.
"""

import streamlit as st
from services.auth_service import AuthService
from utils.session import navigate_to
from config.config import APP_NAME


def render_register_page() -> None:
    """
    Renders user registration form.
    """
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown(
            f"""
            <div style="text-align: center; margin-bottom: 2rem;">
                <div style="display: inline-flex; align-items: center; justify-content: center; width: 64px; height: 64px; background: linear-gradient(135deg, #6366f1, #d946ef); border-radius: 20px; font-weight: 800; font-size: 2rem; color: white; margin-bottom: 1rem; box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4);">
                    ✓
                </div>
                <h1 style="font-size: 2.2rem; font-weight: 800; margin: 0; background: linear-gradient(90deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{APP_NAME}</h1>
                <p style="color: #9ca3af; font-size: 0.95rem; margin-top: 6px;">Create your account to start managing tasks like a pro</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("register_form", clear_on_submit=False):
            st.subheader("Create Your Account 🚀")
            st.markdown("<p style='color: #6b7280; font-size: 0.85rem; margin-bottom: 1.5rem;'>Fill in the details below to register.</p>", unsafe_allow_html=True)

            name = st.text_input("Full Name", placeholder="e.g. Alex Johnson", key="reg_name")
            username = st.text_input("Username", placeholder="e.g. alex_j", help="3-20 characters (letters, numbers, underscores)", key="reg_username")
            email = st.text_input("Email Address", placeholder="e.g. alex@example.com", key="reg_email")

            pwd1 = st.text_input("Password", type="password", placeholder="••••••••", help="Min 8 chars, 1 uppercase, 1 lowercase, 1 digit", key="reg_pwd1")
            pwd2 = st.text_input("Confirm Password", type="password", placeholder="••••••••", key="reg_pwd2")

            submit_btn = st.form_submit_button("Create Account", type="primary", use_container_width=True)

            if submit_btn:
                success, msg, user_dict = AuthService.register_user(name, username, email, pwd1, pwd2)
                if success:
                    st.success(msg)
                    st.balloons()
                    st.info("Redirecting to login page...")
                    navigate_to("login")
                else:
                    st.error(msg)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align: center; color: #9ca3af; font-size: 0.9rem;">
                Already have an account?
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button("Sign In Instead", key="btn_goto_login", use_container_width=True):
            navigate_to("login")
