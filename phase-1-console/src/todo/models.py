"""Task data model for the todo application."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single todo item in the application."""

    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at field if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def validate(self) -> None:
        """Validate the task attributes according to the specification."""
        # Validate title: 1-200 characters, not empty or whitespace-only
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty or whitespace-only")

        if len(self.title) < 1 or len(self.title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

        # Validate description: max 1000 characters
        if len(self.description) > 1000:
            raise ValueError("Description must be 1000 characters or less")