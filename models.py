from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum, IntEnum
from typing import Dict, Any


class TaskPriority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


class TaskState(Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


@dataclass
class Task:
    id: int
    title: str
    priority: TaskPriority
    state: TaskState
    created_at: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority.value,
            "state": self.state.value,
            "created_at": self.created_at.isoformat(),
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Task":
        created_at_val = data.get("created_at")
        if isinstance(created_at_val, str):
            created = datetime.fromisoformat(created_at_val)
        elif isinstance(created_at_val, datetime):
            created = created_at_val
        else:
            created = datetime.now()

        return Task(
            id=data["id"],
            title=data["title"],
            priority=TaskPriority(data["priority"]),
            state=TaskState(data["state"]),
            created_at=created,
        )


def validate_task_data(title: str, priority: int, state: str) -> bool:
    if not title or not title.strip():
        return False
    if priority not in [p.value for p in TaskPriority]:
        return False
    if state not in [s.value for s in TaskState]:
        return False
    return True
