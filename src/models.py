"""
Module: models.py
Purpose: Define Task data structure
Tasks: T-002
Spec References: specify §R1, plan §1
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo list.
    
    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required, 1-200 characters)
        description: Optional description of the task (0-1000 characters)
        completed: Boolean indicating if the task is completed
        created_at: Timestamp of when the task was created
    """
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime