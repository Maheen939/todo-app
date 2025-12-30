"""Todo service for managing tasks with file persistence."""

from pathlib import Path
from typing import Optional

from ..models import Task
from ..repositories import TodoRepository


class TodoService:
    """Service for managing todo tasks with file persistence.

    Provides methods to add, update, delete, and mark tasks as complete.
    Tasks are automatically saved to a JSON file after each modification.
    """

    def __init__(self, repository: TodoRepository | None = None) -> None:
        """Initialize the todo service.

        Args:
            repository: Optional TodoRepository instance. If not provided,
                        a default repository will be created.
        """
        self._repository = repository or TodoRepository()
        self._tasks: list[Task] = []
        self._next_id: int = 1
        self._load_from_file()

    def _load_from_file(self) -> None:
        """Load tasks from the repository file."""
        try:
            self._tasks, self._next_id = self._repository.load_tasks()
        except ValueError as e:
            print(f"Warning: {e}. Starting with empty task list.")
            self._tasks = []
            self._next_id = 1

    def _save_to_file(self) -> None:
        """Save tasks to the repository file."""
        self._repository.save_tasks(self._tasks, self._next_id)

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task to the todo list.

        Args:
            title: Short summary of the task (required).
            description: Detailed description of the task (optional).

        Returns:
            The newly created Task instance.
        """
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        self._save_to_file()
        return task

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks from the todo list.

        Returns:
            List of all tasks, ordered by ID.
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a specific task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(
        self, task_id: int, title: Optional[str] = None, description: Optional[str] = None
    ) -> bool:
        """Update an existing task's title and/or description.

        Args:
            task_id: The unique identifier of the task to update.
            title: New title for the task (optional).
            description: New description for the task (optional).

        Returns:
            True if task was found and updated, False otherwise.
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        self._save_to_file()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task from the todo list.

        Args:
            task_id: The unique identifier of the task to delete.

        Returns:
            True if task was found and deleted, False otherwise.
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        self._tasks.remove(task)
        self._save_to_file()
        return True

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as completed.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            True if task was found and marked complete, False otherwise.
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        task.completed = True
        self._save_to_file()
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            True if task was found and marked incomplete, False otherwise.
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        task.completed = False
        self._save_to_file()
        return True

    def export_to(self, target_path: Path) -> None:
        """Export tasks to a backup file.

        Args:
            target_path: Path to the export file.
        """
        self._repository.export_to(target_path)

    def import_from(self, source_path: Path) -> int:
        """Import tasks from a backup file.

        Args:
            source_path: Path to the import file.

        Returns:
            Number of tasks imported.
        """
        # Create a temporary repository to load from the import file
        temp_repo = TodoRepository(custom_path=Path(source_path))
        tasks, next_id = temp_repo.load_tasks()

        # Merge with existing tasks (avoid ID conflicts)
        for task in tasks:
            if not any(t.id == task.id for t in self._tasks):
                self._tasks.append(task)

        # Update next_id to avoid conflicts
        if tasks:
            max_existing = max((t.id for t in self._tasks), default=0)
            self._next_id = max(self._next_id, max_existing + 1, next_id)

        self._save_to_file()
        return len(tasks)

    def clear_all(self) -> int:
        """Clear all tasks.

        Returns:
            Number of tasks that were deleted.
        """
        count = len(self._tasks)
        self._tasks = []
        self._next_id = 1
        self._repository.clear()
        return count
