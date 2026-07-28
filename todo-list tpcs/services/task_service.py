"""
Task Service handling CRUD, status calculation, searching, filtering, and metric aggregations.
"""

from datetime import datetime, date, timedelta
from typing import List, Dict, Any, Optional, Tuple
from config.config import TASKS_FILE, HISTORY_FILE
from models.task import Task
from services.json_database import JSONDatabase
from utils.helpers import is_overdue


class TaskService:
    @staticmethod
    def get_all_tasks() -> List[Dict[str, Any]]:
        """Retrieve all raw task records from JSON."""
        return JSONDatabase.read_json(TASKS_FILE, default=[])

    @staticmethod
    def save_all_tasks(tasks: List[Dict[str, Any]]) -> bool:
        """Save task records to JSON."""
        return JSONDatabase.write_json(TASKS_FILE, tasks)

    @classmethod
    def get_user_tasks(cls, user_id: str, include_deleted: bool = False) -> List[Dict[str, Any]]:
        """
        Retrieves tasks belonging to a specific user.
        Updates overdue flags dynamically.
        """
        all_tasks = cls.get_all_tasks()
        user_tasks = []

        modified = False
        for t in all_tasks:
            if t.get("user_id") == user_id:
                if include_deleted or not t.get("deleted", False):
                    # Check if overdue
                    due_date_str = t.get("due_date", "")
                    curr_status = t.get("status", "Pending")
                    if is_overdue(due_date_str, curr_status) and curr_status != "Completed":
                        if t.get("status") != "Overdue":
                            t["status"] = "Overdue"
                            modified = True
                    user_tasks.append(t)

        if modified:
            cls.save_all_tasks(all_tasks)

        return user_tasks

    @classmethod
    def get_task_by_id(cls, task_id: str, user_id: str) -> Optional[Dict[str, Any]]:
        """Finds a single task by ID for a user."""
        tasks = cls.get_user_tasks(user_id, include_deleted=True)
        for t in tasks:
            if t.get("id") == task_id:
                return t
        return None

    @classmethod
    def create_task(
        cls,
        user_id: str,
        title: str,
        description: str = "",
        category: str = "General",
        priority: str = "Medium",
        status: str = "Pending",
        start_date: str = "",
        due_date: str = "",
        reminder: bool = False,
        tags: Optional[List[str]] = None,
        estimated_time: str = "",
        notes: str = ""
    ) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Creates a new task for the user.
        """
        if not title or not title.strip():
            return False, "Task title is required.", None

        if tags is None:
            tags = []

        new_task = Task(
            user_id=user_id,
            title=title.strip(),
            description=description.strip(),
            category=category,
            priority=priority,
            status=status,
            start_date=start_date or datetime.now().strftime("%Y-%m-%d"),
            due_date=due_date,
            reminder=reminder,
            completed=(status == "Completed"),
            deleted=False,
            tags=[t.strip() for t in tags if t.strip()],
            estimated_time=estimated_time.strip(),
            notes=notes.strip()
        )

        all_tasks = cls.get_all_tasks()
        task_dict = new_task.to_dict()
        all_tasks.append(task_dict)

        if cls.save_all_tasks(all_tasks):
            return True, "Task created successfully!", task_dict
        return False, "Failed to save task.", None

    @classmethod
    def update_task(cls, task_id: str, user_id: str, updates: Dict[str, Any]) -> Tuple[bool, str]:
        """
        Updates an existing task.
        """
        all_tasks = cls.get_all_tasks()
        found = False

        for i, t in enumerate(all_tasks):
            if t.get("id") == task_id and t.get("user_id") == user_id:
                for k, v in updates.items():
                    if k in t and k not in ["id", "user_id", "created_at"]:
                        t[k] = v

                # Sync completed flag with status
                if t.get("status") == "Completed":
                    t["completed"] = True
                elif "status" in updates and updates["status"] != "Completed":
                    t["completed"] = False

                all_tasks[i] = t
                found = True
                break

        if not found:
            return False, "Task not found."

        if cls.save_all_tasks(all_tasks):
            return True, "Task updated successfully!"
        return False, "Failed to save updates."

    @classmethod
    def toggle_complete(cls, task_id: str, user_id: str) -> Tuple[bool, str]:
        """
        Toggles task status between Completed and Pending/In Progress.
        """
        task = cls.get_task_by_id(task_id, user_id)
        if not task:
            return False, "Task not found."

        is_currently_completed = task.get("completed", False) or task.get("status") == "Completed"
        new_status = "Pending" if is_currently_completed else "Completed"
        new_completed = not is_currently_completed

        return cls.update_task(task_id, user_id, {"status": new_status, "completed": new_completed})

    @classmethod
    def soft_delete_task(cls, task_id: str, user_id: str) -> Tuple[bool, str]:
        """
        Soft deletes a task (sets deleted=True and copies to history.json).
        """
        all_tasks = cls.get_all_tasks()
        target_task = None
        task_idx = -1

        for i, t in enumerate(all_tasks):
            if t.get("id") == task_id and t.get("user_id") == user_id:
                target_task = t
                task_idx = i
                break

        if not target_task:
            return False, "Task not found."

        # Mark as deleted in tasks.json
        all_tasks[task_idx]["deleted"] = True
        cls.save_all_tasks(all_tasks)

        # Add record to history.json
        history = JSONDatabase.read_json(HISTORY_FILE, default=[])
        deleted_record = dict(target_task)
        deleted_record["deleted"] = True
        deleted_record["deleted_at"] = datetime.now().isoformat()
        
        # Remove any existing history item with same id
        history = [h for h in history if h.get("id") != task_id]
        history.append(deleted_record)
        JSONDatabase.write_json(HISTORY_FILE, history)

        return True, "Task moved to trash history."

    @classmethod
    def get_user_metrics(cls, user_id: str) -> Dict[str, Any]:
        """
        Calculates summary metric counters for the dashboard.
        """
        tasks = cls.get_user_tasks(user_id, include_deleted=False)
        total = len(tasks)
        completed = sum(1 for t in tasks if t.get("status") == "Completed" or t.get("completed", False))
        pending = sum(1 for t in tasks if t.get("status") == "Pending" and not is_overdue(t.get("due_date", ""), t.get("status", "")))
        in_progress = sum(1 for t in tasks if t.get("status") == "In Progress" and not is_overdue(t.get("due_date", ""), t.get("status", "")))
        overdue = sum(1 for t in tasks if is_overdue(t.get("due_date", ""), t.get("status", "")) and t.get("status") != "Completed")

        pct = round((completed / total * 100), 1) if total > 0 else 0.0

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "in_progress": in_progress,
            "overdue": overdue,
            "completion_pct": pct
        }

    @classmethod
    def filter_and_sort_tasks(
        cls,
        tasks: List[Dict[str, Any]],
        query: str = "",
        priority: str = "All",
        status: str = "All",
        category: str = "All",
        date_filter: str = "All",
        sort_by: str = "Newest First"
    ) -> List[Dict[str, Any]]:
        """
        Filters and sorts task list according to user criteria.
        """
        filtered = list(tasks)

        # Query search (title, description, category, tags, notes)
        if query and query.strip():
            q = query.strip().lower()
            filtered = [
                t for t in filtered
                if q in t.get("title", "").lower()
                or q in t.get("description", "").lower()
                or q in t.get("category", "").lower()
                or q in t.get("notes", "").lower()
                or any(q in tag.lower() for tag in t.get("tags", []))
            ]

        # Priority Filter
        if priority and priority != "All":
            filtered = [t for t in filtered if t.get("priority") == priority]

        # Status Filter
        if status and status != "All":
            if status == "Overdue":
                filtered = [t for t in filtered if is_overdue(t.get("due_date", ""), t.get("status", ""))]
            else:
                filtered = [t for t in filtered if t.get("status") == status]

        # Category Filter
        if category and category != "All":
            filtered = [t for t in filtered if t.get("category") == category]

        # Date Filter
        if date_filter and date_filter != "All":
            today = date.today()
            if date_filter == "Today":
                filtered = [
                    t for t in filtered
                    if t.get("due_date") and t.get("due_date")[:10] == today.strftime("%Y-%m-%d")
                ]
            elif date_filter == "This Week":
                end_week = today + timedelta(days=7)
                filtered = [
                    t for t in filtered
                    if t.get("due_date") and today.strftime("%Y-%m-%d") <= t.get("due_date")[:10] <= end_week.strftime("%Y-%m-%d")
                ]
            elif date_filter == "This Month":
                month_prefix = today.strftime("%Y-%m")
                filtered = [
                    t for t in filtered
                    if t.get("due_date") and t.get("due_date")[:7] == month_prefix
                ]

        # Sorting
        priority_map = {"High": 3, "Medium": 2, "Low": 1}

        if sort_by == "Newest First":
            filtered.sort(key=lambda x: x.get("created_at", ""), reverse=True)
        elif sort_by == "Oldest First":
            filtered.sort(key=lambda x: x.get("created_at", ""))
        elif sort_by == "Priority (High to Low)":
            filtered.sort(key=lambda x: priority_map.get(x.get("priority", "Low"), 0), reverse=True)
        elif sort_by == "Due Date (Soonest)":
            filtered.sort(key=lambda x: x.get("due_date") or "9999-99-99")
        elif sort_by == "Alphabetical (A-Z)":
            filtered.sort(key=lambda x: x.get("title", "").lower())

        return filtered
