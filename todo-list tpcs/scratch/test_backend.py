"""
Automated unit & logic test for SmartTodo backend services.
"""

import os
import sys

# Add root directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from services.auth_service import AuthService
from services.task_service import TaskService
from services.history_service import HistoryService
from services.settings_service import SettingsService
from services.json_database import JSONDatabase
from config.config import USERS_FILE, TASKS_FILE, HISTORY_FILE, SETTINGS_FILE


def run_tests():
    print("🧪 Running SmartTodo Verification Tests...")

    # Backup original DB files if any
    u_orig = JSONDatabase.read_json(USERS_FILE, default=[])
    t_orig = JSONDatabase.read_json(TASKS_FILE, default=[])
    h_orig = JSONDatabase.read_json(HISTORY_FILE, default=[])

    try:
        # 1. Test User Registration
        res, msg, user_dict = AuthService.register_user(
            name="Test Engineer",
            username="test_dev_2026",
            email="test_dev@example.com",
            password="Password123!",
            confirm_password="Password123!"
        )
        assert res, f"User registration failed: {msg}"
        print("  ✓ User Registration Test Passed")
        user_id = user_dict["id"]

        # 2. Test Duplicate Registration Prevention
        res_dup, msg_dup, _ = AuthService.register_user(
            name="Test Engineer",
            username="test_dev_2026",
            email="test_dev@example.com",
            password="Password123!",
            confirm_password="Password123!"
        )
        assert not res_dup, "Duplicate registration should fail"
        print("  ✓ Duplicate Prevention Test Passed")

        # 3. Test User Login
        res_login, msg_login, login_user = AuthService.login_user("test_dev_2026", "Password123!")
        assert res_login, f"User login failed: {msg_login}"
        assert login_user["id"] == user_id
        print("  ✓ Login Authentication Test Passed")

        # 4. Test Task Creation
        res_task, msg_task, task_dict = TaskService.create_task(
            user_id=user_id,
            title="Implement Unit Tests",
            description="Verify all CRUD operations",
            category="Projects",
            priority="High",
            status="In Progress",
            due_date="2026-12-31",
            tags=["Testing", "Backend"]
        )
        assert res_task, f"Task creation failed: {msg_task}"
        task_id = task_dict["id"]
        print("  ✓ Task Creation Test Passed")

        # 5. Test Metrics Calculation
        metrics = TaskService.get_user_metrics(user_id)
        assert metrics["total"] == 1
        assert metrics["in_progress"] == 1
        print("  ✓ Metrics Calculation Test Passed")

        # 6. Test Soft Delete to History
        res_del, msg_del = TaskService.soft_delete_task(task_id, user_id)
        assert res_del, f"Soft delete failed: {msg_del}"
        history_items = HistoryService.get_user_history(user_id)
        assert len(history_items) == 1
        print("  ✓ Soft Delete & Trash History Test Passed")

        # 7. Test Restore Task from History
        res_rest, msg_rest = HistoryService.restore_task(task_id, user_id)
        assert res_rest, f"Task restore failed: {msg_rest}"
        active_tasks = TaskService.get_user_tasks(user_id)
        assert len(active_tasks) == 1
        print("  ✓ Task Restoration Test Passed")

        # 8. Test Data Export
        json_export = SettingsService.export_json(user_id)
        assert "Implement Unit Tests" in json_export
        csv_export = SettingsService.export_csv(user_id)
        assert "Implement Unit Tests" in csv_export
        print("  ✓ JSON & CSV Data Export Test Passed")

        # 9. Test Permanent Delete
        res_soft, _ = TaskService.soft_delete_task(task_id, user_id)
        res_perm, msg_perm = HistoryService.permanent_delete_task(task_id, user_id)
        assert res_perm, f"Permanent delete failed: {msg_perm}"
        print("  ✓ Permanent Deletion Test Passed")

        print("🎉 ALL VERIFICATION TESTS PASSED SUCCESSFULLY!")

    finally:
        # Restore original database state
        JSONDatabase.write_json(USERS_FILE, u_orig)
        JSONDatabase.write_json(TASKS_FILE, t_orig)
        JSONDatabase.write_json(HISTORY_FILE, h_orig)


if __name__ == "__main__":
    run_tests()
