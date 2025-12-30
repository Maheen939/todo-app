"""Repository for persisting todo tasks to a JSON file."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from ..models import Task


class TodoRepository:
    """Repository for persisting tasks to a JSON file.

    Handles saving and loading tasks from a local file with automatic
    directory creation and error handling.
    """

    FILE_NAME = "tasks.json"

    def __init__(self, custom_path: Path | None = None) -> None:
        """Initialize the repository.

        Args:
            custom_path: Optional custom path for the data file.
                         If not provided, uses platform-specific default.
        """
        if custom_path is not None:
            self._file_path = Path(custom_path)
        else:
            # Use platform-appropriate data directory
            self._file_path = self._get_default_path()

        self._ensure_file_exists()

    def _get_default_path(self) -> Path:
        """Get the default path for the data file based on OS.

        Returns:
            Path to the tasks.json file.
        """
        # Try platformdirs first, fallback to platform-specific defaults
        try:
            from platformdirs import user_data_dir

            data_dir = Path(user_data_dir("todo-app", appauthor=False))
        except ImportError:
            # Fallback to platform-specific paths
            import os

            if os.name == "nt":  # Windows
                data_dir = Path(os.environ.get("APPDATA", "")) / ".todo"
            else:  # Linux/Mac
                data_dir = Path.home() / ".todo" / "data"

        return data_dir / self.FILE_NAME

    def _ensure_file_exists(self) -> None:
        """Create the data directory and file if they don't exist."""
        self._file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self._file_path.exists():
            self._save({"version": "2.0", "tasks": [], "last_modified": None})

    def _save(self, data: dict[str, Any]) -> None:
        """Save data to the JSON file atomically.

        Args:
            data: The data dictionary to save.
        """
        # Write to temp file first, then rename for atomicity
        temp_path = self._file_path.with_suffix(".tmp")
        temp_path.write_text(json.dumps(data, indent=2, default=str))
        temp_path.replace(self._file_path)

    def save_tasks(self, tasks: list[Task], next_id: int) -> None:
        """Save all tasks to the file.

        Args:
            tasks: List of tasks to save.
            next_id: The next ID to use for new tasks.
        """
        data = {
            "version": "2.0",
            "tasks": [
                {
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed,
                }
                for task in tasks
            ],
            "next_id": next_id,
            "last_modified": datetime.now().isoformat(),
        }
        self._save(data)

    def load_tasks(self) -> tuple[list[Task], int]:
        """Load tasks from the file.

        Returns:
            Tuple of (list of tasks, next_id to use).

        Raises:
            ValueError: If the file contains invalid data.
        """
        try:
            content = self._file_path.read_text()
            if not content.strip():
                return [], 1

            data = json.loads(content)

            tasks = [
                Task(
                    id=item["id"],
                    title=item["title"],
                    description=item.get("description", ""),
                    completed=item.get("completed", False),
                )
                for item in data.get("tasks", [])
            ]

            next_id = data.get("next_id", 1)
            # Ensure next_id is after all existing IDs
            if tasks:
                max_id = max(task.id for task in tasks)
                next_id = max(next_id, max_id + 1)

            return tasks, next_id

        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in tasks file: {e}")

    def export_to(self, target_path: Path) -> None:
        """Export tasks to a backup file.

        Args:
            target_path: Path to the export file.
        """
        target_path.parent.mkdir(parents=True, exist_ok=True)
        content = self._file_path.read_text()
        target_path.write_text(content)

    def clear(self) -> None:
        """Clear all tasks by creating an empty file."""
        self._save({"version": "2.0", "tasks": [], "next_id": 1, "last_modified": None})
