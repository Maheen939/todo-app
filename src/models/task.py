"""Task data model for the Todo application."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task.
        title: Short summary of the task (required).
        description: Detailed description of the task (optional).
        completed: Whether the task has been completed.
    """

    id: int
    title: str
    description: str
    completed: bool = False
