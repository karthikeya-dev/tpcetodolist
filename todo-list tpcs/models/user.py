"""
User Data Model
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Dict, Any
from utils.helpers import generate_id


@dataclass
class User:
    id: str = field(default_factory=generate_id)
    name: str = ""
    username: str = ""
    email: str = ""
    password: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        """Convert User instance to dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        """Create User instance from dictionary."""
        return cls(
            id=data.get("id", generate_id()),
            name=data.get("name", ""),
            username=data.get("username", ""),
            email=data.get("email", ""),
            password=data.get("password", ""),
            created_at=data.get("created_at", datetime.now().isoformat())
        )
