"""
Security utilities for password hashing and validation.
"""

import re
import hashlib
import os

try:
    import bcrypt
    HAS_BCRYPT = True
except ImportError:
    HAS_BCRYPT = False


def hash_password(password: str) -> str:
    """
    Hash a plaintext password securely using bcrypt (or PBKDF2 as fallback).
    """
    if not password:
        raise ValueError("Password cannot be empty")
        
    if HAS_BCRYPT:
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
        return hashed.decode("utf-8")
    else:
        # Fallback PBKDF2-HMAC-SHA256
        salt = os.urandom(16)
        pwd_hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
        return f"pbkdf2:{salt.hex()}:{pwd_hash.hex()}"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plaintext password against a stored hash string.
    """
    if not plain_password or not hashed_password:
        return False
        
    if HAS_BCRYPT and not hashed_password.startswith("pbkdf2:"):
        try:
            return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
        except Exception:
            return False
    elif hashed_password.startswith("pbkdf2:"):
        try:
            parts = hashed_password.split(":")
            if len(parts) != 3:
                return False
            salt = bytes.fromhex(parts[1])
            stored_hash = parts[2]
            computed_hash = hashlib.pbkdf2_hmac("sha256", plain_password.encode("utf-8"), salt, 100000).hex()
            return computed_hash == stored_hash
        except Exception:
            return False
    return False


def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Validates password strength.
    Returns (is_valid, error_message).
    Requirements: Minimum 8 chars, at least 1 uppercase, 1 lowercase, 1 digit.
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter (A-Z)."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter (a-z)."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one digit (0-9)."
    return True, "Password strength is good."
