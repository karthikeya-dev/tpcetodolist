# SmartTodo — Production Todo List Management System 🚀

**SmartTodo** is a production-ready, SaaS-inspired Todo List Management application built with **Python 3.12+**, **Streamlit**, **Custom CSS (Glassmorphism & Micro-animations)**, and a **Thread-Safe JSON Database Engine**.

Designed with clean OOP software architecture, full authentication with `bcrypt` password hashing, complete task CRUD workflows, soft-deletion trash history, data import/export (JSON/CSV), and deployment configuration for **Render** and **GitHub**.

---

## 🌟 Key Features

- **🔐 Authentication System**:
  - Secure registration & login using `bcrypt` password hashing.
  - Strict input validation (username, email syntax, password strength).
  - Session state persistence and unauthorized access redirection guards.
  - Password reset UI simulation & remember me toggle.

- **📊 Modern Dashboard**:
  - Personal greeting hero banner (Good Morning/Afternoon/Evening) with current date.
  - Glassmorphic summary metric cards: Total, Completed, Pending, In Progress, Overdue.
  - Interactive multi-field search bar & advanced filters (Priority, Status, Category, Date ranges).
  - Flexible sorting options (Newest, Oldest, Priority High->Low, Due Date, A-Z).

- **📝 Comprehensive Task Management (CRUD)**:
  - Create tasks with Title, Description, Category, Priority, Status, Start Date, Due Date, Tags, Estimated Time, and Notes.
  - Detailed task inspection view with progress bar indicators.
  - Full task editing and inline completion status toggle.

- **🗑️ Soft Delete & History Trash Bin**:
  - Soft-delete tasks so they are never permanently lost by accident.
  - Trash bin view allowing one-click **Task Restoration** or **Permanent Deletion** with double-confirmation popovers.

- **⚙️ Settings & Preferences**:
  - Profile customization (Name & Email updates) and Password change.
  - Visual theme customization (Light / Dark / System).
  - Task data export to **JSON** and **CSV**.
  - Backup restoration import from JSON files.

- **📈 User Profile & Task Analytics**:
  - User statistics avatar, account join date, completion rate progress bar, and breakdown counters.

- **🛡️ Thread-Safe JSON Database Engine**:
  - Custom file lock database handler (`json_database.py`) ensuring atomic reads/writes to `users.json`, `tasks.json`, `history.json`, and `settings.json`.

---

## 📁 Project Folder Structure

```
smarttodo/
├── app.py                      # Application entry point & routing engine
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .env                        # Environment variables
├── .gitignore                  # Git ignore rules
├── runtime.txt                 # Deployment Python runtime (python-3.12.4)
├── Procfile                    # Render process execution
├── render.yaml                 # Render infrastructure configuration
│
├── assets/
│   ├── logo.png                # SmartTodo brand logo
│   ├── styles.css              # Custom CSS design system (Glassmorphism & animations)
│   ├── icons/                  # Icon assets
│   └── images/                 # Graphics & placeholders
│
├── components/
│   ├── navbar.py               # Top navigation header component
│   ├── sidebar.py              # Responsive sidebar navigation & status counters
│   ├── footer.py               # SaaS footer component
│   ├── cards.py                # Animated glassmorphic task cards
│   ├── metrics.py              # Metric counters widget grid
│   └── notifications.py       # Flash notification alerts
│
├── pages/
│   ├── login.py                # Authentication login view
│   ├── register.py             # User account creation view
│   ├── dashboard.py            # Main interactive task dashboard
│   ├── add_task.py             # Task creation form page
│   ├── task_details.py         # Detailed task view page
│   ├── edit_task.py            # Task modification form page
│   ├── history.py              # Soft-deleted trash history page
│   ├── settings.py             # User settings, themes & backup import/export
│   └── profile.py              # User analytics and profile page
│
├── database/
│   ├── users.json              # Registered user storage
│   ├── tasks.json              # Active tasks storage
│   ├── history.json            # Deleted tasks archive
│   └── settings.json           # Application settings storage
│
├── services/
│   ├── json_database.py        # Thread-safe JSON DB engine with atomic writes
│   ├── auth_service.py         # Registration, login & profile management logic
│   ├── task_service.py         # Task CRUD, metrics calculation & filtering logic
│   ├── history_service.py      # Soft delete, restore & permanent deletion logic
│   └── settings_service.py     # Settings, themes & backup import/export logic
│
├── models/
│   ├── user.py                 # User data model dataclass
│   └── task.py                 # Task data model dataclass
│
├── utils/
│   ├── security.py             # Bcrypt hashing & password strength validation
│   ├── validator.py            # Email, username, & input validators
│   ├── session.py              # Session state manager & auth guards
│   ├── helpers.py              # Date formatting, priority badges & unique IDs
│   └── constants.py            # Application options & category lists
│
└── config/
    └── config.py               # File path constants & app configurations
```

---

## 💻 Local Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/smarttodo.git
   cd smarttodo
   ```

2. **Create a virtual environment (Python 3.12+)**:
   ```bash
   python -m venv venv
   # On Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch SmartTodo App**:
   ```bash
   streamlit run app.py
   ```

5. **Open Browser**:
   Navigate to `http://localhost:8501`.

---

## 🌐 Deploying to Render

This repository is **Render Ready**.

1. Push your repository to GitHub.
2. Log into [Render Dashboard](https://dashboard.render.com/) and click **New +** -> **Web Service**.
3. Connect your GitHub repository.
4. Render will automatically detect `render.yaml` or you can configure manually:
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Click **Create Web Service**. SmartTodo will build and deploy live!

---

## 🖼️ Application Screenshots

*(Placeholders for production screenshots)*
- **Dashboard View**: Glassmorphic cards with live metric counters & filters.
- **Task Details**: Visual progress bar indicator & complete metadata breakdown.
- **Trash Bin**: Soft-deleted restoration interface with popover confirmation.

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for details.
