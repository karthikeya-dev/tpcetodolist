"""
Task Data Model
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import List, Dict, Any, Optional
from utils.helpers import generate_id


@dataclass
class Task:
    id: str = field(default_factory=generate_id)
    user_id: str = ""
    title: str = ""
    description: str = ""
    category: str = "General"
    priority: str = "Medium"
    status: str = "Pending"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    start_date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    due_date: str = ""
    reminder: bool = False
    completed: bool = False
    deleted: bool = False
    tags: List[str] = field(default_factory=list)
    estimated_time: str = ""
    notes: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Convert Task instance to dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Create Task instance from dictionary."""
        return cls(
            id=data.get("id", generate_id()),
            user_id=data.get("user_id", ""),
            title=data.get("title", ""),
            description=data.get("description", ""),
            category=data.get("category", "General"),
            priority=data.get("priority", "Medium"),
            status=data.get("status", "Pending"),
            created_at=data.get("created_at", datetime.now().isoformat()),
            start_date=data.get("start_date", datetime.now().strftime("%Y-%m-%d")),
            due_date=data.get("due_date", ""),
            reminder=data.get("reminder", False),
            completed=data.get("completed", False),
            deleted=data.get("deleted", False),
            tags=data.get("tags", []),
            estimated_time=data.get("estimated_time", ""),
            notes=data.get("notes", "")
        )
