import json
import os
import logging
from abc import ABC, abstractmethod
from typing import Dict

from .user import User

logger = logging.getLogger(__name__)


class StorageBackend(ABC):
    """
    Abstract storage backend (polymorphism).
    """

    @abstractmethod
    def load_users(self) -> Dict[str, User]:
        """Load users from storage."""
        raise NotImplementedError

    @abstractmethod
    def save_users(self, users: Dict[str, User]) -> None:
        """Persist users to storage."""
        raise NotImplementedError


class JsonStorage(StorageBackend):
    """
    JSON-file-based storage for users and tasks.
    """

    def __init__(self, file_path: str = None) -> None:
        if file_path is None:
            file_path = os.path.join("data", "tasks_data.json")
        self.file_path = file_path
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    def load_users(self) -> Dict[str, User]:
        """
        Load users from JSON.

        Robust to:
        - Missing file  -> returns empty dict
        - Empty file    -> returns empty dict
        - Corrupted JSON-> logs warning and returns empty dict
        """
        # File missing
        if not os.path.exists(self.file_path):
            logger.info("No existing data file; starting with empty data.")
            return {}

        # File exists but may be empty
        try:
            if os.path.getsize(self.file_path) == 0:
                logger.warning(
                    "Data file '%s' is empty. Initializing with no users.",
                    self.file_path,
                )
                return {}
        except OSError as e:
            logger.warning("Could not stat data file '%s': %s", self.file_path, e)
            return {}

        # Try to load JSON
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                raw = json.load(f)
        except json.JSONDecodeError as e:
            logger.warning(
                "Data file '%s' contains invalid JSON (%s). "
                "Initializing with no users.",
                self.file_path,
                e,
            )
            # Optional: you could back up the bad file here
            return {}
        except OSError as e:
            logger.error("Failed to load users from '%s': %s", self.file_path, e)
            return {}

        users_list = raw.get("users", [])
        users: Dict[str, User] = {}
        for u_data in users_list:
            try:
                user = User.from_dict(u_data)
                users[user.username] = user
            except Exception as e:
                logger.warning("Skipping invalid user data %s: %s", u_data, e)

        logger.info("Loaded %d users from storage.", len(users))
        return users

    def save_users(self, users: Dict[str, User]) -> None:
        data = {"users": [u.to_dict() for u in users.values()]}

        try:
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            logger.info("Saved %d users to storage.", len(users))
        except OSError as e:
            logger.error("Failed to save users to '%s': %s", self.file_path, e)
