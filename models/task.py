from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional, Dict, Any
import uuid


class AbstractTask(ABC):
    """
    Abstract base class for tasks.
    Demonstrates inheritance + polymorphism.
    """

    def __init__(self, title: str, description: str = "") -> None:
        self._title = title
        self._description = description

    # Encapsulation via properties
    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not value:
            raise ValueError("Title cannot be empty.")
        self._title = value

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str) -> None:
        self._description = value

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Serialize task to a dict for storage."""
        raise NotImplementedError


@dataclass
class Task(AbstractTask):
    """
    Concrete Task class implementing AbstractTask.
    """

    deadline: Optional[date] = None
    priority: str = "Medium"
    category: str = "General"
    completed: bool = False
    task_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def __init__(
        self,
        title: str,
        description: str = "",
        deadline: Optional[date] = None,
        priority: str = "Medium",
        category: str = "General",
        completed: bool = False,
        task_id: Optional[str] = None,
    ) -> None:
        super().__init__(title, description)
        self.deadline = deadline
        self.priority = priority
        self.category = category
        self.completed = completed
        self.task_id = task_id or str(uuid.uuid4())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "deadline": self.deadline.isoformat() if self.deadline else None,
            "priority": self.priority,
            "category": self.category,
            "completed": self.completed,
            "type": "task",
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        deadline_str = data.get("deadline")
        deadline_val: Optional[date] = None
        if deadline_str:
            try:
                deadline_val = datetime.strptime(deadline_str, "%Y-%m-%d").date()
            except ValueError:
                deadline_val = None

        return cls(
            title=data.get("title", ""),
            description=data.get("description", ""),
            deadline=deadline_val,
            priority=data.get("priority", "Medium"),
            category=data.get("category", "General"),
            completed=data.get("completed", False),
            task_id=data.get("task_id"),
        )


class RecurringTask(Task):
    """
    Example subclass to demonstrate inheritance + polymorphism.
    The app currently uses Task, but this shows how variants could work.
    """

    def __init__(
        self,
        title: str,
        description: str = "",
        deadline: Optional[date] = None,
        priority: str = "Medium",
        category: str = "General",
        completed: bool = False,
        task_id: Optional[str] = None,
        recurrence: str = "Weekly",
    ) -> None:
        super().__init__(
            title=title,
            description=description,
            deadline=deadline,
            priority=priority,
            category=category,
            completed=completed,
            task_id=task_id,
        )
        self.recurrence = recurrence

    def to_dict(self) -> Dict[str, Any]:
        base = super().to_dict()
        base["type"] = "recurring"
        base["recurrence"] = self.recurrence
        return base
