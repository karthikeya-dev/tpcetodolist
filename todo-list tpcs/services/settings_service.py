"""
Settings Service handling user preferences, theme options, and data import/export.
"""

import json
import csv
import io
from typing import Dict, Any, Tuple
from config.config import SETTINGS_FILE
from services.json_database import JSONDatabase
from services.task_service import TaskService


class SettingsService:
    @classmethod
    def get_user_settings(cls, user_id: str) -> Dict[str, Any]:
        """Returns user settings dict with defaults."""
        all_settings = JSONDatabase.read_json(SETTINGS_FILE, default={})
        user_sett = all_settings.get(user_id, {})
        
        defaults = {
            "theme": "Dark",
            "notifications_enabled": True,
            "auto_save": True,
            "default_category": "General",
            "default_priority": "Medium"
        }
        defaults.update(user_sett)
        return defaults

    @classmethod
    def update_user_settings(cls, user_id: str, new_settings: Dict[str, Any]) -> Tuple[bool, str]:
        """Saves user settings to settings.json."""
        all_settings = JSONDatabase.read_json(SETTINGS_FILE, default={})
        current = all_settings.get(user_id, {})
        current.update(new_settings)
        all_settings[user_id] = current

        if JSONDatabase.write_json(SETTINGS_FILE, all_settings):
            return True, "Settings updated successfully!"
        return False, "Failed to save settings."

    @classmethod
    def export_json(cls, user_id: str) -> str:
        """Exports user's active & deleted tasks as JSON string."""
        tasks = TaskService.get_user_tasks(user_id, include_deleted=True)
        return json.dumps(tasks, indent=2, ensure_ascii=False)

    @classmethod
    def export_csv(cls, user_id: str) -> str:
        """Exports user's tasks as CSV string."""
        tasks = TaskService.get_user_tasks(user_id, include_deleted=False)
        output = io.StringIO()

        fieldnames = [
            "id", "title", "description", "category", "priority", "status",
            "start_date", "due_date", "completed", "tags", "estimated_time", "notes", "created_at"
        ]

        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()

        for t in tasks:
            row = {
                "id": t.get("id", ""),
                "title": t.get("title", ""),
                "description": t.get("description", ""),
                "category": t.get("category", ""),
                "priority": t.get("priority", ""),
                "status": t.get("status", ""),
                "start_date": t.get("start_date", ""),
                "due_date": t.get("due_date", ""),
                "completed": t.get("completed", False),
                "tags": ", ".join(t.get("tags", [])),
                "estimated_time": t.get("estimated_time", ""),
                "notes": t.get("notes", ""),
                "created_at": t.get("created_at", "")
            }
            writer.writerow(row)

        return output.getvalue()

    @classmethod
    def import_json_backup(cls, user_id: str, json_content: str) -> Tuple[bool, str, int]:
        """
        Imports tasks from a JSON string into user's database.
        Returns (success, message, imported_count).
        """
        try:
            data = json.loads(json_content)
            if not isinstance(data, list):
                return False, "Invalid JSON format: Top-level structure must be an array of task objects.", 0

            count = 0
            for item in data:
                if isinstance(item, dict) and "title" in item and item["title"].strip():
                    # Create task with user's ID
                    TaskService.create_task(
                        user_id=user_id,
                        title=item.get("title", ""),
                        description=item.get("description", ""),
                        category=item.get("category", "General"),
                        priority=item.get("priority", "Medium"),
                        status=item.get("status", "Pending"),
                        start_date=item.get("start_date", ""),
                        due_date=item.get("due_date", ""),
                        reminder=item.get("reminder", False),
                        tags=item.get("tags", []),
                        estimated_time=item.get("estimated_time", ""),
                        notes=item.get("notes", "")
                    )
                    count += 1

            return True, f"Successfully imported {count} tasks!", count
        except Exception as e:
            return False, f"Failed to parse JSON backup: {str(e)}", 0
