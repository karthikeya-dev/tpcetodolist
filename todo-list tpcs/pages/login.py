"""
Login Page - Authentication view.
"""

import streamlit as st
from services.auth_service import AuthService
from utils.session import set_logged_in_user, navigate_to
from config.config import APP_NAME, APP_TAGLINE


def render_login_page() -> None:
    """
    Renders login interface.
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
                <p style="color: #9ca3af; font-size: 0.95rem; margin-top: 6px;">{APP_TAGLINE}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("login_form", clear_on_submit=False):
            st.subheader("Welcome Back 👋")
            st.markdown("<p style='color: #6b7280; font-size: 0.85rem; margin-bottom: 1.5rem;'>Enter your credentials to access your task dashboard.</p>", unsafe_allow_html=True)

            identifier = st.text_input("Username or Email", placeholder="e.g. alex@example.com", key="login_identifier")
            password = st.text_input("Password", type="password", placeholder="••••••••", key="login_password")

            c_rem, c_forgot = st.columns([1, 1])
            with c_rem:
                remember_me = st.checkbox("Remember me", value=True)

            submit_btn = st.form_submit_button("Sign In to Dashboard", type="primary", use_container_width=True)

            if submit_btn:
                success, msg, user_data = AuthService.login_user(identifier, password)
                if success and user_data:
                    st.success(msg)
                    set_logged_in_user(user_data, remember_me=remember_me)
                    st.rerun()
                else:
                    st.error(msg)

        # Forgot Password Expander UI
        with st.expander("🔑 Forgot your password?"):
            st.info("To reset your password, enter your registered email below:")
            reset_email = st.text_input("Registered Email", placeholder="alex@example.com", key="reset_email_input")
            if st.button("Send Reset Link", key="reset_pwd_btn"):
                if reset_email and "@" in reset_email:
                    st.success(f"A password reset link has been sent to {reset_email} (Demo Simulation).")
                else:
                    st.error("Please enter a valid email address.")

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align: center; color: #9ca3af; font-size: 0.9rem;">
                Don't have an account yet?
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button("Create New Account", key="btn_goto_register", use_container_width=True):
            navigate_to("register")
