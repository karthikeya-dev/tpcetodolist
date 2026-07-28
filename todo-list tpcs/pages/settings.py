"""
Settings Page - User preferences, profile updates, theme switcher, and data backup import/export.
"""

import streamlit as st
from services.auth_service import AuthService
from services.settings_service import SettingsService
from utils.session import get_current_user, set_logged_in_user, logout_user, navigate_to
from utils.constants import THEMES


def render_settings_page() -> None:
    """
    Renders app & user settings page.
    """
    user = get_current_user()
    if not user:
        navigate_to("login")
        return

    user_id = user.get("id")

    st.markdown(
        """
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 1.8rem; font-weight: 800; color: #f9fafb; margin-bottom: 0.3rem;">⚙️ Settings & Preferences</h1>
            <p style="color: #9ca3af; font-size: 0.9rem;">Manage your account details, visual themes, and task data backups.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    t1, t2, t3, t4 = st.tabs(["👤 Profile Settings", "🎨 Theme & UI", "📦 Backup & Export", "🔒 Account Danger Zone"])

    # -----------------------------
    # Tab 1: Profile Settings
    # -----------------------------
    with t1:
        st.subheader("Edit Profile Information")
        with st.form("edit_profile_form"):
            new_name = st.text_input("Full Name", value=user.get("name", ""), key="sett_name")
            new_email = st.text_input("Email Address", value=user.get("email", ""), key="sett_email")
            save_prof_btn = st.form_submit_button("Update Profile Details", type="primary")

            if save_prof_btn:
                success, msg, updated_user = AuthService.update_profile(user_id, new_name, new_email)
                if success and updated_user:
                    st.success(msg)
                    st.session_state["user"] = updated_user
                    st.rerun()
                else:
                    st.error(msg)

        st.markdown("<hr style='margin: 2rem 0; border: 0; border-top: 1px solid rgba(255, 255, 255, 0.08);'>", unsafe_allow_html=True)
        st.subheader("Change Password")

        with st.form("change_password_form"):
            old_pwd = st.text_input("Current Password", type="password", key="sett_old_pwd")
            new_pwd = st.text_input("New Password", type="password", key="sett_new_pwd")
            confirm_pwd = st.text_input("Confirm New Password", type="password", key="sett_conf_pwd")
            change_pwd_btn = st.form_submit_button("Update Password", type="primary")

            if change_pwd_btn:
                success, msg = AuthService.change_password(user_id, old_pwd, new_pwd, confirm_pwd)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)

    # -----------------------------
    # Tab 2: Theme & UI Settings
    # -----------------------------
    with t2:
        st.subheader("Visual Appearance & Toggles")
        curr_theme = st.session_state.get("theme", "Dark")
        theme_index = THEMES.index(curr_theme) if curr_theme in THEMES else 1

        selected_theme = st.radio("Select Application Theme", THEMES, index=theme_index, horizontal=True, key="sett_theme_select")
        if selected_theme != curr_theme:
            st.session_state["theme"] = selected_theme
            st.success(f"Theme set to {selected_theme}!")
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        notif_toggle = st.toggle("Enable Desktop & Reminder Notifications 🔔", value=st.session_state.get("notifications_enabled", True))
        autosave_toggle = st.toggle("Enable Auto-Save Drafts 💾", value=st.session_state.get("auto_save", True))

        st.session_state["notifications_enabled"] = notif_toggle
        st.session_state["auto_save"] = autosave_toggle

    # -----------------------------
    # Tab 3: Data Import & Export
    # -----------------------------
    with t3:
        st.subheader("Export Tasks Backup")
        st.write("Download your full task database in JSON or CSV formats:")

        json_data = SettingsService.export_json(user_id)
        csv_data = SettingsService.export_csv(user_id)

        col_ex1, col_ex2 = st.columns(2)
        with col_ex1:
            st.download_button(
                label="📥 Download JSON Backup",
                data=json_data,
                file_name="smarttodo_tasks_backup.json",
                mime="application/json",
                use_container_width=True
            )

        with col_ex2:
            st.download_button(
                label="📥 Download CSV Sheet",
                data=csv_data,
                file_name="smarttodo_tasks_export.csv",
                mime="text/csv",
                use_container_width=True
            )

        st.markdown("<hr style='margin: 2rem 0; border: 0; border-top: 1px solid rgba(255, 255, 255, 0.08);'>", unsafe_allow_html=True)
        st.subheader("Import Backup Data")
        st.write("Upload a previously exported JSON file to restore your tasks:")

        uploaded_file = st.file_uploader("Choose a .json backup file", type=["json"], key="sett_file_import")
        if uploaded_file is not None:
            if st.button("🚀 Restore Imported Tasks", type="primary"):
                try:
                    content = uploaded_file.getvalue().decode("utf-8")
                    success, msg, count = SettingsService.import_json_backup(user_id, content)
                    if success:
                        st.success(msg)
                        st.balloons()
                    else:
                        st.error(msg)
                except Exception as e:
                    st.error(f"Failed to read file: {str(e)}")

    # -----------------------------
    # Tab 4: Danger Zone
    # -----------------------------
    with t4:
        st.subheader("Account & Session Controls")
        st.write("Sign out or permanently delete your account.")

        if st.button("🚪 Logout Account", key="sett_logout_btn"):
            logout_user()

        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander("🚨 Delete Account"):
            st.warning("⚠️ Warning: Deleting your account will remove your login credentials and task data permanently.")
            del_confirm = st.text_input("Type 'DELETE' to confirm account deletion", key="del_acc_confirm")
            if st.button("Permanently Delete My Account", type="primary", key="del_acc_btn"):
                if del_confirm == "DELETE":
                    st.error("Account deleted (Demo simulation). Logging out...")
                    logout_user()
                else:
                    st.error("Please type 'DELETE' to confirm account deletion.")
