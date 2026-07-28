"""
History Service handling deleted task restoration and permanent deletion.
"""

from typing import List, Dict, Any, Tuple
from config.config import TASKS_FILE, HISTORY_FILE
from services.json_database import JSONDatabase
from services.task_service import TaskService


class HistoryService:
    @classmethod
    def get_user_history(cls, user_id: str) -> List[Dict[str, Any]]:
        """
        Returns all deleted tasks for a given user from history.json.
        """
        history = JSONDatabase.read_json(HISTORY_FILE, default=[])
        user_history = [item for item in history if item.get("user_id") == user_id]
        
        # Also check tasks.json for any tasks marked deleted=True missing from history
        tasks = JSONDatabase.read_json(TASKS_FILE, default=[])
        history_ids = {h.get("id") for h in user_history}
        
        for t in tasks:
            if t.get("user_id") == user_id and t.get("deleted", False) and t.get("id") not in history_ids:
                user_history.append(t)
                
        return user_history

    @classmethod
    def restore_task(cls, task_id: str, user_id: str) -> Tuple[bool, str]:
        """
        Restores a soft-deleted task back to active tasks.
        """
        # 1. Update tasks.json
        all_tasks = JSONDatabase.read_json(TASKS_FILE, default=[])
        found = False
        for t in all_tasks:
            if t.get("id") == task_id and t.get("user_id") == user_id:
                t["deleted"] = False
                found = True
                break

        if not found:
            # Check history if not present in tasks.json
            history = JSONDatabase.read_json(HISTORY_FILE, default=[])
            hist_item = next((h for h in history if h.get("id") == task_id and h.get("user_id") == user_id), None)
            if hist_item:
                restored = dict(hist_item)
                restored["deleted"] = False
                if "deleted_at" in restored:
                    del restored["deleted_at"]
                all_tasks.append(restored)
                found = True

        if not found:
            return False, "Task not found in trash history."

        JSONDatabase.write_json(TASKS_FILE, all_tasks)

        # 2. Remove from history.json
        history = JSONDatabase.read_json(HISTORY_FILE, default=[])
        history = [h for h in history if not (h.get("id") == task_id and h.get("user_id") == user_id)]
        JSONDatabase.write_json(HISTORY_FILE, history)

        return True, "Task restored successfully!"

    @classmethod
    def permanent_delete_task(cls, task_id: str, user_id: str) -> Tuple[bool, str]:
        """
        Permanently deletes a task from both tasks.json and history.json.
        """
        # 1. Remove from tasks.json
        all_tasks = JSONDatabase.read_json(TASKS_FILE, default=[])
        all_tasks = [t for t in all_tasks if not (t.get("id") == task_id and t.get("user_id") == user_id)]
        JSONDatabase.write_json(TASKS_FILE, all_tasks)

        # 2. Remove from history.json
        history = JSONDatabase.read_json(HISTORY_FILE, default=[])
        history = [h for h in history if not (h.get("id") == task_id and h.get("user_id") == user_id)]
        JSONDatabase.write_json(HISTORY_FILE, history)

        return True, "Task permanently deleted."
