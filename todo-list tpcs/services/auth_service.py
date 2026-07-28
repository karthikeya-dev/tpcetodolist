"""
Authentication Service handling user registration, login, profile updates, and security.
"""

from typing import Tuple, Dict, Any, Optional
from config.config import USERS_FILE
from models.user import User
from services.json_database import JSONDatabase
from utils.security import hash_password, verify_password, validate_password_strength
from utils.validator import validate_email, validate_username, validate_name


class AuthService:
    @staticmethod
    def register_user(name: str, username: str, email: str, password: str, confirm_password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Registers a new user.
        Validates inputs, checks uniqueness, hashes password, saves to users.json.
        """
        # Validate fields
        v_name, msg_name = validate_name(name)
        if not v_name:
            return False, msg_name, None

        v_user, msg_user = validate_username(username)
        if not v_user:
            return False, msg_user, None

        v_email, msg_email = validate_email(email)
        if not v_email:
            return False, msg_email, None

        if not password:
            return False, "Password is required.", None

        if password != confirm_password:
            return False, "Passwords do not match.", None

        v_pwd, msg_pwd = validate_password_strength(password)
        if not v_pwd:
            return False, msg_pwd, None

        users = JSONDatabase.read_json(USERS_FILE, default=[])

        # Check existing username or email
        username_clean = username.strip().lower()
        email_clean = email.strip().lower()

        for u in users:
            if u.get("username", "").lower() == username_clean:
                return False, "Username is already taken. Please choose another.", None
            if u.get("email", "").lower() == email_clean:
                return False, "Email address is already registered. Please login.", None

        # Create new user
        pwd_hash = hash_password(password)
        new_user = User(
            name=name.strip(),
            username=username.strip(),
            email=email.strip(),
            password=pwd_hash
        )

        user_dict = new_user.to_dict()
        users.append(user_dict)

        success = JSONDatabase.write_json(USERS_FILE, users)
        if not success:
            return False, "Failed to save user account. Please try again.", None

        return True, "Account created successfully! You can now log in.", user_dict

    @staticmethod
    def login_user(username_or_email: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Authenticates a user via username or email and password.
        """
        if not username_or_email or not username_or_email.strip():
            return False, "Please enter your username or email address.", None

        if not password:
            return False, "Please enter your password.", None

        identifier = username_or_email.strip().lower()
        users = JSONDatabase.read_json(USERS_FILE, default=[])

        target_user = None
        for u in users:
            if u.get("username", "").lower() == identifier or u.get("email", "").lower() == identifier:
                target_user = u
                break

        if not target_user:
            return False, "Invalid username/email or password.", None

        if verify_password(password, target_user.get("password", "")):
            # Remove password field from memory object returned to session for safety
            safe_user = dict(target_user)
            return True, "Login successful!", safe_user
        else:
            return False, "Invalid username/email or password.", None

    @staticmethod
    def update_profile(user_id: str, name: str, email: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Updates user's name and/or email address.
        """
        v_name, msg_name = validate_name(name)
        if not v_name:
            return False, msg_name, None

        v_email, msg_email = validate_email(email)
        if not v_email:
            return False, msg_email, None

        users = JSONDatabase.read_json(USERS_FILE, default=[])
        email_clean = email.strip().lower()

        user_idx = -1
        for i, u in enumerate(users):
            if u.get("id") == user_id:
                user_idx = i
            elif u.get("email", "").lower() == email_clean:
                return False, "Email address is already in use by another account.", None

        if user_idx == -1:
            return False, "User not found.", None

        users[user_idx]["name"] = name.strip()
        users[user_idx]["email"] = email.strip()

        if JSONDatabase.write_json(USERS_FILE, users):
            safe_user = dict(users[user_idx])
            return True, "Profile updated successfully!", safe_user
        return False, "Failed to save profile updates.", None

    @staticmethod
    def change_password(user_id: str, old_password: str, new_password: str, confirm_new_password: str) -> Tuple[bool, str]:
        """
        Changes user's account password.
        """
        if not old_password or not new_password:
            return False, "All password fields are required."

        if new_password != confirm_new_password:
            return False, "New passwords do not match."

        v_pwd, msg_pwd = validate_password_strength(new_password)
        if not v_pwd:
            return False, msg_pwd

        users = JSONDatabase.read_json(USERS_FILE, default=[])
        user_idx = -1
        for i, u in enumerate(users):
            if u.get("id") == user_id:
                user_idx = i
                break

        if user_idx == -1:
            return False, "User account not found."

        if not verify_password(old_password, users[user_idx].get("password", "")):
            return False, "Current password is incorrect."

        users[user_idx]["password"] = hash_password(new_password)
        if JSONDatabase.write_json(USERS_FILE, users):
            return True, "Password changed successfully!"
        return False, "Failed to update password."
