"""
Configuration settings for SmartTodo application.
"""

import os
from pathlib import Path

# Base Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database Directory & Paths
DB_DIR = BASE_DIR / "database"
USERS_FILE = DB_DIR / "users.json"
TASKS_FILE = DB_DIR / "tasks.json"
HISTORY_FILE = DB_DIR / "history.json"
SETTINGS_FILE = DB_DIR / "settings.json"

# Assets Directory & Paths
ASSETS_DIR = BASE_DIR / "assets"
STYLES_FILE = ASSETS_DIR / "styles.css"
LOGO_FILE = ASSETS_DIR / "logo.png"

# App Metadata
APP_NAME = "SmartTodo"
APP_TAGLINE = "Smart, Intuitive & SaaS-inspired Task Management System"
APP_VERSION = "1.0.0"

# Ensure directories exist
DB_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)
(ASSETS_DIR / "icons").mkdir(parents=True, exist_ok=True)
(ASSETS_DIR / "images").mkdir(parents=True, exist_ok=True)
