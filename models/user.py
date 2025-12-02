from typing import List, Dict

from .task import Task


class User:
    """
    Represents a user of the Life Planner.
    Each user has their own list of tasks.
    """

    def __init__(self, username: str) -> None:
        self._username = username
        self._tasks: List[Task] = []

    @property
    def username(self) -> str:
        return self._username

    @property
    def tasks(self) -> List[Task]:
        # Return a copy to keep internal list encapsulated
        return list(self._tasks)

    def add_task(self, task: Task) -> None:
        self._tasks.append(task)

    def remove_task(self, task_id: str) -> None:
        self._tasks = [t for t in self._tasks if t.task_id != task_id]

    def get_task(self, task_id: str) -> Task:
        for t in self._tasks:
            if t.task_id == task_id:
                return t
        return None

    def to_dict(self) -> Dict:
        return {
            "username": self.username,
            "tasks": [t.to_dict() for t in self._tasks],
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "User":
        user = cls(data["username"])
        for t_data in data.get("tasks", []):
            # For now, always load as Task
            task = Task.from_dict(t_data)
            user.add_task(task)
        return user
